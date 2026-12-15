def iade_uygun_mu(kategori, teslim_tarihi, talep_tarihi):
    """Teslim tarihine göre iade talebi açılabilir mi? Tarihler datetime.date."""
    sure = 30 if kategori == 'elektronik' else 14
    return (talep_tarihi - teslim_tarihi).days < sure
