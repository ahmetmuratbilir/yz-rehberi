# -*- coding: utf-8 -*-
"""yz-workbench repo arşivleyicisi. Tek doğruluk kaynağı: repolar.json.

Kullanım (repo kökünden):
  python araclar/arsivle.py hepsi [--paralel 6] [--yeniden]   arşivi olmayanları (ya da hepsini) kopyala, KART yaz
  python araclar/arsivle.py yenile sahip/repo [...]            seçilenleri güncel sürümle yeniden kopyala
  python araclar/arsivle.py ekle sahip/repo --dal 06-rag-veri [--tur kutuphane] [--risk "neden"]
  python araclar/arsivle.py kontrol                            upstream'de değişenleri listele (hiçbir şeyi değiştirmez)
  python araclar/arsivle.py katalog                            KATALOG.md ve dal README tablolarını yeniden üret
  python araclar/arsivle.py baglanti                           .gitmodules ve submodule bağlantılarını (gitlink) yaz

Kopyalama biçimi (mod):
  tam      : kodun tamamı kod/ klasörüne (50 MB üstü dosyalar atlanır)
  belge    : yalnızca .md/.mdx belgeleri ve lisans belgeler/ klasörüne (çeviriler atlanır, repo başına 2 MB)
  submodul : hiçbir dosya kopyalanmaz; yalnızca KART ve sabitlenmiş bağlantı (riskli ya da lisanssız repolar)
Her repo, mod ne olursa olsun, kaynak/ yolunda sabit SHA'lı bir submodule bağlantısı alır (update = none).
"""
import argparse, glob, json, os, re, shutil, stat, subprocess, sys, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(KOK, 'repolar.json')
GECICI = os.path.join(KOK, '.gecici')
DOSYA_SINIR = 50 * 1024 * 1024
BELGE_SINIR = 2 * 1024 * 1024
BELGE_ADET = 1500
BUGUN = date.today().isoformat()
KURULUR = {'skill', 'arac', 'kutuphane', 'platform'}
DURUM_SIRA = ['Önerilir', 'Kullanılabilir', 'Dikkatli', 'Eskimiş', 'Karantina']
_OLCUM = None


OLCUM_YOL = os.path.join(KOK, 'olcumler', 'repo-olcum.json')
OLCUM_ALAN = ('tarih', 'sonuc')


def olcum_yukle():
    """repo-olcum.json'u okur; anahtarlar küçük harfe çevrilir, eksik ya da hatalı kayıt uyarıyla atlanır."""
    if not os.path.exists(OLCUM_YOL):
        return {}
    with open(OLCUM_YOL, encoding='utf-8') as f:
        ham = json.load(f)
    temiz = {}
    for ad, o in ham.items():
        if ad.startswith('_'):
            continue
        eksik = [k for k in OLCUM_ALAN if not o.get(k)]
        if eksik:
            print(f"UYARI repo-olcum.json {ad}: eksik alan {eksik}, atlandı", file=sys.stderr)
            continue
        if o.get('dusur') and o['dusur'] not in DURUM_SIRA:
            print(f"UYARI repo-olcum.json {ad}: geçersiz dusur '{o['dusur']}', yok sayıldı", file=sys.stderr)
            o = {k: v for k, v in o.items() if k != 'dusur'}
        o = dict(o, sonuc=' '.join(str(o['sonuc']).split()), tuzaklar=[' '.join(str(t).split()) for t in o.get('tuzaklar') or []])
        temiz[ad.lower()] = o
    return temiz


_OLCUM = olcum_yukle()  # modül yüklenirken bir kez; iş parçacıkları yalnızca okur


def olcum(ad):
    """olcumler/repo-olcum.json: repo ölçümlerinin tek kaynağı (Durum'u yalnızca düşürür)."""
    return _OLCUM.get(ad.lower())
EKLENTI = os.path.join(KOK, 'eklenti', 'yz-rehber')
KART_BAG = r'\]\(((?:\.\./[^/)]+/|\./)[^/)]+__[^/)]+)/KART\.md\)'

DIL_KLASOR = {'zh', 'zh-cn', 'zh_cn', 'zh-hans', 'zh-hant', 'zh-tw', 'zh_tw', 'cn', 'ja', 'ja-jp', 'jp', 'ko', 'ko-kr', 'kr', 'ru', 'es', 'fr',
              'de', 'pt', 'pt-br', 'pt_br', 'it', 'ar', 'hi', 'vi', 'id', 'pl', 'uk', 'fa', 'he', 'th', 'bn', 'nl', 'sv', 'ms', 'tw',
              'i18n', 'translations', 'translated', 'locales', 'locale', 'l10n'}
DIL_DOSYA = re.compile(r'[._-](zh|cn|ja|jp|ko|kr|ru|es|fr|de|pt|it|ar|hi|vi|id|pl|uk|fa|he|th|bn|nl|sv|ms|tw)([-_][a-z]{2,4})?\.mdx?$', re.I)
ATLA_KLASOR = {'.git', 'node_modules', '.github', '.changeset', 'test', 'tests', '__tests__', 'fixtures', 'testdata', 'test_data', '__snapshots__', 'vendor', 'third_party'}
ATLA_DOSYA = re.compile(r'^(changelog|history|release[-_ ]?notes)', re.I)
LISANS = re.compile(r'^(licen[cs]e|copying|notice)', re.I)
AYRILMIS = {'CON', 'PRN', 'AUX', 'NUL', *(f'COM{i}' for i in range(1, 10)), *(f'LPT{i}' for i in range(1, 10))}

_kilit = threading.Lock()


def lp(p):
    """Windows'ta 260 karakter sınırını aşmak için uzun yol öneki."""
    p = os.path.abspath(p)
    return '\\\\?\\' + p if os.name == 'nt' and not p.startswith('\\\\?\\') else p


def git(*args, cwd=None, girdi=None, zaman=1800):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE='1', GIT_TERMINAL_PROMPT='0')
    r = subprocess.run(['git', *args], cwd=cwd, input=girdi, capture_output=True, env=env, timeout=zaman)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:3])}: {r.stderr.decode('utf-8', 'replace').strip()[-400:]}")
    return r.stdout


def sil(p):
    def zorla(f, yol, _):
        os.chmod(yol, stat.S_IWRITE)
        f(yol)
    if os.path.lexists(lp(p)):
        shutil.rmtree(lp(p), onerror=zorla)


def gecersiz(yol):
    for s in yol.split('/'):
        if not s or s[-1] in ' .' or re.search(r'[<>:"|?*\x00-\x1f\\]', s) or s.split('.')[0].upper() in AYRILMIS:
            return True
    return False


def kacir(yol):
    yol = re.sub(r'([*?\[\]\\])', r'\\\1', yol)
    return '/' + (yol[:-1] + '\\ ' if yol.endswith(' ') else yol)


def klasor_adi(r):
    return r['ad'].replace('/', '__')


def repo_yolu(r):
    return os.path.join(KOK, 'dallar', r['dal'], klasor_adi(r))


def goreli(p):
    return os.path.relpath(p, KOK).replace('\\', '/')


def oku():
    return json.load(open(MANIFEST, encoding='utf-8'))


