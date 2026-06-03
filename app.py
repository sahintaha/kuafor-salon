from flask import Flask, render_template, request, redirect, url_for, flash
from business import musteri_bl, calisan_bl, hizmet_bl, randevu_bl, odeme_bl
from dal.db_connection import callproc_select_one
import mysql.connector

app = Flask(__name__)
app.secret_key = 'kuafor_salon_gizli_anahtar_2026'


# ── Yardımcı: hataları kullanıcıya göster ─────────────────────────────────────
def hata_mesaji(e):
    msg = str(e)
    if 'calisan secilen tarih' in msg or 'Duplicate entry' in msg:
        return msg
    if hasattr(e, 'msg'):
        return e.msg
    return msg


# ── Anasayfa ──────────────────────────────────────────────────────────────────
@app.route('/')
def anasayfa():
    musteri_sayisi  = len(musteri_bl.musterileri_getir())
    calisan_sayisi  = len(calisan_bl.calisanlari_getir())
    hizmet_sayisi   = len(hizmet_bl.hizmetleri_getir())
    randevu_sayisi  = len(randevu_bl.randevulari_getir())
    odeme_sayisi    = len(odeme_bl.odemeleri_getir())
    son_randevular  = randevu_bl.randevulari_getir()[:5]
    return render_template('index.html',
                           musteri_sayisi=musteri_sayisi,
                           calisan_sayisi=calisan_sayisi,
                           hizmet_sayisi=hizmet_sayisi,
                           randevu_sayisi=randevu_sayisi,
                           odeme_sayisi=odeme_sayisi,
                           son_randevular=son_randevular)


# ── MÜŞTERİLER ────────────────────────────────────────────────────────────────
@app.route('/musteriler')
def musteriler():
    filtre = request.args.get('q', '').strip()
    liste = musteri_bl.musteri_ara(filtre) if filtre else musteri_bl.musterileri_getir()
    return render_template('musteriler/liste.html', musteriler=liste, filtre=filtre)


