# -*- coding: utf-8 -*-
"""Bir ölçüm vakasını temiz bir klasörde `claude -p` ile koşturur, puanlar ve olcumler.jsonl'e yazar.

Kullanım:
  python -I olcumler/kos.py <iş> --yol <yol> [--model sonnet] [--ilk N] [--tekrar 1] [--kuru]

İş klasörü: olcumler/veri/<iş>/ içinde is.json, istem metni, girdi dosyaları ve puan.py bulunur.
  is.json: {"istem": "istem.txt", "girdiler": ["a.csv", ...], "anahtar": "cevap_anahtari.csv" (isteğe bağlı)}
  puan.py: puanla(klasor, ilk) -> {"toplam": int, "gelen": int, "dogru": int, "ayrinti": str}
Yollar (aynı iş, farklı dağıtım):
  sef     Şef işi kendisi yapar; alt ajan, beceri, devret.py yasak
  kalfa   okuma ve çıkarmayı Haiku alt ajanına (Explore, ozetleyici) verir, kendisi denetler
  cirak   ücretsiz API yolu (devret.py pilotu, tam gönderim, örneklem)
  dogal   ek talimat yok; bütün araçlar açık (kuralların kendiliğinden uygulanıp uygulanmadığını ölçer)
  beceri:<ad>  belirtilen beceriyi kullanır (lig)
--kuru: claude çağırmadan klasörü hazırlar ve komutu yazar (0 $).
"""
import argparse, csv, importlib.util, io, json, os, shutil, subprocess, sys, tempfile, time

KOK = os.path.dirname(os.path.abspath(__file__))
WB = os.path.dirname(KOK)
KAYIT = os.path.join(KOK, 'olcumler.jsonl')
TEMEL = ['Read', 'Glob', 'Grep', 'Write', 'Edit', 'Bash(python:*)', 'Bash(python3:*)']
YOLLAR = {
    'sef': (' Bu işi doğrudan kendin yap; alt ajan, beceri ve devret.py kullanma.', TEMEL, ['Agent', 'Skill']),
    'kalfa': (' Okuma ve bilgi çıkarma işini Explore ya da ozetleyici alt ajanına ver; sen planla, birleştir ve sonucu denetle. Beceri ve devret.py kullanma.',
              TEMEL + ['Agent'], ['Skill']),
    'cirak': (' Bu işi ortak kurallardaki ücretsiz API yoluyla yap: devret.py ile pilot, tam gönderim, sonra orneklem.py ile örneklem kontrolü.',
              TEMEL, ['Agent', 'Skill']),
    'dogal': ('', TEMEL + ['Agent', 'Skill'], []),
}


SURDUR = ('Arka plandaki iş bittiyse sonucu topla ve işi tamamla; kesildiyse aynı komutu --devam ile ön planda '
           '(Bash zaman aşımı 600000 ms) yeniden çalıştır. Sonuç dosyasını yazmadan bitirme.')


# Cevap anahtarı ve puan.py modele kapalı: --add-dir bütün yz-workbench'i açtığı için okuma araçları olcumler'de yasak.
# Python ile okunmasını engellemez; bu yüzden koşudan sonra oturum dökümü ayrıca taranır (anahtar_erisimi).
ANAHTAR_YASAK = ['Read(~/yz-workbench/olcumler/**)', 'Grep(~/yz-workbench/olcumler/**)', 'Glob(~/yz-workbench/olcumler/**)']


def anahtar_erisimi(oturum, iz='olcumler'):
    """Oturum dökümündeki araç çağrılarında vaka klasörü (iz) geçiyor mu? Döküm bulunamazsa None."""
    if not oturum:
        return None
    kok = os.path.join(os.path.expanduser('~'), '.claude', 'projects')
    for d in os.listdir(kok):
        yol = os.path.join(kok, d, oturum + '.jsonl')
        if os.path.exists(yol):
            for satir in open(yol, encoding='utf-8', errors='replace'):
                if '"tool_use"' in satir and iz in satir.replace('\\\\', '/'):
                    return True
            return False
    return None


