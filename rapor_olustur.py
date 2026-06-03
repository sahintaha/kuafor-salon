"""
Word raporu otomatik oluşturur.
Çalıştır: python3 rapor_olustur.py
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# SQL dosyasını oku
SQL_FILE = os.path.join(os.path.dirname(__file__), 'database', 'kuafor_salon.sql')
with open(SQL_FILE, encoding='utf-8') as f:
    sql_icerik = f.read()

doc = Document()

# ── Sayfa kenar boşlukları ────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Yardımcılar ───────────────────────────────────────────────────────────────
def baslik1(doc, metin):
    p = doc.add_heading(metin, level=1)
    run = p.runs[0] if p.runs else p.add_run(metin)
    run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after  = Pt(6)
    return p

def baslik2(doc, metin):
    p = doc.add_heading(metin, level=2)
    run = p.runs[0] if p.runs else p.add_run(metin)
    run.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(4)
    return p

def paragraf(doc, metin, bold=False, italic=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(metin)
    run.bold   = bold
    run.italic = italic
    run.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(4)
    return p

def kod_blogu(doc, kod):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Cm(0.5)
    run = p.add_run(kod)
    run.font.name = 'Courier New'
    run.font.size = Pt(8.5)
    # Arka plan rengi (açık gri)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'F2F2F2')
    p._p.get_or_add_pPr().append(shd)
    return p

def madde(doc, metin, level=0):
    p = doc.add_paragraph(style='List Bullet')
    if level > 0:
        p.paragraph_format.left_indent = Cm(level * 0.5)
    run = p.add_run(metin)
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(2)
    return p

def sayfa_sonu(doc):
    doc.add_page_break()

# ═══════════════════════════════════════════════════════════════════════════════
# KAPAK SAYFASI
# ═══════════════════════════════════════════════════════════════════════════════
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(80)
run = p.add_run('Kuaför Salon Yönetim Sistemi')
run.bold = True
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Muhammed Taha Şahin')
run.bold = True
run.font.size = Pt(13)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('22010708045')
run.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('BİLGİSAYAR TEKNOLOJİSİ VE BİLİŞİM SİSTEMLERİ BÖLÜMÜ')
run.bold = True
run.font.size = Pt(12)

doc.add_paragraph()

for satir in ['BTS304', 'Veritabanı Yönetim Sistemleri II', 'Final Ödevi']:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(satir)
    run.bold = True
    run.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()

for satir in ['2026', 'Bartın']:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(satir)
    run.font.size = Pt(12)

sayfa_sonu(doc)

# ═══════════════════════════════════════════════════════════════════════════════
# ADIM-1: SENARYO
# ═══════════════════════════════════════════════════════════════════════════════
baslik1(doc, 'ADIM-1: Senaryo')

paragraf(doc, 'Bu uygulama; Bartın şehir merkezinde faaliyet gösteren GlamourCut Kuaför Salonu için '
              'hazırlanmıştır. Salon, müşterilerine saç kesimi, boyama, röfle, manikür, pedikür ve '
              'keratin bakımı gibi çeşitli hizmetler sunmaktadır.')
doc.add_paragraph()
paragraf(doc, 'Bu uygulama salona ait aşağıdaki kayıtları düzenli tutmak amacıyla hazırlanmıştır:')
for m in ['Müşterileri', 'Çalışanları', 'Sunulan hizmetleri', 'Müşteri randevularını', 'Ödeme kayıtlarını']:
    madde(doc, m)

doc.add_paragraph()
paragraf(doc,
    'Uygulama Python programlama dili ve Flask web çatısı kullanılarak geliştirilmiş olup, '
    'veri tabanı sunucusu olarak MySQL kullanılmıştır. Uygulama N-Katmanlı mimariye (Sunum – '
    'İş Mantığı – Veri Erişim) uygun biçimde tasarlanmıştır.')

doc.add_paragraph()
paragraf(doc, 'Tasarlanan veri tabanı için belirlenen iş kuralları aşağıda listelenmiştir:', bold=True)
kurallar = [
    'Sisteme kayıtlı olmayan müşterilere randevu oluşturulamaz.',
    'Sistemde tanımlı olmayan bir hizmet seçilemez.',
    'Aynı çalışana aynı saat aralığında birden fazla randevu girilemez; çakışma durumunda sistem hata verir.',
    'Her randevu için yalnızca bir ödeme kaydı tutulur.',
    'Ödeme yapıldığında ilgili randevunun durumu otomatik olarak "Tamamlandı" olarak güncellenir.',
    'Ödeme türü; Nakit, Kredi Kartı veya Banka Transferi olabilir.',
    'Maaş değeri negatif olamaz; hizmet süresi 0\'dan büyük olmalıdır.',
]
for k in kurallar:
    madde(doc, k)

sayfa_sonu(doc)

# ═══════════════════════════════════════════════════════════════════════════════
# ADIM-2: VARLIKLAR, NİTELİKLER, İLİŞKİLER
# ═══════════════════════════════════════════════════════════════════════════════
baslik1(doc, 'ADIM-2: Varlıklar, Nitelikler, İlişkiler ve ER Diyagramı')

baslik2(doc, 'Varlıklar ve Nitelikler')

varliklar = [
    ('Musteriler',  'musteri_id [PK, AI], ad, soyad, telefon [UNIQUE], mail, adres, kayit_tarihi'),
    ('Calisanlar',  'calisan_id [PK, AI], ad, soyad, telefon [UNIQUE], uzmanlik, maas, ise_baslama'),
    ('Hizmetler',   'hizmet_id [PK, AI], hizmet_adi, kategori, sure_dakika, fiyat, aciklama'),
    ('Randevular',  'randevu_id [PK, AI], musteri_id [FK], calisan_id [FK], hizmet_id [FK], randevu_tarihi, durum'),
    ('Odemeler',    'odeme_id [PK, AI], randevu_id [FK, UNIQUE], odeme_tarihi, tutar, odeme_turu, aciklama'),
]
for v, n in varliklar:
    p = doc.add_paragraph()
    run = p.add_run(f'{v} ')
    run.bold = True
    run.font.size = Pt(11)
    run2 = p.add_run(f'({n})')
    run2.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(3)

doc.add_paragraph()
baslik2(doc, 'Varlıklar Arası İlişkiler')

iliskiler = [
    ('Musteriler – Randevular', 'Bir müşteri birden fazla randevu alabilir', '1:N'),
    ('Calisanlar – Randevular', 'Bir çalışan birden fazla randevuya hizmet verebilir', '1:N'),
    ('Hizmetler – Randevular', 'Bir hizmet birden fazla randevuda kullanılabilir', '1:N'),
    ('Randevular – Odemeler', 'Her randevu için yalnızca bir ödeme kaydı tutulur', '1:1'),
]
for var1, aciklama, kard in iliskiler:
    p = doc.add_paragraph()
    run = p.add_run(f'{var1}  ')
    run.bold = True
    run.font.size = Pt(11)
    run2 = p.add_run(f'{aciklama}  →  ')
    run2.font.size = Pt(11)
    run3 = p.add_run(kard)
    run3.bold = True
    run3.font.size = Pt(11)
    run3.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
    p.paragraph_format.space_after = Pt(3)

doc.add_paragraph()
baslik2(doc, 'ER Diyagramı')
paragraf(doc, '[ER diyagramı görselini buraya yapıştırın — er_diagram.xml dosyasını app.diagrams.net '
              'sitesinde açıp PNG olarak dışa aktarın, ardından bu alana ekleyin]',
         italic=True)

doc.add_paragraph()
baslik2(doc, 'İlişkisel (Mantıksal) Şema')
sema = [
    'Musteriler = {musteri_id, ad, soyad, telefon, mail, adres, kayit_tarihi}',
    'Calisanlar = {calisan_id, ad, soyad, telefon, uzmanlik, maas, ise_baslama}',
    'Hizmetler  = {hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama}',
    'Randevular = {randevu_id, +musteri_id, +calisan_id, +hizmet_id, randevu_tarihi, durum}',
    'Odemeler   = {odeme_id, +randevu_id, odeme_tarihi, tutar, odeme_turu, aciklama}',
]
for s in sema:
    p = doc.add_paragraph()
    run = p.add_run(s)
    run.font.name = 'Courier New'
    run.font.size = Pt(9.5)
    p.paragraph_format.space_after = Pt(2)

paragraf(doc, '(+ işareti Foreign Key\'i, altı çizili alan Primary Key\'i temsil eder)',
         italic=True, size=9)

sayfa_sonu(doc)

# ═══════════════════════════════════════════════════════════════════════════════
# ADIM-3: FİZİKSEL TASARIM
# ═══════════════════════════════════════════════════════════════════════════════
baslik1(doc, 'ADIM-3: Fiziksel Tasarım (MySQL)')

# SQL'i bölümlere ayır
def sql_bolum_al(icerik, baslangic_yorum, bitis_yorum=None):
    satirlar = icerik.split('\n')
    kayit = False
    bolum = []
    for satir in satirlar:
        if baslangic_yorum in satir:
            kayit = True
        if kayit:
            if bitis_yorum and bitis_yorum in satir and bolum:
                break
            bolum.append(satir)
    return '\n'.join(bolum).strip()

baslik2(doc, 'SQL Kodları – Veritabanı Oluşturma')
kod_blogu(doc, 'CREATE DATABASE IF NOT EXISTS kuafor_salon CHARACTER SET utf8mb4 COLLATE utf8mb4_turkish_ci;\nUSE kuafor_salon;')

baslik2(doc, 'SQL Kodları – Tabloları Oluşturma')
tablo_sql = sql_bolum_al(sql_icerik, '-- TABLOLAR', '-- STORED PROCEDURES')
kod_blogu(doc, tablo_sql)

baslik2(doc, 'İlişki Şeması')
paragraf(doc, '[MySQL Workbench veya benzeri bir araçtan ilişki şeması görselini buraya yapıştırın]',
         italic=True)

sayfa_sonu(doc)

baslik2(doc, 'Stored Procedures')
sp_sql = sql_bolum_al(sql_icerik, '-- STORED PROCEDURES - MUSTERİLER', '-- KULLANICI TANIMLI')
kod_blogu(doc, sp_sql)

sayfa_sonu(doc)
baslik2(doc, 'Kullanıcı Tanımlı Fonksiyonlar (FUNCTION)')
fn_sql = sql_bolum_al(sql_icerik, '-- KULLANICI TANIMLI FONKSİYONLAR', "-- TRİGGER'LAR")
kod_blogu(doc, fn_sql)

paragraf(doc,
    'fn_MusteriToplamHarcama(musteri_id): Verilen müşterinin gerçekleştirdiği tüm ödemelerin '
    'toplam tutarını döndürür. Salondaki müşteri değerini ölçmek amacıyla kullanılır.',
    size=10)
doc.add_paragraph()
paragraf(doc,
    'fn_CalisanAylikRandevuSayisi(calisan_id, ay, yil): Belirtilen çalışanın belirli bir ay ve '
    'yıl içinde tamamladığı randevu sayısını döndürür. Performans takibi için kullanılır.',
    size=10)

doc.add_paragraph()
baslik2(doc, "Trigger'lar (Tetikleyici)")
tr_sql = sql_bolum_al(sql_icerik, "-- TRİGGER'LAR", '-- ÖRNEK VERİLER')
kod_blogu(doc, tr_sql)

paragraf(doc,
    'tg_randevu_cakisma_kontrol (BEFORE INSERT): Randevu eklemeden önce çalışır. Aynı çalışana '
    'seçilen tarih ve saat aralığında mevcut bir randevu varsa, yeni randevunun eklenmesini '
    'engelleyerek anlamlı bir hata mesajı üretir. Bir çalışanın aynı anda iki müşteriye '
    'hizmet verememesi iş kuralını temsil eder.',
    size=10)
doc.add_paragraph()
paragraf(doc,
    'tg_odeme_sonrasi_randevu_tamamla (AFTER INSERT): Ödeme tablosuna yeni kayıt eklendikten '
    'sonra çalışır. İlgili randevunun durumunu otomatik olarak "Tamamlandi" yapar. Bu sayede '
    'ödeme yapıldığında randevunun manuel güncellenmesine gerek kalmaz.',
    size=10)

sayfa_sonu(doc)

# ═══════════════════════════════════════════════════════════════════════════════
# ADIM-4: UYGULAMA GELİŞTİRME
# ═══════════════════════════════════════════════════════════════════════════════
baslik1(doc, 'ADIM-4: Uygulama Geliştirme')

baslik2(doc, 'Mimari')
paragraf(doc,
    'Uygulama 3 katmanlı (N-Tier) mimariye uygun olarak geliştirilmiştir. '
    'Tüm veritabanı işlemleri yalnızca Data Access Layer (DAL) katmanında, '
    'Stored Procedure çağrıları (cursor.callproc) aracılığıyla gerçekleştirilmektedir. '
    'Uygulamanın hiçbir katmanında doğrudan SELECT / INSERT / UPDATE / DELETE komutu kullanılmamaktadır.')

doc.add_paragraph()
tablo = doc.add_table(rows=5, cols=3)
tablo.style = 'Table Grid'
tablo.alignment = WD_TABLE_ALIGNMENT.CENTER
basliklar = ['Katman', 'Klasör / Dosya', 'Görev']
for i, b in enumerate(basliklar):
    cell = tablo.rows[0].cells[i]
    cell.text = b
    cell.paragraphs[0].runs[0].bold = True
    cell.paragraphs[0].runs[0].font.size = Pt(10)
satirlar = [
    ('Presentation Layer (Sunum)', 'app.py, templates/', 'Flask route\'ları ve HTML şablonları'),
    ('Business Layer (İş Mantığı)', 'business/', 'Veri doğrulama ve iş kuralları'),
    ('Data Access Layer (Veri Erişim)', 'dal/', 'Yalnızca Stored Procedure çağrıları'),
    ('Veritabanı', 'MySQL', 'Tablolar, SP, Function, Trigger'),
]
for i, (k, d, g) in enumerate(satirlar, start=1):
    row = tablo.rows[i]
    for j, v in enumerate([k, d, g]):
        row.cells[j].text = v
        row.cells[j].paragraphs[0].runs[0].font.size = Pt(10)

doc.add_paragraph()
baslik2(doc, 'GitHub Linki')
paragraf(doc, 'https://github.com/[kullanici_adiniz]/kuafor-salon', bold=True)

doc.add_paragraph()
baslik2(doc, 'Ekranlar')
ekranlar = [
    'Anasayfa – Genel Bakış (istatistik kartları ve son randevular)',
    'Müşteriler listesi',
    'Müşteri Ekle formu',
    'Müşteri Düzenle formu',
    'Çalışanlar listesi',
    'Hizmetler listesi',
    'Randevular listesi',
    'Randevu Oluştur formu (müşteri, çalışan, hizmet seçimi)',
    'Çakışan randevu denemesinde trigger hata mesajı',
    'Ödemeler listesi',
    'Ödeme Ekle formu',
    'Ödeme eklendikten sonra randevunun "Tamamlandı" durumuna geçmesi',
]
for e in ekranlar:
    p = doc.add_paragraph()
    run = p.add_run(f'[Ekran görüntüsü: {e}]')
    run.italic = True
    run.font.color.rgb = RGBColor(0xBF, 0x00, 0x00)
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(8)

sayfa_sonu(doc)

# ═══════════════════════════════════════════════════════════════════════════════
# ADIM-5: VİDEO
# ═══════════════════════════════════════════════════════════════════════════════
baslik1(doc, 'ADIM-5: Video Anlatım')
paragraf(doc, 'Video Linki: ', bold=True)
paragraf(doc, '[YouTube veya Google Drive video linkini buraya yapıştırın]', italic=True)

# ─── Kaydet ───────────────────────────────────────────────────────────────────
cikti = os.path.join(os.path.dirname(__file__), 'taha_sahin.docx')
doc.save(cikti)
print(f'Word dosyası oluşturuldu: {cikti}')
