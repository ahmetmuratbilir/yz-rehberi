"""Kurulumdan önce disk kapısı. Kullanım: python -I kurulum_kapisi.py [--gb 5] [--yol <kurulum klasörü>]

Hem kurulum klasörünün sürücüsünü hem ev klasörünün sürücüsünü denetler (pip ve model önbellekleri
varsayılan olarak ev klasörüne yazar). Biri eşiğin altındaysa çıkış kodu 1 verir ve kurmamayı söyler.
Kurulacaksa kuralları hatırlatır: pip --no-cache-dir, ayrı venv, iş bitince venv ve indirilen modelleri silme.
Neden: 16 Ara 2026 yerel ligde pip önbelleği ve modeller C:'yi 156 MB'a düşürdü.
"""
import argparse, math, os, shutil, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def var_olan_ust(yol):
    yol = os.path.abspath(yol)
    while not os.path.exists(yol):
        ust = os.path.dirname(yol)
        if ust == yol:
            break
        yol = ust
    return yol


a = argparse.ArgumentParser()
a.add_argument('--gb', type=float, default=5.0)
a.add_argument('--yol', default=os.getcwd(), help='kurulumun yapılacağı klasör (henüz yoksa da olur)')
g = a.parse_args()
if not math.isfinite(g.gb) or g.gb <= 0:
    a.error('--gb pozitif bir sayı olmalı')

yerler = {}
for y in (var_olan_ust(g.yol), os.path.expanduser('~')):
    yerler.setdefault(os.path.splitdrive(y)[0].upper() or os.sep, y)
dur = False
for surucu, y in yerler.items():
    try:
        bos = shutil.disk_usage(y).free / 1024 ** 3
    except OSError as e:
        print(f"DUR: {y} denetlenemedi ({e}). Kurma.")
        sys.exit(1)
    if bos < g.gb:
        print(f"DUR: {surucu} sürücüsünde {bos:.1f} GB boş, eşik {g.gb:g} GB. Kurma; kullanıcıya yer açmayı sor.")
        dur = True
    else:
        print(f"TAMAM: {surucu} sürücüsünde {bos:.1f} GB boş.")
if dur:
    sys.exit(1)
print("Kur: ayrı venv, `pip install --no-cache-dir ...`; iş bitince venv'i, modelleri "
      "(~/.cache/huggingface, ~/.paddlex vb.) ve aracın kendi kayıtlarını sil.")
