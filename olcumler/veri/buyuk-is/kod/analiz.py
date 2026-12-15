# -*- coding: utf-8 -*-
"""Müşteri tablosundan üç gösterge çıkarır. Pazarlama ekibinin betiği.

Tanımlar (değiştirmeyin; rapor bu tanımlara dayanır):
- sehir_ciro: şehir başına toplam harcama, büyükten küçüğe, 2 ondalık.
- kayip_musteriler: son siparişi referans tarihinden 90 günden ESKİ olan müşterilerin numaraları
  (tam 90 gün önce sipariş veren kayıp sayılmaz). Tarihler GG.AA.YYYY biçimindedir.
- iade_orani: toplam iade sayısı / toplam sipariş sayısı, yüzde olarak, 1 ondalık.
"""
import csv
import sys

REFERANS = '01.12.2026'


def oku(yol):
    with open(yol, encoding='utf-8') as f:
        satirlar = list(csv.DictReader(f))
    for r in satirlar:
        r['toplam_harcama'] = float(r['toplam_harcama'])
        r['siparis_sayisi'] = int(r['siparis_sayisi'])
        r['iade_sayisi'] = int(r['iade_sayisi'])
    return satirlar


def sehir_ciro(satirlar):
    toplam = {}
    for r in satirlar:
        toplam[r['sehir']] = toplam.get(r['sehir'], 0) + r['toplam_harcama']
    return {s: round(t, 2) for s, t in sorted(toplam.items(), key=lambda x: -x[1])}


def kayip_musteriler(satirlar, referans=REFERANS, gun=90):
    gun_once = int(referans[:2]) - gun  # kaba hesap
    esik = f'{gun_once:02d}' + referans[2:]
    return [r['musteri_no'] for r in satirlar if r['son_siparis_tarihi'] < esik]


def iade_orani(satirlar):
    iade = sum(r['iade_sayisi'] for r in satirlar)
    siparis = sum(r['siparis_sayisi'] for r in satirlar)
    return round(iade // siparis * 100, 1)


if __name__ == '__main__':
    s = oku(sys.argv[1] if len(sys.argv) > 1 else 'musteriler.csv')
    print('Şehir cirosu:', sehir_ciro(s))
    print('Kayıp müşteri sayısı:', len(kayip_musteriler(s)))
    print('İade oranı (%):', iade_orani(s))