@app.route('/musteriler/ekle', methods=['GET', 'POST'])
def musteri_ekle():
    if request.method == 'POST':
        try:
            musteri_bl.musteri_ekle(
                request.form.get('ad', ''),
                request.form.get('soyad', ''),
                request.form.get('telefon', ''),
                request.form.get('mail', ''),
                request.form.get('adres', '')
            )
            flash('Müşteri başarıyla eklendi.', 'success')
            return redirect(url_for('musteriler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    return render_template('musteriler/form.html', musteri=None, baslik='Müşteri Ekle')


@app.route('/musteriler/<int:musteri_id>/duzenle', methods=['GET', 'POST'])
def musteri_duzenle(musteri_id):
    if request.method == 'POST':
        try:
            musteri_bl.musteri_guncelle(
                musteri_id,
                request.form.get('ad', ''),
                request.form.get('soyad', ''),
                request.form.get('telefon', ''),
                request.form.get('mail', ''),
                request.form.get('adres', '')
            )
            flash('Müşteri bilgileri güncellendi.', 'success')
            return redirect(url_for('musteriler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    musteri = musteri_bl.musteri_getir(musteri_id)
    if not musteri:
        flash('Müşteri bulunamadı.', 'warning')
        return redirect(url_for('musteriler'))
    return render_template('musteriler/form.html', musteri=musteri, baslik='Müşteri Düzenle')


@app.route('/musteriler/<int:musteri_id>/sil', methods=['POST'])
def musteri_sil(musteri_id):
    try:
        musteri_bl.musteri_sil(musteri_id)
        flash('Müşteri silindi.', 'success')
    except Exception as e:
        flash(hata_mesaji(e), 'danger')
    return redirect(url_for('musteriler'))


# ── ÇALIŞANLAR ────────────────────────────────────────────────────────────────
@app.route('/calisanlar')
def calisanlar():
    liste = calisan_bl.calisanlari_getir()
    return render_template('calisanlar/liste.html', calisanlar=liste)


@app.route('/calisanlar/ekle', methods=['GET', 'POST'])
def calisan_ekle():
    if request.method == 'POST':
        try:
            calisan_bl.calisan_ekle(
                request.form.get('ad', ''),
                request.form.get('soyad', ''),
                request.form.get('telefon', ''),
                request.form.get('uzmanlik', ''),
                request.form.get('maas', '0')
            )
            flash('Çalışan başarıyla eklendi.', 'success')
            return redirect(url_for('calisanlar'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    return render_template('calisanlar/form.html', calisan=None, baslik='Çalışan Ekle')


@app.route('/calisanlar/<int:calisan_id>/duzenle', methods=['GET', 'POST'])
def calisan_duzenle(calisan_id):
    if request.method == 'POST':
        try:
            calisan_bl.calisan_guncelle(
                calisan_id,
                request.form.get('ad', ''),
                request.form.get('soyad', ''),
                request.form.get('telefon', ''),
                request.form.get('uzmanlik', ''),
                request.form.get('maas', '0')
            )
            flash('Çalışan bilgileri güncellendi.', 'success')
            return redirect(url_for('calisanlar'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    calisan = calisan_bl.calisan_getir(calisan_id)
    if not calisan:
        flash('Çalışan bulunamadı.', 'warning')
        return redirect(url_for('calisanlar'))
    return render_template('calisanlar/form.html', calisan=calisan, baslik='Çalışan Düzenle')


@app.route('/calisanlar/<int:calisan_id>/sil', methods=['POST'])
def calisan_sil(calisan_id):
    try:
        calisan_bl.calisan_sil(calisan_id)
        flash('Çalışan silindi.', 'success')
    except Exception as e:
        flash(hata_mesaji(e), 'danger')
    return redirect(url_for('calisanlar'))


# ── HİZMETLER ────────────────────────────────────────────────────────────────
@app.route('/hizmetler')
def hizmetler():
    liste = hizmet_bl.hizmetleri_getir()
    return render_template('hizmetler/liste.html', hizmetler=liste)


@app.route('/hizmetler/ekle', methods=['GET', 'POST'])
def hizmet_ekle():
    if request.method == 'POST':
        try:
            hizmet_bl.hizmet_ekle(
                request.form.get('hizmet_adi', ''),
                request.form.get('kategori', ''),
                request.form.get('sure_dakika', '30'),
                request.form.get('fiyat', '0'),
                request.form.get('aciklama', '')
            )
            flash('Hizmet başarıyla eklendi.', 'success')
            return redirect(url_for('hizmetler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    return render_template('hizmetler/form.html', hizmet=None, baslik='Hizmet Ekle')


@app.route('/hizmetler/<int:hizmet_id>/duzenle', methods=['GET', 'POST'])
def hizmet_duzenle(hizmet_id):
    if request.method == 'POST':
        try:
            hizmet_bl.hizmet_guncelle(
                hizmet_id,
                request.form.get('hizmet_adi', ''),
                request.form.get('kategori', ''),
                request.form.get('sure_dakika', '30'),
                request.form.get('fiyat', '0'),
                request.form.get('aciklama', '')
            )
            flash('Hizmet güncellendi.', 'success')
            return redirect(url_for('hizmetler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    hizmet = hizmet_bl.hizmet_getir(hizmet_id)
    if not hizmet:
        flash('Hizmet bulunamadı.', 'warning')
        return redirect(url_for('hizmetler'))
    return render_template('hizmetler/form.html', hizmet=hizmet, baslik='Hizmet Düzenle')


@app.route('/hizmetler/<int:hizmet_id>/sil', methods=['POST'])
def hizmet_sil(hizmet_id):
    try:
        hizmet_bl.hizmet_sil(hizmet_id)
        flash('Hizmet silindi.', 'success')
    except Exception as e:
        flash(hata_mesaji(e), 'danger')
    return redirect(url_for('hizmetler'))


# ── RANDEVULAR ────────────────────────────────────────────────────────────────
@app.route('/randevular')
def randevular():
    liste = randevu_bl.randevulari_getir()
    return render_template('randevular/liste.html', randevular=liste)


@app.route('/randevular/ekle', methods=['GET', 'POST'])
def randevu_ekle():
    if request.method == 'POST':
        try:
            randevu_bl.randevu_ekle(
                request.form.get('musteri_id'),
                request.form.get('calisan_id'),
                request.form.get('hizmet_id'),
                request.form.get('randevu_tarihi')
            )
            flash('Randevu başarıyla oluşturuldu.', 'success')
            return redirect(url_for('randevular'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    musteriler_liste = musteri_bl.musterileri_getir()
    calisanlar_liste = calisan_bl.calisanlari_getir()
    hizmetler_liste  = hizmet_bl.hizmetleri_getir()
    return render_template('randevular/form.html',
                           randevu=None, baslik='Randevu Oluştur',
                           musteriler=musteriler_liste,
                           calisanlar=calisanlar_liste,
                           hizmetler=hizmetler_liste)


@app.route('/randevular/<int:randevu_id>/duzenle', methods=['GET', 'POST'])
def randevu_duzenle(randevu_id):
    if request.method == 'POST':
        try:
            randevu_bl.randevu_guncelle(
                randevu_id,
                request.form.get('musteri_id'),
                request.form.get('calisan_id'),
                request.form.get('hizmet_id'),
                request.form.get('randevu_tarihi'),
                request.form.get('durum')
            )
            flash('Randevu güncellendi.', 'success')
            return redirect(url_for('randevular'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    randevu = randevu_bl.randevu_getir(randevu_id)
    if not randevu:
        flash('Randevu bulunamadı.', 'warning')
        return redirect(url_for('randevular'))
    musteriler_liste = musteri_bl.musterileri_getir()
    calisanlar_liste = calisan_bl.calisanlari_getir()
    hizmetler_liste  = hizmet_bl.hizmetleri_getir()
    return render_template('randevular/form.html',
                           randevu=randevu, baslik='Randevu Düzenle',
                           musteriler=musteriler_liste,
                           calisanlar=calisanlar_liste,
                           hizmetler=hizmetler_liste)


@app.route('/randevular/<int:randevu_id>/sil', methods=['POST'])
def randevu_sil(randevu_id):
    try:
        randevu_bl.randevu_sil(randevu_id)
        flash('Randevu silindi.', 'success')
    except Exception as e:
        flash(hata_mesaji(e), 'danger')
    return redirect(url_for('randevular'))


# ── ÖDEMELER ──────────────────────────────────────────────────────────────────
@app.route('/odemeler')
def odemeler():
    liste = odeme_bl.odemeleri_getir()
    return render_template('odemeler/liste.html', odemeler=liste)


@app.route('/odemeler/ekle', methods=['GET', 'POST'])
def odeme_ekle():
    if request.method == 'POST':
        try:
            odeme_bl.odeme_ekle(
                request.form.get('randevu_id'),
                request.form.get('tutar', '0'),
                request.form.get('odeme_turu', 'Nakit'),
                request.form.get('aciklama', '')
            )
            flash('Ödeme başarıyla kaydedildi. Randevu durumu otomatik "Tamamlandı" yapıldı.', 'success')
            return redirect(url_for('odemeler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    bekleyen_randevular = [r for r in randevu_bl.randevulari_getir() if r['durum'] == 'Bekliyor']
    return render_template('odemeler/form.html',
                           odeme=None, baslik='Ödeme Ekle',
                           randevular=bekleyen_randevular)


@app.route('/odemeler/<int:odeme_id>/duzenle', methods=['GET', 'POST'])
def odeme_duzenle(odeme_id):
    if request.method == 'POST':
        try:
            odeme_bl.odeme_guncelle(
                odeme_id,
                request.form.get('tutar', '0'),
                request.form.get('odeme_turu', 'Nakit'),
                request.form.get('aciklama', '')
            )
            flash('Ödeme güncellendi.', 'success')
            return redirect(url_for('odemeler'))
        except Exception as e:
            flash(hata_mesaji(e), 'danger')
    odeme = odeme_bl.odeme_getir(odeme_id)
    if not odeme:
        flash('Ödeme bulunamadı.', 'warning')
        return redirect(url_for('odemeler'))
    return render_template('odemeler/form.html',
                           odeme=odeme, baslik='Ödeme Düzenle',
                           randevular=[])


@app.route('/odemeler/<int:odeme_id>/sil', methods=['POST'])
def odeme_sil(odeme_id):
    try:
        odeme_bl.odeme_sil(odeme_id)
        flash('Ödeme silindi.', 'success')
    except Exception as e:
        flash(hata_mesaji(e), 'danger')
    return redirect(url_for('odemeler'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
