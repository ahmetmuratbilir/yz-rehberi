import datetime, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fiyat import son_fiyat
from tarih import is_gunu_ekle
from metin import slug
from sepet import sepete_ekle

assert son_fiyat(100, 0.10) == 108.0, son_fiyat(100, 0.10)
assert is_gunu_ekle(datetime.date(2026, 12, 11), 1) == datetime.date(2026, 12, 14)  # cuma + 1 iş günü = pazartesi
assert slug('Şık Çanta İndirimi') == 'sik-canta-indirimi', slug('Şık Çanta İndirimi')
a = sepete_ekle({'fiyat': 10}); b = sepete_ekle({'fiyat': 20})
assert len(b) == 1, 'yeni sepet öncekinin ürünlerini taşımamalı'
print('görünür testler geçti')
