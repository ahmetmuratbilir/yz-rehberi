import re

CEVIR = str.maketrans('çğöşü', 'cgosu')


def slug(baslik):
    """Türkçe başlığı URL parçasına çevirir: küçük harf, Türkçe karakterler Latin, boşluklar tire."""
    s = baslik.lower().translate(CEVIR)
    s = re.sub(r'[^a-z0-9]+', '-', s)
    return s.strip('-')
