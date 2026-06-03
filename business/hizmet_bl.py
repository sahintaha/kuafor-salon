from dal import hizmet_dal


def hizmetleri_getir():
    return hizmet_dal.listele()


def hizmet_getir(hizmet_id):
    return hizmet_dal.getir(hizmet_id)


def hizmet_ekle(hizmet_adi, kategori, sure_dakika, fiyat, aciklama=''):
    hizmet_adi = hizmet_adi.strip()
    kategori = kategori.strip()
    if not hizmet_adi or not kategori:
        raise ValueError('Hizmet adı ve kategori zorunludur.')
    try:
        sure_dakika = int(sure_dakika)
        if sure_dakika <= 0:
            raise ValueError('Süre 0\'dan büyük olmalıdır.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir süre değeri girin.')
    try:
        fiyat = float(fiyat)
        if fiyat < 0:
            raise ValueError('Fiyat negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir fiyat değeri girin.')
    return hizmet_dal.ekle(hizmet_adi, kategori, sure_dakika, fiyat, aciklama.strip())


def hizmet_guncelle(hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama=''):
    hizmet_adi = hizmet_adi.strip()
    kategori = kategori.strip()
    if not hizmet_adi or not kategori:
        raise ValueError('Hizmet adı ve kategori zorunludur.')
    try:
        sure_dakika = int(sure_dakika)
        if sure_dakika <= 0:
            raise ValueError('Süre 0\'dan büyük olmalıdır.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir süre değeri girin.')
    try:
        fiyat = float(fiyat)
        if fiyat < 0:
            raise ValueError('Fiyat negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir fiyat değeri girin.')
    hizmet_dal.guncelle(hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama.strip())


def hizmet_sil(hizmet_id):
    hizmet_dal.sil(hizmet_id)
