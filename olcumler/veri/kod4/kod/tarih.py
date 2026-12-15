import datetime


def is_gunu_ekle(baslangic, gun):
    """Başlangıç tarihine `gun` iş günü ekler; cumartesi ve pazar sayılmaz."""
    tarih = baslangic
    eklenen = 0
    while eklenen <= gun:
        tarih += datetime.timedelta(days=1)
        if tarih.weekday() < 5:
            eklenen += 1
    return tarih
