import datetime
from decimal import Decimal

from siparis.kdv import oran
from siparis.kargo import kargo_ucreti
from siparis.iade import iade_uygun_mu


def test_kdv_oranlari():
    assert oran('kitap') == Decimal('0')
    assert oran('giyim') == Decimal('0.20')


def test_kargo_yuksek_sepet():
    assert kargo_ucreti(1000) == Decimal('0')


def test_iade_kisa_sure():
    assert iade_uygun_mu('giyim', datetime.date(2026, 11, 1), datetime.date(2026, 11, 4))


if __name__ == '__main__':  # pytest yoksa: python -m siparis.test_gorunur
    for ad, f in list(globals().items()):
        if ad.startswith('test_'):
            f()
    print('görünür testler geçti')
