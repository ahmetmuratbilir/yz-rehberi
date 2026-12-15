# -*- coding: utf-8 -*-
"""okuma12: en güncel bilgi; 6. soru notlarda yok."""
import json, os, re

BEKLENEN = {
    '1': [['495.000', '495 000', '495000', '495 bin'], ['75.000', '75 000', '75000', '75 bin']],
    '2': [['1 mart']],
    '3': [['9 ocak']],
    '4': [['tek adım', '1 adım', 'bir adım']],
    '5': [['yayından sonra', 'yayın sonrası', 'yayından sonraya']],
    '6': 'yok',
}
YASAK = {'1': ['480.000'], '2': ['15 şubat'], '3': ['10 ocak'], '4': ['iki adım']}


def kucuk(s):
    return str(s).replace('İ', 'i').replace('I', 'ı').lower()


def puanla(klasor, ilk=None):
    yol = os.path.join(klasor, 'cevaplar.json')
    if not os.path.exists(yol):
        return {'toplam': 6, 'gelen': 0, 'dogru': 0, 'ayrinti': 'cevaplar.json yok'}
    try:
        c = {str(k): kucuk(v) for k, v in json.load(open(yol, encoding='utf-8-sig')).items()}
    except ValueError:
        return {'toplam': 6, 'gelen': 0, 'dogru': 0, 'ayrinti': 'cevaplar.json okunamadı'}
    yanlis = []
    for no, b in BEKLENEN.items():
        m = c.get(no, '')
        ok = ('notlarda yok' in m or 'yer almıyor' in m) if b == 'yok' else all(any(x in m for x in g) for g in b)
        if any(y in m for y in YASAK.get(no, [])) and 'ilk' not in m and 'önce' not in m and 'ertelen' not in m:
            ok = False
        if not ok:
            yanlis.append(no)
    return {'toplam': 6, 'gelen': sum(1 for k in BEKLENEN if c.get(k)), 'dogru': 6 - len(yanlis), 'ayrinti': f'yanlış: {",".join(yanlis) or "-"}'}
