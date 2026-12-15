def son_fiyat(liste_fiyati, indirim_orani, kdv_orani=0.20):
    """İndirim KDV'siz fiyata uygulanır, KDV sonra eklenir. Sonuç kuruşa yuvarlanır."""
    kdvli = liste_fiyati * (1 + kdv_orani)
    return round(kdvli - liste_fiyati * indirim_orani, 2)
