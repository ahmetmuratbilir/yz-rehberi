# -*- coding: utf-8 -*-
"""kapi: sipariş için kural tabanlı ön ayırıcı (KURGU §4.1). Model çağırmaz, bedavadır, veriyi hiçbir yere göndermez.

Kullanım:
  python -I kapi.py "Ankara hangi bölgede?"
  echo "metin" | python -I kapi.py

Çıktı (tek satır JSON):
  {"oneri": "tezgah" | "sef", "gerekce": "...", "tezgah_kapali": false, "uzun": false, "isaretler": [...]}

Yalnızca ÖNERİ yapar; kararı kullanıcı verir. Ad-soyad ve adres için yalnızca kaba sezgi vardır;
küçük harfle yazılmış isimleri ve sözleşme içeriğini YAKALAYAMAZ.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from devret import GIZLI  # e-posta, telefon, IBAN, TC no, kart no, anahtar/parola desenleri (tek kaynak)
except Exception:  # devret içe aktarılamazsa en azından e-postayı yakala
    GIZLI = [('e-posta adresi', re.compile(r'[\w.+-]+@[\w-]+\.[A-Za-z]{2,}'))]

UZUN_SINIR = 4000

_TR = str.maketrans({'İ': 'i', 'I': 'ı', 'ı': 'i', 'ç': 'c', 'Ç': 'c', 'ğ': 'g', 'Ğ': 'g',
                     'ö': 'o', 'Ö': 'o', 'ş': 's', 'Ş': 's', 'ü': 'u', 'Ü': 'u'})


def sadelestir(metin):
    """Türkçe büyük/küçük harf ve aksanları düzleştirir; kurallar ek almış kelimeleri de yakalasın."""
    return metin.translate(_TR).lower()


# (ad, gerekçe, desen) — desenler sadeleştirilmiş (ASCII, küçük harf) metne uygulanır; ek almış biçimler için sonuna \w* konur
ISARETLER = [
    ('dosya', 'dosya ya da proje işareti var', re.compile(
        r'\b(dosya|klasor|dizin|repo|commit|github|gitlab|branch|yukle\w*|deploy\w*|npm|pip)\w*\b'
        # kök + \w* 'kuruldu', 'silah', 'indirim' gibi kelimeleri yakalıyordu; bu üçü yalnızca fiil biçimleriyle
        r'|\bkur(?:ar\w*|un|mak|ulum\w*)?\b|\bsil(?:in\w*|er\w*|mek|ip)?\b|\bindir(?:me\w*|ip|in|ir\w*|ecek\w*)?\b'
        r'|[a-z]:[\\/]|~[\\/]|(?:^|\s)[\w.-]+[\\/][\w.-]+[\\/]'
        r'|\.(py|js|ts|tsx|jsx|md|json|html|css|csv|xlsx|docx|pptx|pdf|txt|yaml|yml|sh|ps1|ipynb)\b')),
    ('kod', 'kod isteği var', re.compile(
        r'\bkod\w*\s+(yaz|duzelt|ekle|degistir|incele|calistir|oku|refaktor)\w*'
        r'|\b(yaz|duzelt|incele)\w*\s+kod\w*|\bfonksiyon\w*|\bhata\s+ayikla\w*|\bdebug\w*|\bbetik\w*|\bscript\w*'
        r'|\bbug\b|\brefactor\w*|\bderle\w*|\btest\s+yaz\w*')),
    ('cok_adim', 'çok adımlı iş işareti var', re.compile(
        r'\bonce\b.*\b(sonra|ardindan)\b|\bplan\w*|\bproje\w*|\badim\s*adim\b|\bdaha\s+sonra\b|\bardindan\b')),
    ('disari', 'dışarı çıkış işareti var', re.compile(
        r'\b(yayimla|yayinla|yayin|paylas|postala|tweet)\w*|\bmusteri\w*\s+(gonder|ilet|at)\w*|\bgonder\w*\s+musteri\w*')),
]


# Kişisel bilgi sezgisi (Claude–Gemini görüşmesi, 14 Ara): bulunursa tezgâh KAPANIR (fail-closed).
_BUYUK = r"[A-ZÇĞİÖŞÜ][a-zçğıöşü]+"
AD_SOYAD = re.compile(rf"\b({_BUYUK})\s+({_BUYUK})(?:['’][a-zçğıöşü]+)?\b")
# Ad-soyad sanılmasın: ikinci kelimesi bunlarla başlayan yer/kurum adları ve ilk kelimesi bilinen yer/ürün olanlar
YER_EKI = ('Üniversite', 'Cadde', 'Sokağ', 'Sokak', 'Bölge', 'Cumhuriyet', 'Deniz', 'Göl', 'Nehr', 'Dağ', 'Ova',
           'İl', 'Mahalle', 'Bakanlığ', 'Belediye', 'Hastane', 'Lise', 'Okul', 'Şirket', 'Kıta', 'Okyanus', 'Körfez')
BILINEN = {'Türkiye', 'Ankara', 'İstanbul', 'İzmir', 'Avrupa', 'Asya', 'Amerika', 'Karadeniz', 'Akdeniz', 'Ege',
           'Marmara', 'Python', 'Java', 'Google', 'Microsoft', 'Apple', 'Claude', 'Gemini', 'Windows', 'Excel',
           'Word', 'Birleşik', 'Kuzey', 'Güney', 'Doğu', 'Batı', 'Orta', 'Yeni', 'Eski', 'Büyük', 'Küçük'}
# Cümle başında büyük harfle gelen sıradan kelimeler (sadeleştirilmiş): ad sanılmasın
YAYGIN = {'bu', 'su', 'o', 'bir', 've', 'ama', 'ben', 'sen', 'biz', 'siz', 'lutfen', 'merhaba', 'selam', 'bunu',
          'sunu', 'her', 'hangi', 'ne', 'nasil', 'neden', 'kim', 'bana', 'sana', 'simdi', 'bugun', 'yarin'}
ADRES = re.compile(r"\b(mah|mahalle\w*|cad|cadde\w*|sok|sokak\w*|sk|bulvar\w*|apt|apartman\w*)\b\.?[^\n]{0,40}?\b(no|numara)\b\s*[:.]?\s*\d+")
# Bağlam kelimeleri: kişisel içerik olabilir; tezgâh açık kalır ama Şef önerilir (genel soru da olabilir).
BAGLAM = re.compile(r"\b(sozlesme|kira|maas|bordro|hasta|tahlil|recete|musteri|fatura|dava|tapu|kimlik|sigorta|kredi|borc)\w*")


def kisisel(metin):
    """Kaba kişisel bilgi sezgisi. (ad, gerekçe) listesi döndürür."""
    bulunan = []
    for m in AD_SOYAD.finditer(metin):
        ilk, ikinci = m.group(1), m.group(2)
        if ilk in BILINEN or ikinci in BILINEN or ikinci.startswith(YER_EKI) or sadelestir(ilk) in YAYGIN:
            continue
        bulunan.append(('ad-soyad olabilir', m.group(0)))
        break
    if ADRES.search(sadelestir(metin)):
        bulunan.append(('adres olabilir', ''))
    return [ad for ad, _ in bulunan]


def madde_sayisi(metin):
    return len(re.findall(r'(?m)^\s*(?:\d+[.)]|[-*•])\s+\S', metin))


def karar(metin):
    metin = metin or ''
    gizli = sorted({ad for ad, desen in GIZLI if desen.search(metin)})
    if gizli:
        return {'oneri': 'sef', 'gerekce': 'gizli veri var (' + ', '.join(gizli) + '): tezgâh kapalı',
                'tezgah_kapali': True, 'uzun': False, 'isaretler': ['gizli']}
    kis = kisisel(metin)
    if kis:
        return {'oneri': 'sef', 'gerekce': 'kişisel bilgi olabilir (' + ', '.join(kis) + '): tezgâh kapalı',
                'tezgah_kapali': True, 'uzun': False, 'isaretler': ['kisisel']}
    s = sadelestir(metin)
    bulunan = [(ad, g) for ad, g, d in ISARETLER if d.search(s)]
    if BAGLAM.search(s):
        bulunan.append(('baglam', 'kişisel içerik olabilir (sözleşme, kira, maaş…)'))
    if madde_sayisi(metin) > 3 and not any(ad == 'cok_adim' for ad, _ in bulunan):
        bulunan.append(('cok_adim', 'çok adımlı iş işareti var'))
    if bulunan:
        return {'oneri': 'sef', 'gerekce': ', '.join(g for _, g in bulunan), 'tezgah_kapali': False,
                'uzun': len(metin) > UZUN_SINIR, 'isaretler': [ad for ad, _ in bulunan]}
    if len(metin) > UZUN_SINIR:
        return {'oneri': 'tezgah', 'gerekce': 'uzun belge, gizli veri yok (Gemini ve Cohere öne alınır)',
                'tezgah_kapali': False, 'uzun': True, 'isaretler': []}
    return {'oneri': 'tezgah', 'gerekce': 'kısa soru, gizli veri yok', 'tezgah_kapali': False, 'uzun': False, 'isaretler': []}


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        return
    if len(sys.argv) > 1:
        metin = ' '.join(sys.argv[1:])
    else:
        metin = sys.stdin.buffer.read().decode('utf-8', 'replace')
    print(json.dumps(karar(metin), ensure_ascii=False))


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