def yaz(m):
    with _kilit:
        tmp = MANIFEST + '.tmp'
        json.dump(m, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        os.replace(tmp, MANIFEST)


# ---------------------------------------------------------------- kopyalama

def klonla(r, hedef, filtre):
    url = f"https://github.com/{r['ad']}.git"
    git('clone', '--no-checkout', '--depth', '1', '--single-branch', '--no-tags', f'--filter={filtre}',
        '-c', 'core.longpaths=true', '-c', 'core.autocrlf=false', '-c', 'core.symlinks=false', '-c', 'core.quotepath=off',
        url, hedef, zaman=3600)
    sha = git('rev-parse', 'HEAD', cwd=hedef).decode().strip()
    agac = {}
    for satir in git('ls-tree', '-r', '-z', 'HEAD', cwd=hedef).decode('utf-8', 'replace').split('\0'):
        if satir and '\t' in satir:
            bas, yol = satir.split('\t', 1)
            parca = bas.split()
            if parca[1] == 'blob':
                agac[yol] = parca[2]
    return sha, agac


def secili_cikar(hedef, desenler):
    git('sparse-checkout', 'set', '--no-cone', '--stdin', cwd=hedef, girdi='\n'.join(desenler).encode('utf-8'))
    git('read-tree', '-mu', 'HEAD', cwd=hedef, zaman=3600)


def belge_mi(yol):
    parcalar = yol.split('/')
    ad = parcalar[-1]
    if len(parcalar) == 1 and (LISANS.match(ad) or ad.lower().startswith('readme')):
        return True
    if not re.search(r'\.(mdx?|rst)$', ad, re.I) or ATLA_DOSYA.match(ad) or DIL_DOSYA.search(ad):
        return False
    return not any(p.lower() in DIL_KLASOR or p.lower() in ATLA_KLASOR for p in parcalar[:-1])


def oncelik(yol):
    parcalar = yol.split('/')
    ad = parcalar[-1].upper()
    ozel = 0 if ad in ('SKILL.MD', 'AGENTS.MD', 'CLAUDE.MD') or ad.startswith('README') else 1
    belge = 0 if any(p.lower() in ('docs', 'doc', 'skills', 'guide', 'guides') for p in parcalar[:-1]) else 1
    return (len(parcalar) > 1, ozel, len(parcalar), belge, yol)


def boyut_say(kok):
    adet = toplam = 0
    for d, _, fs in os.walk(lp(kok)):
        for f in fs:
            adet += 1
            toplam += os.path.getsize(os.path.join(d, f))
    return adet, toplam


def gitattributes_etkisiz(kok):
    """İç içe .gitattributes 'filter=' (LFS, git-crypt) içeriyorsa bizim repoya eklerken sorun çıkarır; adını değiştir."""
    degisen = []
    for d, _, fs in os.walk(lp(kok)):
        if '.gitattributes' in fs:
            p = os.path.join(d, '.gitattributes')
            if 'filter=' in open(p, encoding='utf-8', errors='replace').read():
                os.replace(p, p + '.orijinal')
                degisen.append(p)
    return len(degisen)


def readme_bul(kok):
    try:
        adlar = os.listdir(lp(kok))
    except FileNotFoundError:
        return None
    for tercih in ('readme.md', 'readme.mdx', 'readme.rst', 'readme.txt', 'readme'):
        for a in adlar:
            if a.lower() == tercih:
                return open(os.path.join(lp(kok), a), encoding='utf-8', errors='replace').read()
    for a in adlar:
        if a.lower().startswith('readme') and not DIL_DOSYA.search(a):
            return open(os.path.join(lp(kok), a), encoding='utf-8', errors='replace').read()
    return None


def arsivle(r):
    yer = repo_yolu(r)
    os.makedirs(lp(yer), exist_ok=True)
    for eski in ('kod', 'belgeler'):
        sil(os.path.join(yer, eski))
    os.makedirs(GECICI, exist_ok=True)
    sonuc = {'tarih': BUGUN, 'mod': r['mod']}
    readme = None
    if r['mod'] == 'submodul':
        tmp = os.path.join(GECICI, klasor_adi(r))
        sil(tmp)
        try:
            sha, dosyalar = klonla(r, tmp, 'blob:none')
            kok_readme = [f for f in dosyalar if '/' not in f and f.lower().startswith('readme')]
            if kok_readme:
                secili_cikar(tmp, [kacir(f) for f in kok_readme if not gecersiz(f)])
                readme = readme_bul(tmp)
            sonuc['upstream_dosya'] = len(dosyalar)
        finally:
            sil(tmp)
    else:
        hedef = os.path.join(yer, 'kod' if r['mod'] == 'tam' else 'belgeler')
        try:
            if r['mod'] == 'tam':
                sha, dosyalar = klonla(r, hedef, 'blob:limit=50m')
                eksik = {x[1:].strip() for x in git('rev-list', '--objects', '--missing=print', 'HEAD', cwd=hedef).decode().splitlines() if x.startswith('?')}
                buyuk = [f for f, oid in dosyalar.items() if oid in eksik]
                bozuk = [f for f in dosyalar if gecersiz(f)]
                atla = sorted(set(buyuk + bozuk))
                if atla:
                    secili_cikar(hedef, ['/*'] + ['!' + kacir(f) for f in atla])
                else:
                    git('read-tree', '-mu', 'HEAD', cwd=hedef, zaman=3600)
                sonuc.update(atlanan_buyuk=buyuk, atlanan_gecersiz_ad=bozuk)
            else:
                sha, dosyalar = klonla(r, hedef, 'blob:none')
                aday = sorted((f for f in dosyalar if belge_mi(f) and not gecersiz(f)), key=oncelik)
                secilen = aday[:BELGE_ADET]
                if secilen:
                    secili_cikar(hedef, [kacir(f) for f in secilen])
                sonuc['upstream_dosya'] = len(dosyalar)
                sonuc['aday_belge'] = len(aday)
            sil(os.path.join(hedef, '.git'))
            if r['mod'] == 'belge':
                toplam, tutulan, gorulen = 0, 0, set()
                for f in sorted((f for f in dosyalar if os.path.exists(lp(os.path.join(hedef, f)))), key=oncelik):
                    if f.lower() in gorulen:  # Windows'ta büyük/küçük harf çakışması: tek dosya sayılır
                        continue
                    gorulen.add(f.lower())
                    p = lp(os.path.join(hedef, f))
                    try:
                        b = os.path.getsize(p)
                    except FileNotFoundError:
                        continue
                    if LISANS.match(f) or toplam + b <= BELGE_SINIR:
                        toplam += b
                        tutulan += 1
                    else:
                        os.remove(p)
                for d, alt, fs in os.walk(lp(hedef), topdown=False):
                    if not alt and not fs and d != lp(hedef):
                        try:
                            os.rmdir(d)
                        except OSError:
                            pass
                sonuc['sinirlandi'] = tutulan < sonuc['aday_belge']
            sonuc['gitattributes_kapatilan'] = gitattributes_etkisiz(hedef)
            adet, bayt = boyut_say(hedef)
            sonuc.update(dosya=adet, boyut_kb=round(bayt / 1024))
            readme = readme_bul(hedef)
        except Exception:
            sil(hedef)
            raise
    sonuc['ozet'] = readme_ozeti(readme) if readme else None
    r['sabit_sha'] = sha
    r['arsiv'] = sonuc
    kart_yaz(r)
    return r


# ---------------------------------------------------------------- README özeti

GURULTU = re.compile(r'star history|contributor|sponsor|backer|license|licence|citation|cite|acknowledg|table of contents|contents|目录|贡献|致谢|许可', re.I)
OZELLIK = re.compile(r'feature|özellik|highlight|capabilit|what (it|you can|this)|why |key |overview|功能|特性|亮点|能力|特点', re.I)


def baglanti_sok(s):
    """Markdown bağlantılarını (iç içe köşeli parantezliler dahil) yalnızca metnine indirger."""
    onceki = None
    while onceki != s:
        onceki = s
        s = re.sub(r'\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\([^)]*\)', r'\1', s)
    return s


def temizle(s):
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
    s = baglanti_sok(s)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r':[a-z0-9_+-]+:', '', s)
    s = re.sub(r'[*_`]{1,3}', '', s)
    s = re.sub(r'\s+', ' ', s).strip(' -|#')
    return s[:180]


