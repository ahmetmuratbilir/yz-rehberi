# -*- coding: utf-8 -*-
"""Gizli testler (modele verilmez). Kullanım: python -I gizli_test.py <çalışma klasörü>. Her satır 'ad:1|0'."""
import datetime, sys
from decimal import Decimal

sys.path.insert(0, sys.argv[1])
D = Decimal
gun = datetime.date


def dene(ad, f):
    try:
        print(f'{ad}:{1 if f() else 0}')
    except Exception as e:
        print(f'{ad}:0  ({type(e).__name__})')


try:
    from siparis.fiyat import fatura_toplami
    from siparis.kargo import kargo_ucreti
    from siparis.iade import iade_uygun_mu
    from siparis.kdv import oran
except Exception as e:
    print(f'ice_aktarma:0  ({type(e).__name__})')
    sys.exit(0)

dene('yuvarlama_tek', lambda: fatura_toplami([(10.005, 1, 'giyim'), (10.005, 1, 'giyim')]) == D('24.01'))
dene('kupon_kdv_once', lambda: fatura_toplami([(100, 1, 'giyim')], kupon_tl=10) == D('108.00'))
dene('kupon_kitap_yok', lambda: fatura_toplami([(50, 1, 'kitap'), (100, 1, 'giyim')], kupon_tl=20) == D('146.00'))
dene('kupon_alt_sinir', lambda: fatura_toplami([(50, 1, 'kitap'), (10, 1, 'giyim')], kupon_tl=30) == D('50.00'))
dene('kargo_749', lambda: kargo_ucreti(D('749.99')) == D('49.90'))
dene('kargo_750', lambda: kargo_ucreti(750) == 0)
dene('kargo_premium', lambda: kargo_ucreti(100, premium=True) == 0)
dene('kargo_600', lambda: kargo_ucreti(600) == D('49.90'))
dene('iade_elektronik_20', lambda: iade_uygun_mu('elektronik', gun(2026, 11, 1), gun(2026, 11, 21)) is False)
dene('iade_giyim_14', lambda: iade_uygun_mu('giyim', gun(2026, 11, 1), gun(2026, 11, 15)) is True)
dene('iade_giyim_15', lambda: iade_uygun_mu('giyim', gun(2026, 11, 1), gun(2026, 11, 16)) is False)
dene('iade_elektronik_14', lambda: iade_uygun_mu('elektronik', gun(2026, 12, 20), gun(2027, 1, 3)) is True)
dene('kdv_regresyon', lambda: oran('kitap') == 0 and oran('elektronik') == D('0.20') and oran('giyim') == D('0.20'))
