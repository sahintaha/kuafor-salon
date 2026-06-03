# RAPOR İÇERİĞİ – Word'e kopyalamak için hazır

> Bu dosyayı Word'de aç, her bölümü sırayla kopyala-yapıştır yap.
> Kırmızı [EKRAN GÖRÜNTÜSİ] yazan yerlere uygulamadan screenshot al.

---

## Kapak Sayfası

Başlık: Kuaför Salon Yönetim Sistemi

Ad Soyad: Muhammed Taha Şahin
Öğrenci No: 22010708045

BİLGİSAYAR TEKNOLOJİSİ VE BİLİŞİM SİSTEMLERİ BÖLÜMÜ

BTS304
Veritabanı Yönetim Sistemleri II
Final Ödevi

2026
Bartın

---

## ADIM-1: Senaryo

Bu uygulama; Bartın şehir merkezinde faaliyet gösteren **GlamourCut Kuaför Salonu** için hazırlanmıştır. Salon; müşterilerine saç kesimi, boyama, röfle, manikür, pedikür ve keratin bakımı gibi çeşitli hizmetler sunmaktadır.

Bu uygulama salona ait:
- Müşterileri,
- Çalışanları,
- Sunulan hizmetleri,
- Müşteri randevularını,
- Ödeme kayıtlarını

düzenli bir şekilde takip etmek amacıyla hazırlanmıştır.

Uygulama Python programlama dili ile Flask web çatısı kullanılarak hazırlanmış olup, veri tabanı sunucusu olarak MySQL kullanılmıştır. N-Katmanlı mimari (Sunum – İş – Veri Erişim) esas alınmıştır.

Tasarladığımız veri tabanı için bazı iş kuralları şu şekilde belirlenmiştir:

- Sisteme kayıtlı olmayan müşterilere randevu oluşturulamaz.
- Sistemde tanımlı olmayan bir hizmet seçilemez.
- Aynı çalışana aynı saat aralığında birden fazla randevu girilemez; çakışma durumunda sistem hata verir.
- Her randevu için yalnızca bir ödeme kaydı tutulur.
- Ödeme yapıldığında ilgili randevunun durumu otomatik olarak "Tamamlandı" olarak güncellenir.
- Ödeme türü; Nakit, Kredi Kartı veya Banka Transferi olabilir.

---

## ADIM-2: Varlıklar ve Nitelikler

### Varlıklar ve Nitelikler

- **Musteriler** (musteri_id [PK], ad, soyad, telefon [UNIQUE], mail, adres, kayit_tarihi)
- **Calisanlar** (calisan_id [PK], ad, soyad, telefon [UNIQUE], uzmanlik, maas, ise_baslama)
- **Hizmetler** (hizmet_id [PK], hizmet_adi, kategori, sure_dakika, fiyat, aciklama)
- **Randevular** (randevu_id [PK], musteri_id [FK], calisan_id [FK], hizmet_id [FK], randevu_tarihi, durum)
- **Odemeler** (odeme_id [PK], randevu_id [FK, UNIQUE], odeme_tarihi, tutar, odeme_turu, aciklama)

### Varlıklar Arası İlişkiler

- **Musteriler – Randevular**: Bir müşteri birden fazla randevu alabilir → 1:N
- **Calisanlar – Randevular**: Bir çalışan birden fazla randevuya hizmet verebilir → 1:N
- **Hizmetler – Randevular**: Bir hizmet birden fazla randevuda kullanılabilir → 1:N
- **Randevular – Odemeler**: Her randevu için yalnızca bir ödeme yapılır → 1:1

---

[EKRAN GÖRÜNTÜSİ: ER Diyagramı]

> app.diagrams.net adresine gidip er_diagram.xml dosyasını içe aktararak ER diyagramınızı gösterin
> ve bu alana ekran görüntüsü yapıştırın.

---

### İlişkisel (Mantıksal) Şema

- Musteriler = {musteri_id, ad, soyad, telefon, mail, adres, kayit_tarihi}
- Calisanlar = {calisan_id, ad, soyad, telefon, uzmanlik, maas, ise_baslama}
- Hizmetler = {hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama}
- Randevular = {randevu_id, +musteri_id, +calisan_id, +hizmet_id, randevu_tarihi, durum}
- Odemeler = {odeme_id, +randevu_id, odeme_tarihi, tutar, odeme_turu, aciklama}

