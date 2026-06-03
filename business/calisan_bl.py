from dal import calisan_dal


def calisanlari_getir():
    return calisan_dal.listele()


def calisan_getir(calisan_id):
    return calisan_dal.getir(calisan_id)


def calisan_ekle(ad, soyad, telefon, uzmanlik, maas):
    ad = ad.strip()
    soyad = soyad.strip()
    telefon = telefon.strip()
    uzmanlik = uzmanlik.strip()
    if not ad or not soyad or not telefon or not uzmanlik:
        raise ValueError('Ad, soyad, telefon ve uzmanlık alanları zorunludur.')
    if len(telefon) < 10:
        raise ValueError('Telefon numarası en az 10 karakter olmalıdır.')
    try:
        maas = float(maas)
        if maas < 0:
            raise ValueError('Maaş negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir maaş değeri girin.')
    return calisan_dal.ekle(ad, soyad, telefon, uzmanlik, maas)


def calisan_guncelle(calisan_id, ad, soyad, telefon, uzmanlik, maas):
    ad = ad.strip()
    soyad = soyad.strip()
    telefon = telefon.strip()
    uzmanlik = uzmanlik.strip()
    if not ad or not soyad or not telefon or not uzmanlik:
        raise ValueError('Ad, soyad, telefon ve uzmanlık alanları zorunludur.')
    if len(telefon) < 10:
        raise ValueError('Telefon numarası en az 10 karakter olmalıdır.')
    try:
        maas = float(maas)
        if maas < 0:
            raise ValueError('Maaş negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir maaş değeri girin.')
    calisan_dal.guncelle(calisan_id, ad, soyad, telefon, uzmanlik, maas)


def calisan_sil(calisan_id):
    calisan_dal.sil(calisan_id)