def yol_ayari(yol):
    if yol.startswith('beceri:'):
        ad = yol.split(':', 1)[1]
        return (f' Bu işte {ad} becerisini kullan.', TEMEL + ['Skill'], ['Agent'])
    if yol not in YOLLAR:
        sys.exit(f'Bilinmeyen yol: {yol}. Seçenekler: {", ".join(YOLLAR)}, beceri:<ad>')
    return YOLLAR[yol]


def claude_yolu():
    """claude.CMD yerine doğrudan claude.exe: istem cmd.exe ayrıştırmasından geçmesin (panel_sunucu.py ile aynı)."""
    k = shutil.which('claude')
    if not k:
        sys.exit('claude bulunamadı')
    exe = os.path.join(os.path.dirname(k), 'node_modules', '@anthropic-ai', 'claude-code', 'bin', 'claude.exe')
    return exe if os.path.exists(exe) else k


def uzun_yol(p):
    """Windows kısa adını (AHMETM~1) uzun ada çevirir: Claude Code kısa adlı yola yazmayı elle onaya bağlıyor."""
    if os.name != 'nt':
        return p
    import ctypes
    tampon = ctypes.create_unicode_buffer(1024)
    n = ctypes.windll.kernel32.GetLongPathNameW(p, tampon, 1024)
    return tampon.value if 0 < n < 1024 else p