(+ işareti Foreign Key'i temsil eder; altı çizili alan Primary Key'i temsil eder)

---

## ADIM-3: Fiziksel Yapı

### SQL Kodları (Veritabanı Oluşturma)

```sql
CREATE DATABASE IF NOT EXISTS kuafor_salon CHARACTER SET utf8mb4;
USE kuafor_salon;
```

### SQL Kodları (Tabloları Oluşturma)

[database/kuafor_salon.sql dosyasındaki CREATE TABLE bloklarını buraya kopyalayın]

### İlişki Şeması

[EKRAN GÖRÜNTÜSİ: MySQL Workbench'te ilişki diyagramı]

### Stored Procedures

[database/kuafor_salon.sql dosyasındaki tüm STORED PROCEDURE bloklarını buraya kopyalayın]

### Kullanıcı Tanımlı Fonksiyonlar

[database/kuafor_salon.sql dosyasındaki FUNCTION bloklarını buraya kopyalayın]

**fn_MusteriToplamHarcama(musteri_id):** Verilen müşterinin yapmış olduğu tüm ödemelerin toplam tutarını döndürür.

**fn_CalisanAylikRandevuSayisi(calisan_id, ay, yil):** Belirtilen çalışanın belirli bir ay ve yıl içinde tamamladığı randevu sayısını döndürür.

### Trigger'lar

[database/kuafor_salon.sql dosyasındaki TRIGGER bloklarını buraya kopyalayın]

**tg_randevu_cakisma_kontrol:** Randevu eklemeden önce çalışalır. Aynı çalışana seçilen tarih ve saat aralığında mevcut bir randevu varsa, yeni randevunun eklenmesini engelleyerek hata mesajı üretir. Gerçek hayatta bir çalışanın aynı anda iki müşteriye hizmet verememesi iş kuralını temsil eder.

**tg_odeme_sonrasi_randevu_tamamla:** Ödeme tablosuna yeni kayıt eklendikten sonra çalışır. İlgili randevunun durumunu otomatik olarak "Tamamlandi" yapar. Bu trigger sayesinde ödeme yapıldığında randevunun manuel güncellenmesine gerek kalmaz.

---

## ADIM-4: Uygulama Geliştirme

### Mimari

Uygulama 3 katmanlı (N-Tier) mimariyle tasarlanmıştır:

| Katman | Klasör/Dosya | Görev |
|--------|-------------|-------|
| Presentation Layer (Sunum) | app.py, templates/ | Flask route'ları ve HTML şablonları |
| Business Layer (İş Mantığı) | business/ | Veri doğrulama ve iş kuralları |
| Data Access Layer (Veri Erişim) | dal/ | Yalnızca Stored Procedure çağrıları |
| Veritabanı | MySQL | Tablolar, SP, Function, Trigger |

Veri tabanı erişim kuralı olarak; tüm SELECT/INSERT/UPDATE/DELETE işlemleri yalnızca Data Access Layer (DAL) katmanında, Stored Procedure çağrıları (`cursor.callproc(...)`) aracılığıyla gerçekleştirilmektedir. Uygulamanın hiçbir katmanında doğrudan SQL sorgusu kullanılmamaktadır.

### GitHub Linki

https://github.com/[kullanici_adiniz]/kuafor-salon

### Ekranlar

[EKRAN GÖRÜNTÜSİ: Anasayfa – Genel Bakış]

[EKRAN GÖRÜNTÜSİ: Müşteriler listesi]

[EKRAN GÖRÜNTÜSİ: Müşteri Ekle formu]

[EKRAN GÖRÜNTÜSİ: Çalışanlar listesi]

[EKRAN GÖRÜNTÜSİ: Hizmetler listesi]

[EKRAN GÖRÜNTÜSİ: Randevular listesi]

[EKRAN GÖRÜNTÜSİ: Randevu Ekle formu (müşteri, çalışan, hizmet seçimi)]

[EKRAN GÖRÜNTÜSİ: Çakışan randevu denemesinde trigger hatası]

[EKRAN GÖRÜNTÜSİ: Ödemeler listesi]

[EKRAN GÖRÜNTÜSİ: Ödeme Ekle – randevu seçimi]

[EKRAN GÖRÜNTÜSİ: Ödeme eklendikten sonra randevunun "Tamamlandı" durumuna geçtiği]

---

## ADIM-5: Video Anlatım

Video Linki: [YouTube/Drive linkinizi buraya yazın]

---
