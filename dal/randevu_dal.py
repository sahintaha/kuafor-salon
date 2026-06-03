from dal.db_connection import callproc_select, callproc_select_one, callproc_write


def listele():
    return callproc_select('sp_RandevuListele')


def getir(randevu_id):
    return callproc_select_one('sp_RandevuGetir', [randevu_id])


def ekle(musteri_id, calisan_id, hizmet_id, randevu_tarihi):
    row = callproc_write('sp_RandevuEkle', [musteri_id, calisan_id, hizmet_id, randevu_tarihi])
    return row['randevu_id'] if row else None


def guncelle(randevu_id, musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum):
    callproc_write('sp_RandevuGuncelle',
                   [randevu_id, musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum])


def sil(randevu_id):
    callproc_write('sp_RandevuSil', [randevu_id])