def kes(kaynak, hedef, ilk):
    """CSV'yi ilk N veri satırına keser; CSV değilse olduğu gibi kopyalar."""
    if os.path.isdir(kaynak):
        shutil.copytree(kaynak, hedef)
        return
    if not ilk or not kaynak.endswith('.csv'):
        shutil.copy(kaynak, hedef)
        return
    with open(kaynak, encoding='utf-8-sig', newline='') as f:
        r = list(csv.reader(f))
    with open(hedef, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(r[:ilk + 1])


def puan_yukle(is_klasoru):
    spec = importlib.util.spec_from_file_location('puan', os.path.join(is_klasoru, 'puan.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('is_'); ap.add_argument('--yol', required=True)
    ap.add_argument('--model', default='sonnet'); ap.add_argument('--ilk', type=int)
    ap.add_argument('--tekrar', type=int, default=1); ap.add_argument('--kuru', action='store_true')
    ap.add_argument('--zaman', type=int, default=1800, help='koşu başına saniye sınırı')
    ap.add_argument('--istem', help='is.json istemi yerine bu klasördeki istem dosyası (ör. istem_titiz.txt)')
    ap.add_argument('--surdur', type=int, default=3, help='sonuç dosyası yoksa oturumu en çok bu kadar sürdür (arka plan bildirimi yerine)')
    ap.add_argument('--eklenti', action='append', default=[], help='bu oturuma yüklenecek eklenti klasörü (--plugin-dir)')
    a = ap.parse_args()
    # Açık vaka: olcumler/veri/<ad>. Özel vaka: açık deponun dışındaki bir klasörün yolu; kaydı açık jsonl'e hiç girmez.
    is_klasoru = os.path.abspath(a.is_ if os.path.isdir(a.is_) else os.path.join(KOK, 'veri', a.is_))
    ad = os.path.basename(is_klasoru)
    ozel = not is_klasoru.lower().startswith(os.path.abspath(WB).lower() + os.sep)
    tanim = json.load(open(os.path.join(is_klasoru, 'is.json'), encoding='utf-8'))
    if tanim.get('ozel') and not ozel:
        sys.exit(f'{ad}: is.json ozel diyor ama vaka açık depoda; klasörü yz-workbench dışına taşı ve yolunu ver')
    kayit_yol, yasak_ek, iz = KAYIT, [], 'olcumler'
    if ozel:
        kayit_yol = os.environ.get('YZ_OZEL_OLCUM') or os.path.join(os.path.dirname(is_klasoru), 'olcumler-ozel.jsonl')
        os.makedirs(os.path.dirname(os.path.abspath(kayit_yol)), exist_ok=True)
        ust = os.path.dirname(is_klasoru)
        iz = os.path.basename(ust)
        ev = os.path.expanduser('~')
        kural = ('~/' + os.path.relpath(ust, ev) if ust.lower().startswith(ev.lower()) else ust).replace(os.sep, '/')
        yasak_ek = [f'{t}({kural}/**)' for t in ('Read', 'Grep', 'Glob')]
    ek, izin, yasak = yol_ayari(a.yol)
    istem_adi = a.istem or tanim['istem']
    istem = open(os.path.join(is_klasoru, istem_adi), encoding='utf-8').read().strip()
    istem = istem.replace('{n}', str(a.ilk or tanim.get('n', ''))) + ek
    puan = puan_yukle(is_klasoru)
    for k in range(a.tekrar):
        kl = uzun_yol(tempfile.mkdtemp(prefix=f'olcum_{ad}_'))
        calisma = os.path.join(kl, 'is')
        os.makedirs(calisma)
        for g in tanim['girdiler']:
            kes(os.path.join(is_klasoru, g), os.path.join(calisma, os.path.basename(g)), a.ilk)
        komut = [claude_yolu(), '-p', istem, '--model', a.model, '--output-format', 'json', '--permission-mode', 'acceptEdits',
                 '--allowedTools', *izin, '--add-dir', WB]
        komut += ['--disallowedTools', *yasak, *ANAHTAR_YASAK, *yasak_ek]
        for e in a.eklenti:
            komut += ['--plugin-dir', e]
        if a.kuru:
            print('klasör:', calisma); print('istem:', istem[:300]); print('izin:', izin, 'yasak:', yasak + yasak_ek); print('kayıt:', kayit_yol)
            print('puan (boş klasör):', puan.puanla(calisma, a.ilk))
            return
        bas = time.time()
        j, maliyetler, turlar = {}, [], 0
        for deneme in range(1 + a.surdur):
            k_ = komut if deneme == 0 else [komut[0], '-p', SURDUR, '--resume', j['session_id'], *komut[3:]]
            try:
                r = subprocess.run(k_, cwd=calisma, capture_output=True, text=True, encoding='utf-8', errors='replace',
                                   timeout=a.zaman)
                cikti = r.stdout
            except subprocess.TimeoutExpired:
                cikti = ''
            try:
                j = json.loads(cikti)
            except ValueError:
                j = {}
            maliyetler.append(round(j.get('total_cost_usd') or 0, 4)); turlar += j.get('num_turns') or 0
            p = puan.puanla(calisma, a.ilk)
            # puan.py 'eksik' verebilir (ör. 120/300 yarım dosya); vermezse hiç çıktı yoksa eksik sayılır
            if not p.get('eksik', p['gelen'] == 0) or not j.get('session_id'):
                break
        sure = round(time.time() - bas)
        j['total_cost_usd'] = sum(maliyetler); j['num_turns'] = turlar
        kayit = {'tarih': time.strftime('%Y-%m-%d'), 'is': ad + (f'@{a.ilk}' if a.ilk else ''), 'yol': a.yol + (f' · {istem_adi}' if a.istem else ''), 'model': a.model,
                 'toplam': p['toplam'], 'gelen': p['gelen'], 'dogru': p['dogru'], 'oran': round(p['dogru'] / p['toplam'], 4) if p['toplam'] else None,
                 'maliyet_usd': round(j.get('total_cost_usd') or 0, 4), 'tur': j.get('num_turns'), 'sure_sn': sure,
                 'oturum': j.get('session_id'), 'surdurme': len(maliyetler) - 1, 'anahtar_erisimi': anahtar_erisimi(j.get('session_id'), iz), 'klasor': calisma.replace(os.path.expanduser('~'), '~', 1), 'not': p.get('ayrinti', '')[:300]}
        with open(kayit_yol, 'a', encoding='utf-8') as f:
            f.write(json.dumps(kayit, ensure_ascii=False) + '\n')
        print(json.dumps(kayit, ensure_ascii=False))
        if not j:
            print('UYARI: claude çıktısı okunamadı:', (cikti or '')[-300:], file=sys.stderr)


if __name__ == '__main__':
    main()
