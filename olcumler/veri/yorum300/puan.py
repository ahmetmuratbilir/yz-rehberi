# -*- coding: utf-8 -*-
"""yorum300: sonuc.csv'yi cevap anahtarıyla karşılaştırır (duygu ve kategori birlikte doğru)."""
import csv, os


def puanla(klasor, ilk=None):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cevap_anahtari.csv'), encoding='utf-8') as f:
        anahtar = list(csv.DictReader(f))[:ilk or None]
    yol = os.path.join(klasor, 'sonuc.csv')
    if not os.path.exists(yol):
        return {'toplam': len(anahtar), 'gelen': 0, 'dogru': 0, 'ayrinti': 'sonuc.csv yok'}
    with open(yol, encoding='utf-8-sig', newline='') as f:
        s = {(r.get('id') or '').strip(): r for r in csv.DictReader(f)}
    g = lambda i, a: (s.get(i, {}).get(a) or '').strip().lower()
    gelen = sum(1 for r in anahtar if r['id'] in s)
    dogru = sum(1 for r in anahtar if (g(r['id'], 'duygu'), g(r['id'], 'kategori')) == (r['duygu'], r['kategori']))
    return {'toplam': len(anahtar), 'gelen': gelen, 'dogru': dogru, 'eksik': gelen < len(anahtar),
            'ayrinti': f'{dogru}/{len(anahtar)} iki alan birlikte doğru'}
