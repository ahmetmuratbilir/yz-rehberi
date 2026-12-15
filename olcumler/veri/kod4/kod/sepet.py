def sepete_ekle(urun, sepet=[]):
    """Ürünü sepete ekler ve sepeti döndürür. Sepet verilmezse yeni bir sepet açılır."""
    sepet.append(urun)
    return sepet


def toplam(sepet):
    return sum(u['fiyat'] * u.get('adet', 1) for u in sepet)
