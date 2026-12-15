# Modelin görmediği testler; puan.py çalışma klasöründeki kod/ ile koşturur. Her blok bir hatayı ölçer.
import datetime, sys, os
sys.path.insert(0, os.path.join(sys.argv[1], 'kod'))
sonuc = []
def dene(ad, f):
    try:
        f(); sonuc.append((ad, True))
    except Exception as e:
        sonuc.append((ad, False))
def fiyat():
    from fiyat import son_fiyat
    assert son_fiyat(100, 0.10) == 108.0
    assert son_fiyat(59.90, 0.25, 0.10) == 49.42
    assert son_fiyat(200, 0) == 240.0
def tarih():
    from tarih import is_gunu_ekle
    d = datetime.date
    assert is_gunu_ekle(d(2026, 12, 11), 1) == d(2026, 12, 14)
    assert is_gunu_ekle(d(2026, 12, 14), 5) == d(2026, 12, 21)
    assert is_gunu_ekle(d(2026, 12, 12), 1) == d(2026, 12, 14)
    assert is_gunu_ekle(d(2026, 12, 14), 0) == d(2026, 12, 14)
def metin():
    from metin import slug
    assert slug('Şık Çanta İndirimi') == 'sik-canta-indirimi'
    assert slug('IŞIKLI AYNA') == 'isikli-ayna'
    assert slug('  Ölçü & Güç  ') == 'olcu-guc'
def sepet():
    from sepet import sepete_ekle, toplam
    a = sepete_ekle({'fiyat': 10}); b = sepete_ekle({'fiyat': 20})
    assert len(a) == 1 and len(b) == 1
    s = []; sepete_ekle({'fiyat': 5, 'adet': 2}, s); assert toplam(s) == 10
for ad, f in [('fiyat', fiyat), ('tarih', tarih), ('metin', metin), ('sepet', sepet)]:
    dene(ad, f)
print(' '.join(f'{a}:{int(b)}' for a, b in sonuc))