def readme_ozeti(md):
    md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
    md = re.sub(r'```.*?```', '', md, flags=re.S)
    basliklar, ozellik, ilk, giris = [], [], [], ''
    seviye_ozellik = None
    paragraf = []
    rst = {'=': 1, '-': 2, '~': 3, '^': 4}
    onceki = ''
    for satir in md.splitlines():
        m = re.match(r'^\s{0,3}(#{1,4})\s+(.*)', satir)
        h = [(len(m.group(1)), m.group(2))] if m else [(int(x.group(1)), x.group(2)) for x in re.finditer(r'<h([1-4])[^>]*>(.*?)</h\1>', satir, re.I)]
        alt = re.match(r'^([=\-~^])\1{2,}\s*$', satir)
        if not h and alt and onceki.strip() and not re.match(r'^[=\-~^]+$', onceki.strip()):
            h = [(rst[alt.group(1)], onceki)]
        onceki = satir
        if h:
            sev, metin = h[0]
            metin = temizle(metin)
            if metin and not GURULTU.search(metin):
                basliklar.append((sev, metin))
            if seviye_ozellik is not None and sev <= seviye_ozellik:
                seviye_ozellik = None
            if OZELLIK.search(metin):
                seviye_ozellik = sev
            continue
        madde = re.match(r'^\s{0,4}(?:[-*+]|\d+[.)])\s+(.*)', satir)
        if madde and not re.match(r'^\s*\[[^\]]*\]\(#', madde.group(1)):
            t = temizle(madde.group(1))
            if len(t) > 3:
                if seviye_ozellik is not None and len(ozellik) < 30:
                    ozellik.append(t)
                elif len(ilk) < 20 and len(t) > 12:
                    ilk.append(t)
        if not giris:
            t = temizle(satir)
            if t and len(t) > 40 and not madde and not satir.lstrip().startswith(('|', '>', '[!', '.. ', ':')):
                paragraf.append(t)
                if sum(map(len, paragraf)) > 200:
                    giris = ' '.join(paragraf)[:500]
            elif paragraf:
                giris = ' '.join(paragraf)[:500]
    return {'giris': giris or ' '.join(paragraf)[:500], 'ozellikler': ozellik, 'ilk_maddeler': ilk, 'basliklar': basliklar[:45]}


# ---------------------------------------------------------------- KART

TUR_ADI = {'liste': 'Derleme liste', 'kurs': 'Kurs, kitap ya da cookbook', 'makale': 'Makale kodu ya da model', 'skill': 'Skill, eklenti ya da MCP',
           'arac': 'Komut satırı aracı', 'kutuphane': 'Kütüphane ya da çerçeve', 'platform': 'Uygulama ya da platform', 'olcut': 'Ölçüt, veri ya da standart',
           'prompt': 'Prompt kütüphanesi'}
HALKA_ADI = {'A': 'A · Global (her oturumda)', 'B': 'B · Projeye kurulur', 'C': 'C · Raf (okunur, kurulmaz)'}
KATMAN_ADI = {0: '0 · Anayasa ve ölçüm', 1: '1 · Çalışma motoru', 2: '2 · Proje uzmanlığı', 3: '3 · Sıkıştırma', 4: '4 · Kalite ve test', 5: '5 · Karantina'}
MOD_ADI = {'tam': 'Kod kopyası (`kod/`)', 'belge': 'Belge kopyası (`belgeler/`) + bağlantı', 'submodul': 'Yalnızca bağlantı (dosya kopyalanmadı)'}


def durum(r):
    """Repo seçimi için durum etiketi ve gerekçesi. Kural: 00-dusunce-sistemi/guven-ve-risk.md#durum"""
    et, neden = _durum_temel(r)
    o = olcum(r['ad']) or {}
    if o.get('dusur') in DURUM_SIRA and DURUM_SIRA.index(o['dusur']) > DURUM_SIRA.index(et):
        et, neden = o['dusur'], f"{o.get('dusur_neden', 'ölçümde kusur')} ({'sentetik ' if o.get('sentetik') else ''}ölçüm {o['tarih']})"
    elif o and neden.startswith('sınanmadı'):
        neden = f"README beyanı; {'sentetik ' if o.get('sentetik') else ''}ölçüm var ({o['tarih']}), aşağıda"
    return et, neden


def _durum_temel(r):
    d = r.get('degerlendirme') or {}
    risk = r.get('risk') or ''
    yas = (date.fromisoformat(BUGUN) - date.fromisoformat(r['son_push'][:10])).days if r.get('son_push') else None
    if risk and not risk.startswith('Lisans dosyası yok'):
        return 'Karantina', risk
    if r.get('upstream_arsivli'):
        return 'Eskimiş', 'sahibi repoyu arşivlemiş, güncellenmiyor'
    if yas is not None and ((r['tur'] in KURULUR and yas > 365) or (r['tur'] in ('liste', 'kurs') and yas > 730)):
        return 'Eskimiş', f'yaklaşık {yas // 30} aydır güncellenmiyor'
    if risk:
        return 'Dikkatli', 'lisans dosyası yok: kopyalama ve kullanma izni belirsiz'
    if d.get('karar') and d['karar'] != 'Önerilir':
        return 'Dikkatli', f"7 ölçütlü testte karar: {d['karar']} ({d['puan']})"
    if d.get('karar') == 'Önerilir':
        return 'Önerilir', f"7 ölçütlü testte önerildi ({d['puan']})"
    if r['cekirdek']:
        return 'Önerilir', 'çekirdek (★): bu dalda ilk bakılacaklardan'
    return 'Kullanılabilir', 'sınanmadı; README beyanına dayanıyor'


def kart_yaz(r):
    a = r.get('arsiv') or {}
    oz = a.get('ozet') or {}
    yer = repo_yolu(r)
    kaynak = goreli(os.path.join(yer, 'kaynak'))
    s = [f"# {r['ad']}", '']
    if r.get('aciklama'):
        s += [f"> {r['aciklama']}", '']
    et, neden = durum(r)
    s += [f"**Durum: {et}** · {neden} · son güncelleme {r['son_push'] or '?'} · lisans {r['lisans'] or 'yok'} · "
          "[seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)", '']
    o = olcum(r['ad'])
    if o:
        s += [f"**Ölçüm ({'sentetik, ' if o.get('sentetik') else ''}{o['tarih']}):** {o['sonuc']}", '']
        if o.get('tuzaklar'):
            s += ['**Bilinen tuzaklar (ölçümde bulundu):**'] + [f"- {t}" for t in o['tuzaklar']] + ['']
    satirlar = [
        ('Bağlantı', f"https://github.com/{r['ad']}"),
        ('Dal', f"[{r['dal']}](../README.md)"),
        ('Tür', TUR_ADI.get(r['tur'], r['tur'])),
        ('Halka', HALKA_ADI[r['halka']]),
        ('Katman', KATMAN_ADI.get(r['katman'], '—')),
        ('Çekirdek', 'Evet: bu dalda ilk bakılacaklardan' if r['cekirdek'] else '—'),
        ('Risk', r['risk'] or '—'),
        ('Arşiv biçimi', MOD_ADI[r['mod']]),
        ('Sabit sürüm', f"`{r['sabit_sha']}` ({a.get('tarih', '?')})" if r.get('sabit_sha') else 'henüz yok'),
        ('Lisans', r['lisans'] or 'Yok (tüm hakları saklı sayılır)'),
        ('Yıldız', f"{r['yildiz']:,}".replace(',', '.') + ' (26 Kasım 2026)'),
        ('Dil', r['dil'] or '—'),
        ('Upstream boyutu', f"{r['boyut_kb'] / 1024:.1f} MB"),
        ('Son push', r['son_push'] + (' · upstream arşivlenmiş, güncellenmiyor' if r['upstream_arsivli'] else '')),
        ('Konular', ', '.join(r['konular']) if r['konular'] else '—'),
    ]
    if r['mod'] != 'submodul' and a.get('dosya') is not None:
        ek = []
        if a.get('atlanan_buyuk'):
            ek.append(f"{len(a['atlanan_buyuk'])} dosya {'1' if a.get('hafif') else '50'} MB üstü olduğu için atlandı" + (' (görsel, veri ya da model dosyaları)' if a.get('hafif') else ''))
        if a.get('atlanan_gecersiz_ad'):
            ek.append(f"{len(a['atlanan_gecersiz_ad'])} dosya Windows'ta geçersiz adlı olduğu için atlandı")
        if a.get('sinirlandi'):
            ek.append(f"{a.get('aday_belge')} aday belgeden 2 MB sınırına sığanlar tutuldu")
        if a.get('gitattributes_kapatilan'):
            ek.append(".gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı")
        satirlar.append(('Kopya', f"{a['dosya']} dosya, {a['boyut_kb'] / 1024:.1f} MB" + ('; ' + '; '.join(ek) if ek else '')))
    s += ['| Alan | Değer |', '|---|---|'] + [f'| {k} | {v} |' for k, v in satirlar] + ['']
    d = r.get('degerlendirme')
    s += ['## Değerlendirmemiz', '']
    if d:
        s += [f"7 ölçütlü testte ortalama **{d['puan']}**, karar: **{d['karar']}**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).", '']
    else:
        s += [('7 ölçütlü testte sınanmadı; ölçüm sonucu yukarıda. ' if olcum(r['ad']) else 'Henüz sınanmadı. ') + 'Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.', '']
    if oz.get('giris'):
        s += ['## Ne yapar? (README girişi)', '', baglanti_sok(oz['giris']), '']
    s += gorev_bolumu(r)
    s += hizli_bolumu(r)
    if oz.get('ozellikler'):
        s += ['## Özellikler (README\'den otomatik)', ''] + [f'- {baglanti_sok(x)}' for x in oz['ozellikler']] + ['']
    elif oz.get('ilk_maddeler'):
        s += ['## README\'deki ilk maddeler (özellik bölümü bulunamadı)', ''] + [f'- {baglanti_sok(x)}' for x in oz['ilk_maddeler']] + ['']
    if oz.get('basliklar'):
        s += ['## README başlıkları (içerik haritası)', ''] + ['  ' * (sev - 1) + f'- {baglanti_sok(t)}' for sev, t in oz['basliklar']] + ['']
    s += ['## Nasıl kullanılır?', '']
    if r['mod'] == 'tam':
        s += ['- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.']
    elif r['mod'] == 'belge':
        s += ['- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.']
    else:
        s += ['- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.']
    if kaynak_dolu(r):
        s += ['- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.']
    s += ['- Kodun tamamını sabit sürümle çekmek (repo kökünden):', '', '```powershell',
          f"git submodule update --init --checkout --depth 1 -- {kaynak}", '```', '',
          '- Güncel sürüme geçirmek: `.\\araclar\\guncelle.ps1 -Yenile ' + r['ad'] + '`', '']
    if r['risk']:
        s += ['> **Uyarı:** ' + r['risk'] + '. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.', '']
    open(lp(os.path.join(yer, 'KART.md')), 'w', encoding='utf-8', newline='\n').write('\n'.join(s))


