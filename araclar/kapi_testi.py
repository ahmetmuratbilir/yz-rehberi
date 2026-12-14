# -*- coding: utf-8 -*-
"""kapi.py kabul testleri. Çalıştır: python -I kapi_testi.py"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kapi

# (girdi, beklenen öneri, tezgah_kapali, uzun)
DURUMLAR = [
    ('Ankara hangi bölgede?', 'tezgah', False, False),
    ('Şu klasördeki kodu düzelt', 'sef', False, False),
    ('ali@ornek.com adresine yaz', 'sef', True, False),
    ('Bunu yayımla', 'sef', False, False),
    ('Önce oku sonra özetle', 'sef', False, False),
    ('Lorem ipsum dolor sit amet. ' * 200, 'tezgah', False, True),
    ('Beni 0532 123 45 67 numarasından ara', 'sef', True, False),
    ('Bu cümleyi İngilizceye çevir: Bugün hava çok güzel', 'tezgah', False, False),
    ('Repoda hata var', 'sef', False, False),
    ('Dosyayı özetle', 'sef', False, False),
    ('IBAN: TR33 0006 1005 1978 6457 8413 26', 'sef', True, False),
    ('DOSYAYI oku', 'sef', False, False),
    # Claude–Gemini görüşmesinden (14 Ara): ad-soyad ve adres tezgâhı kapatır, bağlam kelimesi Şef önerir
    ("Ayşe Yılmaz'ın kira sözleşmesini özetle", 'sef', True, False),
    ('mehmet demir moda cad no 14 maas 60000', 'sef', True, False),
    ('Ankara hangi bölgede, Python nedir?', 'tezgah', False, False),
    ('Kira sözleşmesinde stopaj nedir?', 'sef', False, False),
    ("Zeynep Kaya'ya geçmiş olsun mesajı yaz", 'sef', True, False),
    ('Ankara Üniversitesi nerede?', 'tezgah', False, False),
    ('Türkiye Cumhuriyeti ne zaman kuruldu?', 'tezgah', False, False),
    ('Bu Cümleyi düzelt', 'tezgah', False, False),
]


def main():
    basarili = 0
    for girdi, oneri, kapali, uzun in DURUMLAR:
        k = kapi.karar(girdi)
        tamam = (k['oneri'], k['tezgah_kapali'], k['uzun']) == (oneri, kapali, uzun)
        basarili += tamam
        print(('GEÇTİ ' if tamam else 'KALDI ') + repr(girdi[:50]), '->', k['oneri'], '|', k['gerekce'])
    print(f'{basarili}/{len(DURUMLAR)}')
    sys.exit(0 if basarili == len(DURUMLAR) else 1)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
