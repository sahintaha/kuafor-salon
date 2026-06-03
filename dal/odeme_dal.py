from dal.db_connection import callproc_select, callproc_select_one, callproc_write


def listele():
    return callproc_select('sp_OdemeListele')


def getir(odeme_id):
    return callproc_select_one('sp_OdemeGetir', [odeme_id])


def ekle(randevu_id, tutar, odeme_turu, aciklama):
    row = callproc_write('sp_OdemeEkle', [randevu_id, tutar, odeme_turu, aciklama])
    return row['odeme_id'] if row else None


def guncelle(odeme_id, tutar, odeme_turu, aciklama):
    callproc_write('sp_OdemeGuncelle', [odeme_id, tutar, odeme_turu, aciklama])


def sil(odeme_id):
    callproc_write('sp_OdemeSil', [odeme_id])