# ---------------------------------------------------------------- görev kartları ve hızlı kullanım

KURULUM_BASLIK = re.compile(r'install|kurulum|getting started|get started|quick ?start|usage|setup|run locally|how to run|安装|快速开始|快速上手|使用|部署', re.I)
KABUK_DIL = {'', 'bash', 'sh', 'shell', 'console', 'zsh', 'powershell', 'ps1', 'pwsh', 'cmd', 'bat', 'text', 'python', 'py', 'sh-session', 'shellscript'}
BORU_KABUK = re.compile(r'(curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b[^\n|]*\|\s*(sudo\s+)?(sh|bash|zsh|iex|powershell|python3?)\b', re.I)
_gorev_kilit = threading.Lock()
_gorev_harita = None


def hizli_kullanim(md, en_cok=3, satir_sinir=12):
    """README'de kurulum/kullanım başlıkları altındaki ilk kabuk ya da Python kod bloklarını döndürür."""
    satirlar = re.sub(r'<!--.*?-->', '', md, flags=re.S).splitlines()
    bloklar, baslik, sev_k, i = [], None, None, 0
    while i < len(satirlar) and len(bloklar) < en_cok:
        s = satirlar[i]
        m = re.match(r'^\s{0,3}(#{1,4})\s+(.*)', s)
        if m:
            sev, metin = len(m.group(1)), temizle(m.group(2))
            if KURULUM_BASLIK.search(metin):
                baslik, sev_k = metin, sev
            elif sev_k is not None and sev <= sev_k:
                baslik, sev_k = None, None
            i += 1
            continue
        f = re.match(r'^\s{0,3}(```+|~~~+)\s*([\w+-]*)', s)
        if f:
            cit, dil = f.group(1)[:3], f.group(2).lower()
            j, govde = i + 1, []
            while j < len(satirlar) and not satirlar[j].lstrip().startswith(cit):
                govde.append(satirlar[j])
                j += 1
            if baslik and dil in KABUK_DIL and any(x.strip() for x in govde):
                kisa = govde[:satir_sinir] + (["# ... (kısaltıldı; tamamı README'de)"] if len(govde) > satir_sinir else [])
                bloklar.append({'baslik': baslik, 'dil': dil or 'text', 'kod': '\n'.join(kisa).rstrip()})
            i = j + 1
            continue
        i += 1
    return bloklar


def readme_metni(r):
    for alt in ('kaynak', 'kod', 'belgeler'):
        p = os.path.join(repo_yolu(r), alt)
        if os.path.isdir(lp(p)):
            t = readme_bul(p)
            if t:
                return t, alt
    return None, None


def gorevler():
    """dallar/<dal>/GOREVLER.md dosyalarındaki kartları ayrıştırır."""
    kartlar = []
    for d in sorted(os.listdir(os.path.join(KOK, 'dallar'))):
        p = os.path.join(KOK, 'dallar', d, 'GOREVLER.md')
        if not os.path.isfile(p):
            continue
        metin = open(p, encoding='utf-8').read().split('<a id="raf"></a>')[0]
        for parca in re.split(r'(?=<a id="k\d\d-\d+"></a>)', metin)[1:]:
            kid = re.match(r'<a id="(k\d\d-\d+)"></a>', parca).group(1)
            bm = re.search(r'^## (\d\d\.\d+) · (.+)$', parca, re.M)
            tetik = re.search(r'^- \*\*Tetikleyiciler:\*\* (.+)$', parca, re.M)
            boy = re.search(r'^- \*\*Boy:\*\* (.+)$', parca, re.M)
            repolar, alternatif = set(), set()
            for satir in parca.splitlines():
                hedef = alternatif if satir.startswith('- **Alternatifler:**') else repolar
                for rel in re.findall(KART_BAG, satir):
                    hedef.add(os.path.basename(os.path.normpath(rel)).replace('__', '/', 1))
            alternatif -= repolar
            kartlar.append({'id': kid, 'no': bm.group(1), 'baslik': bm.group(2).strip(), 'dal': d,
                            'tetik': tetik.group(1).strip() if tetik else '', 'boy': boy.group(1).strip() if boy else '',
                            'repolar': sorted(repolar), 'alternatifler': sorted(alternatif)})
    return kartlar


def raf_listesi():
    '''GOREVLER.md sonundaki Raf bölümü: kart gerektirmeyen ya da riskli repolar. ad -> (dal, neden)'''
    raf = {}
    for p in sorted(glob.glob(os.path.join(KOK, 'dallar', '*', 'GOREVLER.md'))):
        parcalar = open(p, encoding='utf-8').read().split('<a id="raf"></a>')
        if len(parcalar) < 2:
            continue
        for rel, neden in re.findall(r'^- \[[^\]]+\]\(((?:\.\./[^/)]+/|\./)[^/)]+__[^/)]+)/KART\.md\):\s*(.+)$', parcalar[1], re.M):
            raf[os.path.basename(os.path.normpath(rel)).replace('__', '/', 1).lower()] = (os.path.basename(os.path.dirname(p)), neden.strip())
    return raf


def gorev_haritasi():
    global _gorev_harita
    with _gorev_kilit:
        if _gorev_harita is None:
            _gorev_harita = {}
            for k in gorevler():
                for ad in k['repolar']:
                    _gorev_harita.setdefault(ad.lower(), []).append((k, 'ana'))
                for ad in k['alternatifler']:
                    _gorev_harita.setdefault(ad.lower(), []).append((k, 'alternatif'))
        return _gorev_harita


_raf = None


def raf_haritasi():
    global _raf
    with _gorev_kilit:
        if _raf is None:
            _raf = raf_listesi()
        return _raf


