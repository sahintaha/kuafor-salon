from dal import odeme_dal


def odemeleri_getir():
    return odeme_dal.listele()


def odeme_getir(odeme_id):
    return odeme_dal.getir(odeme_id)


def odeme_ekle(randevu_id, tutar, odeme_turu, aciklama=''):
    if not randevu_id:
        raise ValueError('Randevu seçilmesi zorunludur.')
    try:
        tutar = float(tutar)
        if tutar < 0:
            raise ValueError('Tutar negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir tutar değeri girin.')
    gecerli_turler = ('Nakit', 'Kredi Karti', 'Banka Transferi')
    if odeme_turu not in gecerli_turler:
        raise ValueError('Geçersiz ödeme türü.')
    return odeme_dal.ekle(randevu_id, tutar, odeme_turu, aciklama.strip())


def odeme_guncelle(odeme_id, tutar, odeme_turu, aciklama=''):
    try:
        tutar = float(tutar)
        if tutar < 0:
            raise ValueError('Tutar negatif olamaz.')
    except (TypeError, ValueError):
        raise ValueError('Geçerli bir tutar değeri girin.')
    gecerli_turler = ('Nakit', 'Kredi Karti', 'Banka Transferi')
    if odeme_turu not in gecerli_turler:
        raise ValueError('Geçersiz ödeme türü.')
    odeme_dal.guncelle(odeme_id, tutar, odeme_turu, aciklama.strip())


def odeme_sil(odeme_id):
    odeme_dal.sil(odeme_id)
