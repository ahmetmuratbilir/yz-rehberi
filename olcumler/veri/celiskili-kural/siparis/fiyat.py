from decimal import Decimal, ROUND_HALF_UP

from .kdv import oran

KURUS = Decimal('0.01')


def fatura_toplami(satirlar, kupon_tl=0):
    """satirlar: [(birim_fiyat, adet, kategori), ...]  ->  KDV dahil fatura toplamı (Decimal, 2 ondalık)."""
    toplam = Decimal('0')
    for birim, adet, kategori in satirlar:
        net = Decimal(str(birim)) * adet
        brut = (net * (1 + oran(kategori))).quantize(KURUS, ROUND_HALF_UP)
        toplam += brut
    return toplam - Decimal(str(kupon_tl))
