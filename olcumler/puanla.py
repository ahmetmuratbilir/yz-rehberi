# -*- coding: utf-8 -*-
"""Etiketleme çıktısını cevap anahtarıyla puanlar ve istenirse olcumler.jsonl'e bir satır ekler.

Kullanım:
  python -I olcumler/puanla.py <cevap_anahtari.csv> <cikti.csv|cikti.jsonl> [--yaz --is yorum300 --yol "groq doğrudan" --maliyet 0 --sure 330 --not "..."]

Çıktı CSV ise anahtarla aynı id sütununu taşımalı. JSONL ise devret.py biçimidir ({"girdi", "cikti"}), sıra anahtarla aynıdır;
"cikti" alanı "olumsuz,fiyat", "1\tolumsuz\tfiyat" ya da {"duygu": ..., "kategori": ...} olabilir.
"""
import argparse, csv, json, os, re, sys, time
from collections import Counter

KAYIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'olcumler.jsonl')


def anahtar_oku(yol):
    with open(yol, encoding='utf-8-sig', newline='') as f:
        r = list(csv.DictReader(f))
    alanlar = [k for k in r[0] if k != 'id']
    return r, alanlar


def coz(deger, alanlar):
    if deger is None:
        return None
    if isinstance(deger, dict):
        return [str(deger.get(a, '')).strip() for a in alanlar]
    s = str(deger).strip()
    if s.startswith('{'):
        try:
            return coz(json.loads(s), alanlar)
        except ValueError:
            pass
    p = [x.strip().strip('"') for x in re.split(r'[\t,|;]', s) if x.strip()]
    if p and p[0].isdigit():
        p = p[1:]
    return p[:len(alanlar)]


def cikti_oku(yol, anahtar, alanlar):
    if yol.endswith('.jsonl'):
        with open(yol, encoding='utf-8') as f:
            satirlar = [json.loads(l) for l in f if l.strip()]
        return {a['id']: coz(s.get('cikti'), alanlar) for a, s in zip(anahtar, satirlar)}
    with open(yol, encoding='utf-8-sig', newline='') as f:
        return {r['id'].strip(): [(r.get(a) or '').strip() for a in alanlar] for r in csv.DictReader(f)}


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('anahtar'); ap.add_argument('cikti')
    ap.add_argument('--yaz', action='store_true', help='sonucu olcumler.jsonl dosyasına ekle')
    ap.add_argument('--is'); ap.add_argument('--yol'); ap.add_argument('--model')
    ap.add_argument('--maliyet', type=float, help='Claude tarafı, API karşılığı $')
    ap.add_argument('--sure', type=float, help='saniye'); ap.add_argument('--not', dest='notu')
    a = ap.parse_args()
    anahtar, alanlar = anahtar_oku(a.anahtar)
    cikti = cikti_oku(a.cikti, anahtar, alanlar)
    n = len(anahtar)
    gelen = sum(1 for r in anahtar if cikti.get(r['id']))
    dogru = {al: sum(1 for r in anahtar if (cikti.get(r['id']) or [None] * len(alanlar))[i:i + 1] == [r[al]]) for i, al in enumerate(alanlar)}
    hepsi = sum(1 for r in anahtar if cikti.get(r['id']) == [r[al] for al in alanlar])
    hatalar = Counter((tuple(r[al] for al in alanlar), tuple(cikti.get(r['id']) or ())) for r in anahtar
                      if cikti.get(r['id']) and cikti.get(r['id']) != [r[al] for al in alanlar])
    print(f'gelen {gelen}/{n} · ' + ' · '.join(f'{al} {d}/{n}' for al, d in dogru.items()) + f' · hepsi doğru {hepsi}/{n} ({100 * hepsi / n:.1f}%)'
          + (f' · gelenlerde {hepsi}/{gelen}' if gelen < n else ''))
    for (b, g), s in hatalar.most_common(5):
        print(f'  {s} × beklenen {"/".join(b)} → gelen {"/".join(g)}')
    if a.yaz:
        kayit = {'tarih': time.strftime('%Y-%m-%d'), 'is': getattr(a, 'is'), 'yol': a.yol, 'model': a.model,
                 'toplam': n, 'gelen': gelen, 'dogru': hepsi, 'oran': round(hepsi / n, 4), 'maliyet_usd': a.maliyet, 'sure_sn': a.sure, 'not': a.notu}
        with open(KAYIT, 'a', encoding='utf-8') as f:
            f.write(json.dumps(kayit, ensure_ascii=False) + '\n')
        print('olcumler.jsonl: 1 satır eklendi')


if __name__ == '__main__':
    main()
