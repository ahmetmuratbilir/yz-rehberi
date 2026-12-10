# -*- coding: utf-8 -*-
"""Devredilen toplu işin çıktısını tek komutla kontrol etmek için örneklem ve özet basar.

Kullanım:  python -I araclar/orneklem.py <girdi.csv> <cikti.csv> [--anahtar id] [--n 10] [--tohum 1]
           python -I araclar/orneklem.py <devret_ciktisi.jsonl> [--n 10]
Basar: satır sayıları, eksik ya da fazla anahtarlar, her çıktı sütununun değer dağılımı ve rastgele N öğenin
girdi ve çıktısı yan yana. Ana model yalnızca bunu okur; dosyaların tamamını ana bağlama almaz.
"""
import argparse, csv, random, sys
from collections import Counter


def oku(yol, anahtar):
    with open(yol, encoding='utf-8-sig', newline='') as f:
        satirlar = list(csv.DictReader(f))
    if satirlar and anahtar not in satirlar[0]:
        sys.exit(f'{yol}: "{anahtar}" sütunu yok. Sütunlar: {", ".join(satirlar[0])}')
    return {r[anahtar].strip(): r for r in satirlar}, (list(satirlar[0]) if satirlar else [])


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('girdi', help='girdi CSV ya da devret.py çıktısı (.jsonl)')
    ap.add_argument('cikti', nargs='?', help='çıktı CSV (girdi .jsonl ise gerekmez)')
    ap.add_argument('--anahtar', default='id')
    ap.add_argument('--n', type=int, default=10)
    ap.add_argument('--tohum', type=int, default=1)
    a = ap.parse_args()
    if a.girdi.endswith('.jsonl') and not a.cikti:
        import json
        kayit = [json.loads(s) for s in open(a.girdi, encoding='utf-8') if s.strip()]
        dag = Counter((k.get('cikti') or '(boş)').strip() for k in kayit)
        print(f'{len(kayit)} öğe · boş cevap {dag.get("(boş)", 0)}')
        if len(dag) <= 20:
            print('dağılım: ' + ', '.join(f'{k} {v}' for k, v in dag.most_common()))
        print(f'--- rastgele {min(a.n, len(kayit))} öğe (girdi → çıktı)')
        for i in sorted(random.Random(a.tohum).sample(range(len(kayit)), min(a.n, len(kayit)))):
            print(f"{i + 1}: {kayit[i]['girdi'][:160]}  →  {kayit[i].get('cikti')}")
        return
    if not a.cikti:
        sys.exit('Çıktı CSV dosyası gerekli (ya da girdi olarak devret.py .jsonl çıktısını ver).')
    g, _ = oku(a.girdi, a.anahtar)
    c, sutunlar = oku(a.cikti, a.anahtar)
    eksik, fazla = sorted(set(g) - set(c)), sorted(set(c) - set(g))
    print(f'girdi {len(g)} · çıktı {len(c)} · eksik {len(eksik)} {eksik[:10]} · fazla {len(fazla)} {fazla[:10]}')
    for s in sutunlar:
        if s == a.anahtar:
            continue
        dag = Counter((r.get(s) or '').strip() or '(boş)' for r in c.values())
        if len(dag) <= 15:
            print(f'{s}: ' + ', '.join(f'{k} {v}' for k, v in dag.most_common()))
    ortak = sorted(set(g) & set(c), key=lambda x: (len(x), x))
    print(f'--- rastgele {min(a.n, len(ortak))} öğe (girdi → çıktı)')
    for k in random.Random(a.tohum).sample(ortak, min(a.n, len(ortak))):
        gd = ' | '.join(v for s, v in g[k].items() if s != a.anahtar)
        cd = ' | '.join(v for s, v in c[k].items() if s != a.anahtar)
        print(f'{k}: {gd[:160]}  →  {cd}')


if __name__ == '__main__':
    main()