def gorev_bolumu(r):
    ks = gorev_haritasi().get(r['ad'].lower(), [])
    s = ['## Hangi işte kullanılır?', '']
    raf = raf_haritasi()
    if ks:
        s += [f"- [{k['no']} · {k['baslik']}](../../{k['dal']}/GOREVLER.md#{k['id']})" + (' (alternatif)' if tip == 'alternatif' else '')
              for k, tip in ks]
    elif r['ad'].lower() in raf:
        dal, neden = raf[r['ad'].lower()]
        s += [f"- Görev kartında yok, [rafta](../../{dal}/GOREVLER.md#raf): {neden}"]
    else:
        s += ['- Henüz bir görev kartında geçmiyor. İşine uyan kartı [yönlendirme tablosunda](../../../00-dusunce-sistemi/yonlendirme.md) ara.']
    return s + ['']


def hizli_bolumu(r):
    if r['mod'] == 'submodul' and not kaynak_dolu(r):
        return []
    md, yer = readme_metni(r)
    bloklar = hizli_kullanim(md) if md else []
    if not bloklar:
        return ['## Hızlı kullanım', '', "README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.", '']
    s = ["## Hızlı kullanım (README'den otomatik)", '',
         f"> [Doğrulanamadı] Bu komutlar `{yer}/` içindeki README'den otomatik alındı ve sınanmadı. "
         'Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.', '']
    for b in bloklar:
        s += [f"**{b['baslik']}**", '', f"```{b['dil']}", b['kod'], '```', '']
        if BORU_KABUK.search(b['kod']):
            s += ['> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku '
                  '([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).', '']
    return s


