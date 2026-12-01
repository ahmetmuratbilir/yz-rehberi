# -*- coding: utf-8 -*-
"""Rehberin sağlık raporu. Hiçbir şeyi değiştirmez; yapılması gerekeni söyler.

Kullanım (repo kökünden):  python -I araclar/bakim.py
Denetler: ücretsiz API bilgisinin yaşı, kit kopyalarının (beceri ve ajanlar) güncelliği, çekilen kod ve disk, rehber testi.
Upstream değişiklikleri ağ gerektirdiği için ayrıca: .\\araclar\\guncelle.ps1 -Kontrol
"""
import glob, hashlib, json, os, shutil, subprocess, sys
from datetime import date

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.expanduser('~')
SINIR_GUN = 60


def ozet(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None


def kit_ciftleri():
    for kaynak in glob.glob(os.path.join(KOK, 'global', 'beceriler', '*', 'SKILL.md')):
        ad = os.path.basename(os.path.dirname(kaynak))
        yield kaynak, os.path.join(EV, '.claude', 'skills', ad, 'SKILL.md')
    for kaynak in glob.glob(os.path.join(KOK, 'global', 'ajanlar', '*.md')):
        yield kaynak, os.path.join(EV, '.claude', 'agents', os.path.basename(kaynak))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    uyari = []
    bugun = date.today()
    print(f'yz-workbench bakım raporu · {bugun}\n')

    ayar = json.load(open(os.path.join(KOK, 'araclar', 'saglayicilar.json'), encoding='utf-8'))
    tarihler = [('Sağlayıcı tablosu (saglayicilar.json, ucretsiz-api.md)', ayar.get('kontrol_tarihi'))]
    for yol in ayar.get('liste', []):
        p = os.path.join(KOK, yol)
        if os.path.exists(p):
            tarihler.append(('Ücretsiz API listesi (data.json)', json.load(open(p, encoding='utf-8')).get('lastUpdated', '')[:10]))
            break
    print('Ücretsiz API bilgisi')
    for ad, t in tarihler:
        yas = (bugun - date.fromisoformat(t)).days if t else None
        durum = 'tarih yok' if yas is None else f'{yas} gün önce'
        print(f'  {ad}: {t or "?"} ({durum})')
        if yas is None or yas > SINIR_GUN:
            uyari.append(f'{ad} {SINIR_GUN} günden eski: resmî sayfalardan yeniden doğrula; liste için -Yenile mnfst/awesome-free-llm-apis')

    import re
    mh = os.path.join(KOK, '00-dusunce-sistemi', 'model-haritasi.md')
    t = re.search(r'Kontrol tarihi: (\d{4}-\d\d-\d\d)', open(mh, encoding='utf-8').read()) if os.path.exists(mh) else None
    yas = (bugun - date.fromisoformat(t.group(1))).days if t else None
    print(f"  Model haritası (model-haritasi.md): {t.group(1) if t else '?'} ({'tarih yok' if yas is None else f'{yas} gün önce'})")
    if yas is None or yas > SINIR_GUN:
        uyari.append(f'Model haritası {SINIR_GUN} günden eski: seviye örneklerini ve §5 adreslerini yeniden doğrula')

    print('\nEklenti kopyaları (eklenti/yz-rehber)')
    for kaynak in glob.glob(os.path.join(KOK, 'global', 'beceriler', '*', 'SKILL.md')) + glob.glob(os.path.join(KOK, 'global', 'ajanlar', '*.md')):
        ad = os.path.basename(kaynak)
        hedef = (os.path.join(KOK, 'eklenti', 'yz-rehber', 'skills', os.path.basename(os.path.dirname(kaynak)), ad) if ad == 'SKILL.md'
                 else os.path.join(KOK, 'eklenti', 'yz-rehber', 'agents', ad))
        durum = 'güncel' if ozet(kaynak) == ozet(hedef) else 'eski'
        print(f'  {os.path.relpath(hedef, KOK)}: {durum}')
        if durum != 'güncel':
            uyari.append(f'{os.path.relpath(hedef, KOK)} eski. Yeniden üretmek için: python -I araclar/arsivle.py kartlar')

    print('\nKit kopyaları (~/.claude)')
    for kaynak, hedef in kit_ciftleri():
        k, h = ozet(kaynak), ozet(hedef)
        durum = 'güncel' if k == h else ('kurulu değil' if h is None else 'farklı')
        print(f'  {os.path.relpath(hedef, EV)}: {durum}')
        if durum != 'güncel':
            uyari.append(f'{os.path.basename(os.path.dirname(hedef)) if hedef.endswith("SKILL.md") else os.path.basename(hedef)}: '
                         f'{durum}. Güncellemek için: .\\araclar\\guncelle.ps1 -KitKur' + (' -Zorla' if durum == 'farklı' else ''))

    dolu = len(glob.glob(os.path.join(KOK, 'dallar', '*', '*', 'kaynak', '.git')))
    bos = shutil.disk_usage(KOK).free / 1024 ** 3
    print(f'\nArşiv\n  Tam kodu çekilmiş repo: {dolu}\n  Boş disk: {bos:.1f} GB')
    if bos < 10:
        uyari.append(f'Boş disk {bos:.1f} GB. Yer açmak için çekilen bir repoyu kaldır: git submodule deinit -f -- <yol>/kaynak')

    print('\nRehber testi')
    r = subprocess.run([sys.executable, '-I', os.path.join(KOK, 'araclar', 'rehber_testi.py')], capture_output=True, text=True, encoding='utf-8')
    for satir in r.stdout.splitlines():
        if satir.startswith(('Kartlar:', 'Hiyerarşi:', 'Bağlantılar:', 'Yönlendirme:', 'KALDI')):
            print('  ' + satir)
    if r.returncode:
        uyari.append('Rehber testi kaldı: python -I araclar/rehber_testi.py')

    print('\nYapılacaklar' if uyari else '\nYapılacak bir şey yok.')
    for u in uyari:
        print('  - ' + u)
    print('  - Upstream değişiklikleri için (ağ gerekir): .\\araclar\\guncelle.ps1 -Kontrol')
    sys.exit(1 if uyari else 0)


if __name__ == '__main__':
    main()
