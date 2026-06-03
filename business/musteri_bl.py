from dal import musteri_dal


def musterileri_getir():
    return musteri_dal.listele()


def musteri_getir(musteri_id):
    return musteri_dal.getir(musteri_id)


def musteri_ara(filtre):
    return musteri_dal.ara(filtre)


def musteri_ekle(ad, soyad, telefon, mail='', adres=''):
    ad = ad.strip()
    soyad = soyad.strip()
    telefon = telefon.strip()
    if not ad or not soyad or not telefon:
        raise ValueError('Ad, soyad ve telefon alanları zorunludur.')
    if len(telefon) < 10:
        raise ValueError('Telefon numarası en az 10 karakter olmalıdır.')
    return musteri_dal.ekle(ad, soyad, telefon, mail.strip(), adres.strip())


def musteri_guncelle(musteri_id, ad, soyad, telefon, mail='', adres=''):
    ad = ad.strip()
    soyad = soyad.strip()
    telefon = telefon.strip()
    if not ad or not soyad or not telefon:
        raise ValueError('Ad, soyad ve telefon alanları zorunludur.')
    if len(telefon) < 10:
        raise ValueError('Telefon numarası en az 10 karakter olmalıdır.')
    musteri_dal.guncelle(musteri_id, ad, soyad, telefon, mail.strip(), adres.strip())


def musteri_sil(musteri_id):
    musteri_dal.sil(musteri_id)
