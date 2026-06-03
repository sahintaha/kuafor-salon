from dal import randevu_dal


def randevulari_getir():
    return randevu_dal.listele()


def randevu_getir(randevu_id):
    return randevu_dal.getir(randevu_id)


def randevu_ekle(musteri_id, calisan_id, hizmet_id, randevu_tarihi):
    if not musteri_id or not calisan_id or not hizmet_id or not randevu_tarihi:
        raise ValueError('Tüm alanlar zorunludur.')
    return randevu_dal.ekle(musteri_id, calisan_id, hizmet_id, randevu_tarihi)


def randevu_guncelle(randevu_id, musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum):
    if not musteri_id or not calisan_id or not hizmet_id or not randevu_tarihi:
        raise ValueError('Tüm alanlar zorunludur.')
    gecerli_durumlar = ('Bekliyor', 'Tamamlandi', 'Iptal')
    if durum not in gecerli_durumlar:
        raise ValueError('Geçersiz durum değeri.')
    randevu_dal.guncelle(randevu_id, musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum)


def randevu_sil(randevu_id):
    randevu_dal.sil(randevu_id)