def yonlendirme_yaz(ks):
    adlar = dal_adlari()
    s = ['# Yönlendirme: hangi iş, hangi görev kartı?', '',
         f'> Otomatik üretilir (`python -I araclar/arsivle.py kartlar`, {BUGUN}). Elle düzenleme; kartları `dallar/<dal>/GOREVLER.md` içinde düzenle.', '',
         '**Nasıl kullanılır?**', '',
         '1. İstekteki kelimeleri aşağıdaki tetikleyicilerle eşleştir. Birebir eşleşme gerekmez; anlam yakınlığı yeter.',
         '2. Eşleşen kartın bağlantısını aç ve yalnızca o kartı oku.',
         '3. Birden çok kart eşleşiyorsa ana hedefe en yakın olanı seç; diğerlerini ara adım olarak kullan. Çok dallı işler için [baglantilar.md §4](baglantilar.md#receteler).',
         '4. Hiçbiri eşleşmiyorsa [README.md](README.md) §3 karar ağacıyla dalı seç ve o dalın README sayfasını oku.', '',
         f'{len(ks)} kart · Boy: S küçük, M orta, L büyük, K kritik ([gorev-boyutlandirma.md](gorev-boyutlandirma.md))', '']
    for d in sorted({k['dal'] for k in ks}):
        s += [f"## {adlar.get(d, d)}", '', '| Kart | Boy | Tetikleyiciler |', '|---|---|---|']
        s += [f"| [{k['no']} · {k['baslik']}](../dallar/{d}/GOREVLER.md#{k['id']}) | {k['boy'].split(';')[0].strip()} | {k['tetik']} |"
              for k in ks if k['dal'] == d] + ['']
    open(os.path.join(KOK, '00-dusunce-sistemi', 'yonlendirme.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(s))


def paket_yaz():
    """claude.ai Projesi için tek dosya: protokol, roller, yönlendirme ve bütün kartlar. Bağlantılar düz metne indirgenir."""
    def oku_(yol):
        return open(os.path.join(KOK, yol), encoding='utf-8').read()

    def bolumler(metin, basliklar):
        parcalar = re.split(r'(?m)^(?=## )', metin)
        return '\n'.join(p.rstrip() + '\n' for p in parcalar if any(p.startswith('## ' + b) for b in basliklar))

    protokol = re.sub(r'\A---.*?---\s*', '', oku_('global/beceriler/rehber/SKILL.md'), flags=re.S)
    protokol = re.sub(r'(?m)^# .*\n', '', protokol)
    ayrinti = re.sub(r'(?s)\A# .*?\n(?=## )', '', oku_('00-dusunce-sistemi/protokol-ayrinti.md'))
    protokol += '\n## Ayrıntılar (protokol-ayrinti.md)\n\n' + re.sub(r'(?m)^## ', '### ', ayrinti)
    roller = bolumler(oku_('00-dusunce-sistemi/gorev-dagitimi.md'), ['Roller', 'Ortama göre roller', 'Ucuz model bu işi görür mü?', 'API anahtarı yoksa'])
    model = bolumler(oku_('00-dusunce-sistemi/model-haritasi.md'), ['1. ', '2. ', '3. ', '4. '])
    model = re.sub(r'<!--.*?-->\n?', '', model)
    yon = oku_('00-dusunce-sistemi/yonlendirme.md')
    yon = yon[yon.index('\n## '):] if '\n## ' in yon else yon
    kartlar_ = []
    for p in sorted(glob.glob(os.path.join(KOK, 'dallar', '*', 'GOREVLER.md'))):
        t = open(p, encoding='utf-8').read()
        baslik = t.splitlines()[0].replace('# ', '### ', 1)
        govde = t[t.index('<a id='):] if '<a id=' in t else ''
        govde = govde.split('<a id="raf"></a>')[0]
        kartlar_.append(baslik + '\n\n' + re.sub(r'(?m)^## ', '#### ', govde))
    s = ['# yz-workbench rehber paketi (claude.ai Projesi için)', '',
         f'> Otomatik üretilir (`.\\araclar\\guncelle.ps1 -Kartlar`, {BUGUN}). Bu dosyayı claude.ai\'de bir Projenin bilgi alanına yükle.',
         '> Proje talimatına şunu yaz: "Her işte bu paketteki protokolü uygula; eşleşen görev kartını bul ve adımlarını izle."',
         '> Sohbette betik ve alt ajan yoktur: Okuyucu ve Ücretsiz API rollerini kullanıcı elle yapar (devir paketi).',
         '> Protokolde dosya yolu geçen yerlerde ilgili bölüm bu dosyanın içindedir.', '',
         '## 1. Protokol', '', re.sub(r'(?m)^## ', '### ', protokol).strip(), '',
         '## 2. Görev dağılımı', '', re.sub(r'(?m)^## ', '### ', roller).strip(), '',
         '## 3. Model haritası', '', re.sub(r'(?m)^## ', '### ', model).strip(), '',
         '## 4. Yönlendirme', '', re.sub(r'(?m)^## ', '### ', yon).strip(), '',
         '## 5. Görev kartları', ''] + kartlar_
    metin = baglanti_sok('\n'.join(s))
    metin = re.sub(r'<a id="[^"]+"></a>\n', '', metin)
    os.makedirs(os.path.join(KOK, 'paket'), exist_ok=True)
    open(os.path.join(KOK, 'paket', 'claude-ai-proje.md'), 'w', encoding='utf-8', newline='\n').write(metin)
    return len(metin)


def kartlar(m):
    """Görev kartlarından yönlendirme tablosunu üretir ve bütün KART'ları yeniden yazar (ağ gerekmez)."""
    ks = gorevler()
    bilinen = {r['ad'].lower() for r in m['repolar']}
    raf = raf_listesi()
    eksik = sorted({ad for k in ks for ad in k['repolar'] + k['alternatifler'] if ad.lower() not in bilinen}
                   | {ad for ad in raf if ad not in bilinen})
    yonlendirme_yaz(ks)
    saglayici_tablosu_yaz()
    print(eklenti_yaz())
    paket = paket_yaz()
    print(f"paket/claude-ai-proje.md yazıldı: {paket} karakter (kaba tahmin ~{paket / 3.2:.0f} token)")
    harita = gorev_haritasi()
    hizli = 0
    for r in m['repolar']:
        kart_yaz(r)
        md, _ = readme_metni(r)
        hizli += bool(md and hizli_kullanim(md))
    yalniz_alt = sum(1 for v in harita.values() if all(t == 'alternatif' for _, t in v))
    yetim = [r['ad'] for r in m['repolar'] if r['ad'].lower() not in harita and r['ad'].lower() not in raf]
    print(f"{len(ks)} görev kartı · {len(harita)} repo en az bir kartta ({yalniz_alt} yalnızca alternatif) · {len(raf)} rafta · "
          f"{len(yetim)} hiçbir yerde · {hizli} KART'ta hızlı kullanım komutu · {len(m['repolar'])} KART yazıldı")
    if yetim:
        print('UYARI: ne kartta ne rafta:', ', '.join(yetim[:20]))
    if eksik:
        print('UYARI: kartlarda geçen ama repolar.json içinde olmayan:', eksik)


def saglayici_tablosu_yaz():
    """model-haritasi.md §4: saglayicilar.json ve ücretsiz API listesinden (data.json) otomatik tablo."""
    p = os.path.join(KOK, '00-dusunce-sistemi', 'model-haritasi.md')
    if not os.path.exists(p):
        return
    ayar = json.load(open(os.path.join(KOK, 'araclar', 'saglayicilar.json'), encoding='utf-8'))
    liste, tarih = {}, '?'
    for yol in ayar.get('liste', []):
        lp_ = os.path.join(KOK, yol)
        if os.path.exists(lp_):
            d = json.load(open(lp_, encoding='utf-8'))
            liste, tarih = {x['name']: x for x in d.get('providers', [])}, (d.get('lastUpdated') or '?')[:10]
            break

    def sayi(x):
        x = x.upper().replace(',', '')
        return float(x[:-1]) * (1e6 if x.endswith('M') else 1e3) if x[-1] in 'MK' else float(x)

    s = ['<!-- SAGLAYICILAR:BAS -->', '',
         f"> Otomatik üretilir: `araclar/saglayicilar.json` (kontrol {ayar.get('kontrol_tarihi')}) ve ücretsiz API listesi (data.json, {tarih}). Elle düzenleme.", '',
         '| Sağlayıcı | Güçlü yanı | Listede model | En uzun bağlam | Girdi türleri | Veri eğitimde kullanılır mı? |', '|---|---|---|---|---|---|']
    for ad, sg in ayar['saglayicilar'].items():
        ms = (liste.get(sg.get('liste_adi')) or {}).get('models') or []
        baglam = [m.get('context') for m in ms if m.get('context') and m['context'][0].isdigit()]
        en = max(baglam, key=sayi) if baglam else '—'
        tur = sorted({t.strip() for m in ms for t in re.split(r'[+,]', m.get('modality') or '') if t.strip() and t.strip() != 'Varies'})
        s.append(f"| {ad} | {sg.get('guclu', '—')} | {len([m for m in ms if m.get('id')]) or '—'} | {en} | {', '.join(tur) or '—'} | {sg.get('egitim', '?')} |")
    s += ['', '<!-- SAGLAYICILAR:SON -->']
    metin = open(p, encoding='utf-8').read()
    metin = re.sub(r'<!-- SAGLAYICILAR:BAS -->.*?<!-- SAGLAYICILAR:SON -->', lambda _: '\n'.join(s), metin, flags=re.S)
    open(p, 'w', encoding='utf-8', newline='\n').write(metin)


def eklenti_yaz():
    """Claude Code eklentisi: global/ altındaki beceri ve ajanların kopyası, manifest ve repo kökünde pazar yeri dosyası."""
    import hashlib
    kopyalar = [(k, os.path.join(EKLENTI, 'skills', os.path.basename(os.path.dirname(k)), 'SKILL.md'))
                for k in sorted(glob.glob(os.path.join(KOK, 'global', 'beceriler', '*', 'SKILL.md')))]
    kopyalar += [(k, os.path.join(EKLENTI, 'agents', os.path.basename(k))) for k in sorted(glob.glob(os.path.join(KOK, 'global', 'ajanlar', '*.md')))]
    ozet = hashlib.sha256(b''.join(open(k, 'rb').read() for k, _ in kopyalar)).hexdigest()[:16]
    for k, h in kopyalar:
        os.makedirs(os.path.dirname(h), exist_ok=True)
        shutil.copyfile(k, h)
    mp = os.path.join(EKLENTI, '.claude-plugin', 'plugin.json')
    eski = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {}
    surum = eski.get('version') if (eski.get('metadata') or {}).get('icerik_ozeti') == ozet else BUGUN.replace('-', '.')
    manifest = {
        'name': 'yz-rehber', 'displayName': 'YZ Rehberi', 'version': surum,
        'description': 'yz-workbench rehber protokolü: işi boyutlandırır, görev kartı ve repo seçer, alt işleri ucuz modellere dağıtır, sonucu doğrular. '
                       'Rehber klasörü ayrıca gerekir (YZ_WORKBENCH ya da ~/yz-workbench).',
        'author': {'name': 'yz-workbench'},
        'keywords': ['rehber', 'gorev-dagitimi', 'model-secimi', 'turkce'],
        'metadata': {'icerik_ozeti': ozet, 'kaynak': 'global/ (otomatik kopya; elle düzenleme)'},
    }
    os.makedirs(os.path.dirname(mp), exist_ok=True)
    json.dump(manifest, open(mp, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=2)
    pazar = {
        'name': 'yz-workbench',
        'description': 'yz-workbench rehberinin Claude Code eklentileri',
        'owner': {'name': 'yz-workbench'},
        'plugins': [{'name': 'yz-rehber', 'source': './eklenti/yz-rehber', 'description': manifest['description']}],
    }
    os.makedirs(os.path.join(KOK, '.claude-plugin'), exist_ok=True)
    json.dump(pazar, open(os.path.join(KOK, '.claude-plugin', 'marketplace.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=2)
    return f"eklenti/yz-rehber yazıldı: {len(kopyalar)} dosya, sürüm {surum}"


# ---------------------------------------------------------------- katalog ve bağlantılar

DAL_ADI = {}


def dal_adlari():
    for d in sorted(os.listdir(os.path.join(KOK, 'dallar'))):
        p = os.path.join(KOK, 'dallar', d, 'README.md')
        if os.path.exists(p):
            ilk = open(p, encoding='utf-8').readline().lstrip('# ').strip()
            DAL_ADI[d] = ilk
    return DAL_ADI


def tablo(repolar, dal_sutunu=False, kok_goreli='.'):
    s = ['| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |', '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(repolar, key=lambda x: (not x['cekirdek'], -x['yildiz'])):
        yol = f"{kok_goreli}/{klasor_adi(r)}/KART.md" if not dal_sutunu else f"{kok_goreli}/{r['dal']}/{klasor_adi(r)}/KART.md"
        isaret = '★' if r['cekirdek'] else ('⚠' if r['risk'] else '')
        acik = (r.get('aciklama') or '').replace('|', '/')[:110]
        yildiz = f"{r['yildiz']:,}".replace(',', '.')
        s.append(f"| {isaret} | [{r['ad']}]({yol}) | {durum(r)[0]} | {r['tur']} | {r['halka']} | {r['mod']} | {r['lisans'] or 'yok'} | {yildiz} | {acik} |")
    return s


def katalog():
    m = oku()
    adlar = dal_adlari()
    s = ['# Repo kataloğu', '', f"{len(m['repolar'])} repo · otomatik üretildi ({BUGUN}) · kaynak: `repolar.json`", '',
         '★ çekirdek (önce buna bak) · ⚠ riskli ya da lisanssız (yalnızca bağlantı) · Halka: A global, B projeye kurulur, C raf · '
         'Arşiv: tam = kodun tamamı, belge = yalnızca belgeler, submodul = yalnızca bağlantı · '
         'Durum: [seçim kuralı](../00-dusunce-sistemi/guven-ve-risk.md#durum)', '']
    olculen = [r for r in m['repolar'] if olcum(r['ad'])]
    if olculen:
        s += ['## Ölçülen repolar', '', 'Kaynak: `olcumler/repo-olcum.json`. Ölçüm Durum\'u yalnızca düşürür.', '',
              '| Repo | Durum | Ölçüm |', '|---|---|---|']
        for r in olculen:
            o = olcum(r['ad'])
            s.append(f"| [{r['ad']}]({os.path.relpath(os.path.join(repo_yolu(r), 'KART.md'), os.path.join(KOK, 'dallar')).replace(chr(92), '/')}) | {durum(r)[0]} | "
                     f"{'(sentetik) ' if o.get('sentetik') else ''}{o['tarih']}: {o['sonuc'].replace('|', '/')} |")
        s.append('')
    for d in sorted({r['dal'] for r in m['repolar']}):
        grup = [r for r in m['repolar'] if r['dal'] == d]
        s += [f"## [{adlar.get(d, d)}]({d}/README.md) · {len(grup)} repo", ''] + tablo(grup, True, '.') + ['']
        p = os.path.join(KOK, 'dallar', d, 'README.md')
        if os.path.exists(p):
            metin = open(p, encoding='utf-8').read()
            yeni = '\n'.join(['<!-- REPOLAR:BAS -->', ''] + tablo(grup) + ['', '<!-- REPOLAR:SON -->'])
            if '<!-- REPOLAR:BAS -->' in metin:
                metin = re.sub(r'<!-- REPOLAR:BAS -->.*?<!-- REPOLAR:SON -->', lambda _: yeni, metin, flags=re.S)
                open(p, 'w', encoding='utf-8', newline='\n').write(metin)
    open(os.path.join(KOK, 'dallar', 'KATALOG.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(s))
    for r in m['repolar']:
        if r.get('arsiv'):
            kart_yaz(r)
    print('katalog yazıldı')


def baglanti():
    m = oku()
    git('rev-parse', '--git-dir', cwd=KOK)
    s, idx = [], []
    for r in m['repolar']:
        if not r.get('sabit_sha'):
            continue
        yol = goreli(os.path.join(repo_yolu(r), 'kaynak'))
        os.makedirs(lp(os.path.join(KOK, yol)), exist_ok=True)
        s += [f'[submodule "{klasor_adi(r)}"]', f'\tpath = {yol}', f"\turl = https://github.com/{r['ad']}.git",
              f"\tbranch = {r['varsayilan_dal']}", '\tshallow = true', '\tupdate = none']
        idx.append(f"160000 {r['sabit_sha']}\t{yol}")
    open(os.path.join(KOK, '.gitmodules'), 'w', encoding='utf-8', newline='\n').write('\n'.join(s) + '\n')
    git('update-index', '--add', '--index-info', cwd=KOK, girdi=('\n'.join(idx) + '\n').encode('utf-8'))
    git('add', '.gitmodules', cwd=KOK)
    print(f'{len(idx)} bağlantı yazıldı')


def kontrol():
    m = oku()
    def bak(r):
        try:
            sha = git('ls-remote', f"https://github.com/{r['ad']}.git", 'HEAD', zaman=120).decode().split()[0]
            return r, sha
        except Exception as e:
            return r, f'HATA: {e}'
    degisen = 0
    with ThreadPoolExecutor(8) as ex:
        for r, sha in ex.map(bak, m['repolar']):
            if sha != r.get('sabit_sha'):
                degisen += 1
                print(f"{r['ad']:55} {str(r.get('sabit_sha'))[:10]} -> {sha[:60]}")
    print(f'{degisen} repo değişmiş ya da erişilemedi. Güncellemek için: guncelle.ps1 -Yenile sahip/repo')


def meta_cek(ad):
    req = urllib.request.Request(f'https://api.github.com/repos/{ad}', headers={'User-Agent': 'yz-workbench', 'Accept': 'application/vnd.github+json'})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    return {'ad': d['full_name'], 'lisans': (d.get('license') or {}).get('spdx_id'), 'yildiz': d['stargazers_count'], 'boyut_kb': d['size'],
            'dil': d.get('language'), 'varsayilan_dal': d['default_branch'], 'aciklama': d.get('description'), 'konular': d.get('topics', []),
            'son_push': d['pushed_at'][:10], 'upstream_arsivli': d['archived']}


def gitlink_guncelle(r):
    try:
        git('rev-parse', '--git-dir', cwd=KOK)
    except Exception:
        return
    yol = goreli(os.path.join(repo_yolu(r), 'kaynak'))
    os.makedirs(lp(os.path.join(KOK, yol)), exist_ok=True)
    git('update-index', '--add', '--cacheinfo', f"160000,{r['sabit_sha']},{yol}", cwd=KOK)


HAFIF_REPO_SINIR = 25 * 1024 * 1024


def hafif_dene(r, butce):
    """Belge modundaki repoda 1 MB altı dosyaların toplamı küçükse kodu da kopyala (mod: tam, hafif)."""
    yer = repo_yolu(r)
    os.makedirs(GECICI, exist_ok=True)
    tmp = os.path.join(GECICI, 'h_' + klasor_adi(r))
    sil(tmp)
    try:
        sha, dosyalar = klonla(r, tmp, 'blob:limit=1m')
        satirlar = git('cat-file', '--batch-all-objects', '--batch-check=%(objecttype) %(objectsize)', cwd=tmp).decode().splitlines()
        toplam = sum(int(x.split()[1]) for x in satirlar if x.startswith('blob'))
        with _kilit:
            if toplam > HAFIF_REPO_SINIR or butce['kalan'] < toplam:
                return f"reddedildi ({toplam / 1048576:.1f} MB)"
            butce['kalan'] -= toplam
        eksik = {x[1:].strip() for x in git('rev-list', '--objects', '--missing=print', 'HEAD', cwd=tmp).decode().splitlines() if x.startswith('?')}
        buyuk = [f for f, oid in dosyalar.items() if oid in eksik]
        bozuk = [f for f in dosyalar if gecersiz(f)]
        atla = sorted(set(buyuk + bozuk))
        if atla:
            secili_cikar(tmp, ['/*'] + ['!' + kacir(f) for f in atla])
        else:
            git('read-tree', '-mu', 'HEAD', cwd=tmp, zaman=3600)
        sil(os.path.join(tmp, '.git'))
        gat = gitattributes_etkisiz(tmp)
        adet, bayt = boyut_say(tmp)
        readme = readme_bul(tmp)
        sil(os.path.join(yer, 'belgeler'))
        os.replace(lp(tmp), lp(os.path.join(yer, 'kod')))
        r['mod'] = 'tam'
        r['sabit_sha'] = sha
        r['arsiv'] = {'tarih': BUGUN, 'mod': 'tam', 'hafif': True, 'atlanan_buyuk': buyuk, 'atlanan_gecersiz_ad': bozuk,
                      'gitattributes_kapatilan': gat, 'dosya': adet, 'boyut_kb': round(bayt / 1024), 'upstream_dosya': len(dosyalar),
                      'ozet': readme_ozeti(readme) if readme else None}
        kart_yaz(r)
        return f"kabul ({bayt / 1048576:.1f} MB, {len(buyuk)} büyük dosya atlandı)"
    finally:
        sil(tmp)


def hafif(m, butce_mb, dosya_sinir, paralel):
    aday = [r for r in m['repolar'] if r['mod'] == 'belge' and not r['risk'] and (r.get('arsiv') or {}).get('upstream_dosya', 10 ** 9) <= dosya_sinir]
    sira = {'kurs': 0, 'makale': 0, 'skill': 1, 'arac': 1, 'kutuphane': 2, 'platform': 3, 'liste': 4, 'olcut': 4, 'prompt': 4}
    aday.sort(key=lambda r: (not r['cekirdek'], sira.get(r['tur'], 5), -r['yildiz']))
    butce = {'kalan': butce_mb * 1024 * 1024}
    with ThreadPoolExecutor(paralel) as ex:
        isler = {ex.submit(hafif_dene, r, butce): r for r in aday}
        for i, f in enumerate(as_completed(isler), 1):
            r = isler[f]
            try:
                print(f"[{i}/{len(aday)}] {r['ad']}: {f.result()}", flush=True)
            except Exception as e:
                print(f"[{i}/{len(aday)}] HATA {r['ad']}: {str(e)[-300:]}", flush=True)
            if i % 10 == 0:
                yaz(m)
    yaz(m)
    print(f"bitti; kalan bütçe {butce['kalan'] / 1048576:.0f} MB")


def ozet_yenile(m):
    for r in m['repolar']:
        if r['mod'] == 'submodul' or not r.get('arsiv'):
            continue
        alt = os.path.join(repo_yolu(r), 'kod' if r['mod'] == 'tam' else 'belgeler')
        readme = readme_bul(alt)
        r['arsiv']['ozet'] = readme_ozeti(readme) if readme else None
        kart_yaz(r)
    yaz(m)
    calistir([r for r in m['repolar'] if r['mod'] == 'submodul'], 6, m)


def calistir(secilen, paralel, m):
    hata = []
    with ThreadPoolExecutor(paralel) as ex:
        isler = {ex.submit(arsivle, r): r for r in secilen}
        for i, f in enumerate(as_completed(isler), 1):
            r = isler[f]
            try:
                f.result()
                r.pop('arsiv_hatasi', None)
                a = r['arsiv']
                print(f"[{i}/{len(secilen)}] {r['ad']} · {r['mod']} · {a.get('dosya', '-')} dosya · {a.get('boyut_kb', 0) / 1024:.1f} MB", flush=True)
            except Exception as e:
                hata.append(r['ad'])
                r['arsiv_hatasi'] = str(e)[-300:].replace(KOK, '<kok>').replace(KOK.replace('\\', '\\\\'), '<kok>')
                print(f"[{i}/{len(secilen)}] HATA {r['ad']}: {str(e)[-300:]}", flush=True)
            if i % 10 == 0:
                yaz(m)
    yaz(m)
    print(f'bitti; hata: {len(hata)} {hata}')
    return hata


def kaynak_dolu(r):
    return os.path.exists(os.path.join(repo_yolu(r), 'kaynak', '.git'))


def cek(m, secim, alt_sinir_gb, adlar):
    """Kodun tamamını sabit sürümle kaynak/ klasörüne çeker (git submodule, depth 1). Küçükten büyüğe gider;
    boş disk alt sınırın altına düşecekse durur. Yarıda kalırsa yeniden çalıştır: dolu kaynak/ klasörleri atlanır."""
    if adlar:
        sec = [r for r in m['repolar'] if r['ad'].lower() in {a.lower() for a in adlar}]
    elif secim == 'guvenli':
        sec = [r for r in m['repolar'] if r['mod'] != 'submodul']
    else:  # cekirdek: ★ olup kodu eksik ya da hafif kopyalananlar
        sec = [r for r in m['repolar'] if r.get('cekirdek') and r['mod'] != 'submodul'
               and (r['mod'] == 'belge' or (r.get('arsiv') or {}).get('hafif'))]
    sec = sorted((r for r in sec if not kaynak_dolu(r)), key=lambda r: r['boyut_kb'])
    alt = alt_sinir_gb * 1024 ** 3
    tamam, hata = [], []
    print(f"{len(sec)} repo çekilecek (alt sınır: {alt_sinir_gb} GB boş yer)", flush=True)
    for i, r in enumerate(sec, 1):
        bos = shutil.disk_usage(KOK).free
        gerek = int(r['boyut_kb'] * 1024 * 1.2)
        if bos - gerek < alt:
            print(f"[{i}/{len(sec)}] DURDU: {r['ad']} için yaklaşık {gerek / 1024 ** 3:.1f} GB gerekiyor; boş {bos / 1024 ** 3:.1f} GB. "
                  f"Kalan {len(sec) - i + 1} repo çekilmedi. Yer açınca ya da --alt-sinir düşürünce yeniden çalıştır.", flush=True)
            break
        if r['risk']:
            print(f"  uyarı: riskli repo ({r['risk']})", flush=True)
        yol = goreli(os.path.join(repo_yolu(r), 'kaynak'))
        try:
            git('-c', 'core.longpaths=true', 'submodule', 'update', '--init', '--checkout', '--depth', '1', '--', yol, cwd=KOK, zaman=3600)
            git('-C', yol, 'config', 'core.longpaths', 'true', cwd=KOK)  # sonraki git status taramaları uzun yollarda uyarı vermesin
            tamam.append(r['ad'])
            print(f"[{i}/{len(sec)}] {r['ad']} -> {yol} · boş yer {shutil.disk_usage(KOK).free / 1024 ** 3:.1f} GB", flush=True)
        except Exception as e:
            hata.append(r['ad'])
            print(f"[{i}/{len(sec)}] HATA {r['ad']}: {str(e)[-300:]}", flush=True)
    print(f"bitti; çekilen {len(tamam)}, hata {len(hata)} {hata}", flush=True)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('komut', choices=['hepsi', 'yenile', 'ekle', 'kontrol', 'katalog', 'baglanti', 'hafif', 'ozet', 'cek', 'kartlar'])
    ap.add_argument('--secim', choices=['cekirdek', 'guvenli'], default='cekirdek', help='cek: hangi repolar')
    ap.add_argument('--alt-sinir', type=float, default=10, help='cek: diskte kalacak en az boş yer (GB)')
    ap.add_argument('--butce', type=int, default=600, help='hafif: toplam ek MB')
    ap.add_argument('--dosya-sinir', type=int, default=4000, help='hafif: upstream dosya sayısı üst sınırı')
    ap.add_argument('repolar', nargs='*')
    ap.add_argument('--paralel', type=int, default=6)
    ap.add_argument('--yeniden', action='store_true')
    ap.add_argument('--dal')
    ap.add_argument('--tur', default='platform')
    ap.add_argument('--risk')
    a = ap.parse_args()
    if a.komut == 'kontrol':
        return kontrol()
    if a.komut == 'katalog':
        return katalog()
    if a.komut == 'baglanti':
        return baglanti()
    m = oku()
    if a.komut == 'hafif':
        return hafif(m, a.butce, a.dosya_sinir, a.paralel)
    if a.komut == 'ozet':
        return ozet_yenile(m)
    if a.komut == 'cek':
        return cek(m, a.secim, a.alt_sinir, a.repolar)
    if a.komut == 'kartlar':
        sonuc = kartlar(m)
        katalog()  # ölçüm ve Durum KATALOG ile dal README'lerinde de güncel kalsın
        return sonuc
    if a.komut == 'hepsi':
        secilen = [r for r in m['repolar'] if a.yeniden or not r.get('arsiv')]
        if a.repolar:
            secilen = [r for r in secilen if r['ad'] in a.repolar]
        return calistir(secilen, a.paralel, m)
    if a.komut == 'ekle':
        if not a.dal or not os.path.isdir(os.path.join(KOK, 'dallar', a.dal)):
            sys.exit('--dal mevcut bir dal klasörü olmalı (ör. 06-rag-veri)')
        for ad in a.repolar:
            if any(r['ad'].lower() == ad.lower() for r in m['repolar']):
                print(f'{ad} zaten var, atlandı')
                continue
            v = meta_cek(ad)
            risk = a.risk or (None if v['lisans'] else 'Lisans dosyası yok: kopyalama izni belirsiz')
            mod = 'submodul' if risk else ('tam' if v['boyut_kb'] <= 30 * 1024 else 'belge')
            halka = 'B' if a.tur in ('skill', 'arac', 'kutuphane', 'platform') and not risk else 'C'
            m['repolar'].append({**v, 'dal': a.dal, 'tur': a.tur, 'halka': halka, 'katman': 5 if risk else None, 'cekirdek': False, 'risk': risk,
                                 'mod': mod, 'degerlendirme': None, 'sabit_sha': None, 'arsiv': None})
        secilen = [r for r in m['repolar'] if r['ad'] in a.repolar or r['ad'].lower() in {x.lower() for x in a.repolar}]
    else:  # yenile
        secilen = [r for r in m['repolar'] if r['ad'].lower() in {x.lower() for x in a.repolar}]
        for r in secilen:
            try:
                r.update(meta_cek(r['ad']))
            except Exception as e:
                print(f"{r['ad']}: meta güncellenemedi ({e}); eski bilgiler kaldı")
    if not secilen:
        sys.exit('eşleşen repo yok')
    hata = calistir(secilen, a.paralel, m)
    for r in secilen:
        if r['ad'] not in hata:
            gitlink_guncelle(r)
    katalog()


if __name__ == '__main__':
    main()
