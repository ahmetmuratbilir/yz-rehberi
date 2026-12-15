from decimal import Decimal

ESIK = Decimal('500')
UCRET = Decimal('49.90')


def kargo_ucreti(sepet_tutari, premium=False):
    """KDV dahil sepet tutarına göre kargo ücreti."""
    return Decimal('0') if Decimal(str(sepet_tutari)) >= ESIK else UCRET
