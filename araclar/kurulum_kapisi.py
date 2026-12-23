"""Kurulumdan önce disk kapısı. Kullanım: python -I kurulum_kapisi.py [--gb 5] [--yol C:/]

Boş yer eşiğin altındaysa çıkış kodu 1 verir ve kurmamayı söyler. Kurulacaksa kuralları hatırlatır:
pip --no-cache-dir, ayrı venv, iş bitince venv ve indirilen modelleri silme.
Neden: 16 Ara 2026 yerel ligde pip önbelleği ve modeller C:'yi 156 MB'a düşürdü.
"""
import argparse, shutil, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

a = argparse.ArgumentParser()
a.add_argument('--gb', type=float, default=5.0)
a.add_argument('--yol', default='C:/' if sys.platform == 'win32' else '/')
g = a.parse_args()
bos = shutil.disk_usage(g.yol).free / 1024 ** 3
if bos < g.gb:
    print(f"DUR: {g.yol} üzerinde {bos:.1f} GB boş, eşik {g.gb} GB. Kurma; kullanıcıya yer açmayı sor.")
    sys.exit(1)
print(f"TAMAM: {bos:.1f} GB boş. Kur: ayrı venv, `pip install --no-cache-dir ...`; iş bitince venv'i, "
      "modelleri (~/.cache/huggingface, ~/.paddlex vb.) ve aracın kendi kayıtlarını sil.")
