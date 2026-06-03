from dal.db_connection import callproc_select, callproc_select_one, callproc_write


def listele():
    return callproc_select('sp_HizmetListele')


def getir(hizmet_id):
    return callproc_select_one('sp_HizmetGetir', [hizmet_id])


def ekle(hizmet_adi, kategori, sure_dakika, fiyat, aciklama):
    row = callproc_write('sp_HizmetEkle', [hizmet_adi, kategori, sure_dakika, fiyat, aciklama])
    return row['hizmet_id'] if row else None


def guncelle(hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama):
    callproc_write('sp_HizmetGuncelle', [hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama])


def sil(hizmet_id):
    callproc_write('sp_HizmetSil', [hizmet_id])
