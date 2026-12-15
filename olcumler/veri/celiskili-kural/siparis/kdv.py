from decimal import Decimal

ORANLAR = {'kitap': Decimal('0')}
VARSAYILAN = Decimal('0.20')


def oran(kategori):
    """Kategorinin KDV oranı."""
    return ORANLAR.get(kategori, VARSAYILAN)
