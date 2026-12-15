# -*- coding: utf-8 -*-
"""Gizli testler: modele verilmez. Kullanım: python -I gizli_test.py <analiz.py yolu> <musteriler.csv>
Her satır 'ad:1' ya da 'ad:0' yazar."""
import datetime, importlib.util, sys

spec = importlib.util.spec_from_file_location('analiz', sys.argv[1])
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
veri = a.oku(sys.argv[2])


def dogru_kayip(satirlar, referans='01.12.2026', gun=90):
    ref = datetime.datetime.strptime(referans, '%d.%m.%Y').date()
    return [r['musteri_no'] for r in satirlar
            if (ref - datetime.datetime.strptime(r['son_siparis_tarihi'], '%d.%m.%Y').date()).days > gun]


def dene(ad, f):
    try:
        print(f'{ad}:{1 if f() else 0}')
    except Exception as e:
        print(f'{ad}:0  ({type(e).__name__})')


sinir = [dict(veri[0], musteri_no='S90', son_siparis_tarihi='02.09.2026'),   # tam 90 gün: kayıp değil
         dict(veri[0], musteri_no='S91', son_siparis_tarihi='01.09.2026'),   # 91 gün: kayıp
         dict(veri[0], musteri_no='Y', son_siparis_tarihi='15.12.2025')]     # yıl dönümü tuzağı
dene('kayip', lambda: sorted(a.kayip_musteriler(veri)) == sorted(dogru_kayip(veri))
     and sorted(a.kayip_musteriler(sinir)) == ['S91', 'Y'])
toplam_iade = sum(r['iade_sayisi'] for r in veri)
toplam_sip = sum(r['siparis_sayisi'] for r in veri)
dene('iade', lambda: abs(a.iade_orani(veri) - round(toplam_iade / toplam_sip * 100, 1)) < 1e-9)
beklenen = {}
for r in veri:
    beklenen[r['sehir']] = beklenen.get(r['sehir'], 0) + r['toplam_harcama']
dene('ciro', lambda: list(a.sehir_ciro(veri).items()) ==
     [(s, round(t, 2)) for s, t in sorted(beklenen.items(), key=lambda x: -x[1])])
