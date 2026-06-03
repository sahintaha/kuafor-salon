from dal.db_connection import callproc_select, callproc_select_one, callproc_write


def listele():
    return callproc_select('sp_CalisanListele')


def getir(calisan_id):
    return callproc_select_one('sp_CalisanGetir', [calisan_id])


def ekle(ad, soyad, telefon, uzmanlik, maas):
    row = callproc_write('sp_CalisanEkle', [ad, soyad, telefon, uzmanlik, maas])
    return row['calisan_id'] if row else None


def guncelle(calisan_id, ad, soyad, telefon, uzmanlik, maas):
    callproc_write('sp_CalisanGuncelle', [calisan_id, ad, soyad, telefon, uzmanlik, maas])


def sil(calisan_id):
    callproc_write('sp_CalisanSil', [calisan_id])
