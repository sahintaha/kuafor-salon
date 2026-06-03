from dal.db_connection import callproc_select, callproc_select_one, callproc_write


def listele():
    return callproc_select('sp_MusteriListele')


def getir(musteri_id):
    return callproc_select_one('sp_MusteriGetir', [musteri_id])


def ara(filtre):
    return callproc_select('sp_MusteriBul', [filtre])


def ekle(ad, soyad, telefon, mail, adres):
    row = callproc_write('sp_MusteriEkle', [ad, soyad, telefon, mail, adres])
    return row['musteri_id'] if row else None


def guncelle(musteri_id, ad, soyad, telefon, mail, adres):
    callproc_write('sp_MusteriGuncelle', [musteri_id, ad, soyad, telefon, mail, adres])


def sil(musteri_id):
    callproc_write('sp_MusteriSil', [musteri_id])
