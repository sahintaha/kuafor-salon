-- ============================================================
-- Kuaför Salon Yönetim Sistemi - Veritabanı
-- BTS304 Veritabanı Yönetim Sistemleri II - Final Ödevi
-- Öğrenci: Muhammed Taha Şahin - 22010708045
-- ============================================================

CREATE DATABASE IF NOT EXISTS kuafor_salon CHARACTER SET utf8mb4 COLLATE utf8mb4_turkish_ci;
USE kuafor_salon;

-- ============================================================
-- TABLOLAR
-- ============================================================

CREATE TABLE musteriler (
    musteri_id   INT           NOT NULL AUTO_INCREMENT,
    ad           VARCHAR(50)   NOT NULL,
    soyad        VARCHAR(50)   NOT NULL,
    telefon      VARCHAR(15)   NOT NULL,
    mail         VARCHAR(100)  DEFAULT NULL,
    adres        VARCHAR(250)  DEFAULT NULL,
    kayit_tarihi DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_musteriler   PRIMARY KEY (musteri_id),
    CONSTRAINT uq_musteri_tel  UNIQUE (telefon),
    CONSTRAINT ck_musteri_tel  CHECK (LENGTH(telefon) >= 10)
);

CREATE TABLE calisanlar (
    calisan_id   INT           NOT NULL AUTO_INCREMENT,
    ad           VARCHAR(50)   NOT NULL,
    soyad        VARCHAR(50)   NOT NULL,
    telefon      VARCHAR(15)   NOT NULL,
    uzmanlik     VARCHAR(100)  NOT NULL,
    maas         DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    ise_baslama  DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_calisanlar   PRIMARY KEY (calisan_id),
    CONSTRAINT uq_calisan_tel  UNIQUE (telefon),
    CONSTRAINT ck_calisan_maas CHECK (maas >= 0)
);

CREATE TABLE hizmetler (
    hizmet_id    INT           NOT NULL AUTO_INCREMENT,
    hizmet_adi   VARCHAR(100)  NOT NULL,
    kategori     VARCHAR(50)   NOT NULL,
    sure_dakika  INT           NOT NULL DEFAULT 30,
    fiyat        DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    aciklama     VARCHAR(250)  DEFAULT NULL,
    CONSTRAINT pk_hizmetler      PRIMARY KEY (hizmet_id),
    CONSTRAINT ck_hizmet_sure    CHECK (sure_dakika > 0),
    CONSTRAINT ck_hizmet_fiyat   CHECK (fiyat >= 0)
);

CREATE TABLE randevular (
    randevu_id      INT         NOT NULL AUTO_INCREMENT,
    musteri_id      INT         NOT NULL,
    calisan_id      INT         NOT NULL,
    hizmet_id       INT         NOT NULL,
    randevu_tarihi  DATETIME    NOT NULL,
    durum           VARCHAR(20) NOT NULL DEFAULT 'Bekliyor',
    CONSTRAINT pk_randevular      PRIMARY KEY (randevu_id),
    CONSTRAINT ck_randevu_durum   CHECK (durum IN ('Bekliyor', 'Tamamlandi', 'Iptal')),
    CONSTRAINT fk_randevu_musteri FOREIGN KEY (musteri_id) REFERENCES musteriler(musteri_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_randevu_calisan FOREIGN KEY (calisan_id) REFERENCES calisanlar(calisan_id) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_randevu_hizmet  FOREIGN KEY (hizmet_id)  REFERENCES hizmetler(hizmet_id)  ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE odemeler (
    odeme_id     INT           NOT NULL AUTO_INCREMENT,
    randevu_id   INT           NOT NULL,
    odeme_tarihi DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tutar        DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    odeme_turu   VARCHAR(20)   NOT NULL DEFAULT 'Nakit',
    aciklama     VARCHAR(250)  DEFAULT NULL,
    CONSTRAINT pk_odemeler         PRIMARY KEY (odeme_id),
    CONSTRAINT uq_odeme_randevu    UNIQUE (randevu_id),
    CONSTRAINT ck_odeme_tutar      CHECK (tutar >= 0),
    CONSTRAINT ck_odeme_turu       CHECK (odeme_turu IN ('Nakit', 'Kredi Karti', 'Banka Transferi')),
    CONSTRAINT fk_odeme_randevu    FOREIGN KEY (randevu_id) REFERENCES randevular(randevu_id) ON DELETE CASCADE ON UPDATE CASCADE
);

-- ============================================================
-- STORED PROCEDURES - MUSTERİLER
-- ============================================================

DELIMITER $$

CREATE PROCEDURE sp_MusteriListele()
BEGIN
    SELECT musteri_id, ad, soyad, telefon, mail, adres, kayit_tarihi
    FROM musteriler
    ORDER BY soyad, ad;
END $$

CREATE PROCEDURE sp_MusteriGetir(IN p_musteri_id INT)
BEGIN
    SELECT musteri_id, ad, soyad, telefon, mail, adres, kayit_tarihi
    FROM musteriler
    WHERE musteri_id = p_musteri_id;
END $$

CREATE PROCEDURE sp_MusteriBul(IN p_filtre VARCHAR(100))
BEGIN
    SELECT musteri_id, ad, soyad, telefon, mail, adres, kayit_tarihi
    FROM musteriler
    WHERE ad      LIKE CONCAT('%', p_filtre, '%')
       OR soyad   LIKE CONCAT('%', p_filtre, '%')
       OR telefon LIKE CONCAT('%', p_filtre, '%')
       OR mail    LIKE CONCAT('%', p_filtre, '%')
    ORDER BY soyad, ad;
END $$

CREATE PROCEDURE sp_MusteriEkle(
    IN p_ad      VARCHAR(50),
    IN p_soyad   VARCHAR(50),
    IN p_telefon VARCHAR(15),
    IN p_mail    VARCHAR(100),
    IN p_adres   VARCHAR(250)
)
BEGIN
    INSERT INTO musteriler (ad, soyad, telefon, mail, adres)
    VALUES (p_ad, p_soyad, p_telefon, p_mail, p_adres);
    SELECT LAST_INSERT_ID() AS musteri_id;
END $$

CREATE PROCEDURE sp_MusteriGuncelle(
    IN p_musteri_id INT,
    IN p_ad         VARCHAR(50),
    IN p_soyad      VARCHAR(50),
    IN p_telefon    VARCHAR(15),
    IN p_mail       VARCHAR(100),
    IN p_adres      VARCHAR(250)
)
BEGIN
    UPDATE musteriler
    SET ad = p_ad, soyad = p_soyad, telefon = p_telefon,
        mail = p_mail, adres = p_adres
    WHERE musteri_id = p_musteri_id;
END $$

CREATE PROCEDURE sp_MusteriSil(IN p_musteri_id INT)
BEGIN
    DELETE FROM musteriler WHERE musteri_id = p_musteri_id;
END $$

-- ============================================================
-- STORED PROCEDURES - ÇALIŞANLAR
-- ============================================================

CREATE PROCEDURE sp_CalisanListele()
BEGIN
    SELECT calisan_id, ad, soyad, telefon, uzmanlik, maas, ise_baslama
    FROM calisanlar
    ORDER BY soyad, ad;
END $$

CREATE PROCEDURE sp_CalisanGetir(IN p_calisan_id INT)
BEGIN
    SELECT calisan_id, ad, soyad, telefon, uzmanlik, maas, ise_baslama
    FROM calisanlar
    WHERE calisan_id = p_calisan_id;
END $$

CREATE PROCEDURE sp_CalisanEkle(
    IN p_ad       VARCHAR(50),
    IN p_soyad    VARCHAR(50),
    IN p_telefon  VARCHAR(15),
    IN p_uzmanlik VARCHAR(100),
    IN p_maas     DECIMAL(10,2)
)
BEGIN
    INSERT INTO calisanlar (ad, soyad, telefon, uzmanlik, maas)
    VALUES (p_ad, p_soyad, p_telefon, p_uzmanlik, p_maas);
    SELECT LAST_INSERT_ID() AS calisan_id;
END $$

CREATE PROCEDURE sp_CalisanGuncelle(
    IN p_calisan_id INT,
    IN p_ad         VARCHAR(50),
    IN p_soyad      VARCHAR(50),
    IN p_telefon    VARCHAR(15),
    IN p_uzmanlik   VARCHAR(100),
    IN p_maas       DECIMAL(10,2)
)
BEGIN
    UPDATE calisanlar
    SET ad = p_ad, soyad = p_soyad, telefon = p_telefon,
        uzmanlik = p_uzmanlik, maas = p_maas
    WHERE calisan_id = p_calisan_id;
END $$

CREATE PROCEDURE sp_CalisanSil(IN p_calisan_id INT)
BEGIN
    DELETE FROM calisanlar WHERE calisan_id = p_calisan_id;
END $$

-- ============================================================
-- STORED PROCEDURES - HİZMETLER
-- ============================================================

CREATE PROCEDURE sp_HizmetListele()
BEGIN
    SELECT hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama
    FROM hizmetler
    ORDER BY kategori, hizmet_adi;
END $$

CREATE PROCEDURE sp_HizmetGetir(IN p_hizmet_id INT)
BEGIN
    SELECT hizmet_id, hizmet_adi, kategori, sure_dakika, fiyat, aciklama
    FROM hizmetler
    WHERE hizmet_id = p_hizmet_id;
END $$

CREATE PROCEDURE sp_HizmetEkle(
    IN p_hizmet_adi VARCHAR(100),
    IN p_kategori   VARCHAR(50),
    IN p_sure       INT,
    IN p_fiyat      DECIMAL(10,2),
    IN p_aciklama   VARCHAR(250)
)
BEGIN
    INSERT INTO hizmetler (hizmet_adi, kategori, sure_dakika, fiyat, aciklama)
    VALUES (p_hizmet_adi, p_kategori, p_sure, p_fiyat, p_aciklama);
    SELECT LAST_INSERT_ID() AS hizmet_id;
END $$

CREATE PROCEDURE sp_HizmetGuncelle(
    IN p_hizmet_id  INT,
    IN p_hizmet_adi VARCHAR(100),
    IN p_kategori   VARCHAR(50),
    IN p_sure       INT,
    IN p_fiyat      DECIMAL(10,2),
    IN p_aciklama   VARCHAR(250)
)
BEGIN
    UPDATE hizmetler
    SET hizmet_adi = p_hizmet_adi, kategori = p_kategori,
        sure_dakika = p_sure, fiyat = p_fiyat, aciklama = p_aciklama
    WHERE hizmet_id = p_hizmet_id;
END $$

CREATE PROCEDURE sp_HizmetSil(IN p_hizmet_id INT)
BEGIN
    DELETE FROM hizmetler WHERE hizmet_id = p_hizmet_id;
END $$

-- ============================================================
-- STORED PROCEDURES - RANDEVULAR
-- ============================================================

CREATE PROCEDURE sp_RandevuListele()
BEGIN
    SELECT r.randevu_id,
           r.musteri_id,
           CONCAT(m.ad, ' ', m.soyad)  AS musteri_adi,
           r.calisan_id,
           CONCAT(c.ad, ' ', c.soyad)  AS calisan_adi,
           r.hizmet_id,
           h.hizmet_adi,
           h.sure_dakika,
           h.fiyat,
           r.randevu_tarihi,
           r.durum
    FROM randevular r
    JOIN musteriler m ON r.musteri_id = m.musteri_id
    JOIN calisanlar c ON r.calisan_id = c.calisan_id
    JOIN hizmetler  h ON r.hizmet_id  = h.hizmet_id
    ORDER BY r.randevu_tarihi DESC;
END $$

CREATE PROCEDURE sp_RandevuGetir(IN p_randevu_id INT)
BEGIN
    SELECT r.randevu_id,
           r.musteri_id,
           CONCAT(m.ad, ' ', m.soyad) AS musteri_adi,
           r.calisan_id,
           CONCAT(c.ad, ' ', c.soyad) AS calisan_adi,
           r.hizmet_id,
           h.hizmet_adi,
           h.sure_dakika,
           h.fiyat,
           r.randevu_tarihi,
           r.durum
    FROM randevular r
    JOIN musteriler m ON r.musteri_id = m.musteri_id
    JOIN calisanlar c ON r.calisan_id = c.calisan_id
    JOIN hizmetler  h ON r.hizmet_id  = h.hizmet_id
    WHERE r.randevu_id = p_randevu_id;
END $$

CREATE PROCEDURE sp_RandevuEkle(
    IN p_musteri_id     INT,
    IN p_calisan_id     INT,
    IN p_hizmet_id      INT,
    IN p_randevu_tarihi DATETIME
)
BEGIN
    INSERT INTO randevular (musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum)
    VALUES (p_musteri_id, p_calisan_id, p_hizmet_id, p_randevu_tarihi, 'Bekliyor');
    SELECT LAST_INSERT_ID() AS randevu_id;
END $$

CREATE PROCEDURE sp_RandevuGuncelle(
    IN p_randevu_id     INT,
    IN p_musteri_id     INT,
    IN p_calisan_id     INT,
    IN p_hizmet_id      INT,
    IN p_randevu_tarihi DATETIME,
    IN p_durum          VARCHAR(20)
)
BEGIN
    UPDATE randevular
    SET musteri_id = p_musteri_id,
        calisan_id = p_calisan_id,
        hizmet_id  = p_hizmet_id,
        randevu_tarihi = p_randevu_tarihi,
        durum = p_durum
    WHERE randevu_id = p_randevu_id;
END $$

CREATE PROCEDURE sp_RandevuSil(IN p_randevu_id INT)
BEGIN
    DELETE FROM randevular WHERE randevu_id = p_randevu_id;
END $$

-- ============================================================
-- STORED PROCEDURES - ÖDEMELER
-- ============================================================

CREATE PROCEDURE sp_OdemeListele()
BEGIN
    SELECT o.odeme_id,
           o.randevu_id,
           CONCAT(m.ad, ' ', m.soyad) AS musteri_adi,
           CONCAT(c.ad, ' ', c.soyad) AS calisan_adi,
           h.hizmet_adi,
           r.randevu_tarihi,
           o.odeme_tarihi,
           o.tutar,
           o.odeme_turu,
           o.aciklama
    FROM odemeler o
    JOIN randevular r ON o.randevu_id = r.randevu_id
    JOIN musteriler m ON r.musteri_id = m.musteri_id
    JOIN calisanlar c ON r.calisan_id = c.calisan_id
    JOIN hizmetler  h ON r.hizmet_id  = h.hizmet_id
    ORDER BY o.odeme_tarihi DESC;
END $$

CREATE PROCEDURE sp_OdemeGetir(IN p_odeme_id INT)
BEGIN
    SELECT o.odeme_id,
           o.randevu_id,
           CONCAT(m.ad, ' ', m.soyad) AS musteri_adi,
           h.hizmet_adi,
           o.odeme_tarihi,
           o.tutar,
           o.odeme_turu,
           o.aciklama
    FROM odemeler o
    JOIN randevular r ON o.randevu_id = r.randevu_id
    JOIN musteriler m ON r.musteri_id = m.musteri_id
    JOIN hizmetler  h ON r.hizmet_id  = h.hizmet_id
    WHERE o.odeme_id = p_odeme_id;
END $$

CREATE PROCEDURE sp_OdemeEkle(
    IN p_randevu_id INT,
    IN p_tutar      DECIMAL(10,2),
    IN p_odeme_turu VARCHAR(20),
    IN p_aciklama   VARCHAR(250)
)
BEGIN
    INSERT INTO odemeler (randevu_id, tutar, odeme_turu, aciklama)
    VALUES (p_randevu_id, p_tutar, p_odeme_turu, p_aciklama);
    SELECT LAST_INSERT_ID() AS odeme_id;
END $$

CREATE PROCEDURE sp_OdemeGuncelle(
    IN p_odeme_id   INT,
    IN p_tutar      DECIMAL(10,2),
    IN p_odeme_turu VARCHAR(20),
    IN p_aciklama   VARCHAR(250)
)
BEGIN
    UPDATE odemeler
    SET tutar = p_tutar, odeme_turu = p_odeme_turu, aciklama = p_aciklama
    WHERE odeme_id = p_odeme_id;
END $$

CREATE PROCEDURE sp_OdemeSil(IN p_odeme_id INT)
BEGIN
    DELETE FROM odemeler WHERE odeme_id = p_odeme_id;
END $$

DELIMITER ;

-- ============================================================
-- KULLANICI TANIMLI FONKSİYONLAR (FUNCTION)
-- ============================================================

DELIMITER $$

-- Fonksiyon 1: Bir müşterinin toplam harcama tutarını hesaplar
CREATE FUNCTION fn_MusteriToplamHarcama(p_musteri_id INT)
RETURNS DECIMAL(10,2)
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE toplam DECIMAL(10,2) DEFAULT 0.00;
    SELECT IFNULL(SUM(o.tutar), 0.00) INTO toplam
    FROM odemeler o
    JOIN randevular r ON o.randevu_id = r.randevu_id
    WHERE r.musteri_id = p_musteri_id;
    RETURN toplam;
END $$

-- Fonksiyon 2: Bir çalışanın belirli ay-yılda tamamladığı randevu sayısını döndürür
CREATE FUNCTION fn_CalisanAylikRandevuSayisi(p_calisan_id INT, p_ay INT, p_yil INT)
RETURNS INT
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE sayi INT DEFAULT 0;
    SELECT COUNT(*) INTO sayi
    FROM randevular
    WHERE calisan_id = p_calisan_id
      AND MONTH(randevu_tarihi) = p_ay
      AND YEAR(randevu_tarihi)  = p_yil
      AND durum = 'Tamamlandi';
    RETURN sayi;
END $$

DELIMITER ;

-- ============================================================
-- TRİGGER'LAR (TETIKLEYICI)
-- ============================================================

DELIMITER //

-- Trigger 1: Aynı çalışana aynı saat aralığında çakışan randevu eklenmesini engeller
CREATE TRIGGER tg_randevu_cakisma_kontrol
BEFORE INSERT ON randevular
FOR EACH ROW
BEGIN
    DECLARE cakisan_sayisi INT DEFAULT 0;
    DECLARE yeni_hizmet_suresi INT DEFAULT 0;
    DECLARE yeni_bitis DATETIME;

    SELECT sure_dakika INTO yeni_hizmet_suresi
    FROM hizmetler
    WHERE hizmet_id = NEW.hizmet_id;

    SET yeni_bitis = DATE_ADD(NEW.randevu_tarihi, INTERVAL yeni_hizmet_suresi MINUTE);

    SELECT COUNT(*) INTO cakisan_sayisi
    FROM randevular r
    JOIN hizmetler h ON r.hizmet_id = h.hizmet_id
    WHERE r.calisan_id = NEW.calisan_id
      AND r.durum != 'Iptal'
      AND r.randevu_tarihi < yeni_bitis
      AND DATE_ADD(r.randevu_tarihi, INTERVAL h.sure_dakika MINUTE) > NEW.randevu_tarihi;

    IF cakisan_sayisi > 0 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Bu calisan secilen tarih ve saatte baska bir randevuya sahip. Farkli saat secin.';
    END IF;
END //

-- Trigger 2: Ödeme yapıldığında randevunun durumunu otomatik olarak "Tamamlandi" yapar
CREATE TRIGGER tg_odeme_sonrasi_randevu_tamamla
AFTER INSERT ON odemeler
FOR EACH ROW
BEGIN
    UPDATE randevular
    SET durum = 'Tamamlandi'
    WHERE randevu_id = NEW.randevu_id;
END //

DELIMITER ;

-- ============================================================
-- ÖRNEK VERİLER (TEST AMAÇLI)
-- ============================================================

INSERT INTO musteriler (ad, soyad, telefon, mail, adres) VALUES
('Ahmet',   'Yılmaz',   '05321234567', 'ahmet@mail.com',   'Atatürk Mah. No:5 Bartın'),
('Fatma',   'Kaya',     '05337654321', 'fatma@mail.com',   'Cumhuriyet Cad. No:12 Bartın'),
('Mehmet',  'Demir',    '05441112233', 'mehmet@mail.com',  'Çarşı Mah. No:3 Bartın'),
('Ayşe',    'Çelik',    '05069998877', 'ayse@mail.com',    'Yeni Mah. No:7 Bartın'),
('Ali',     'Şahin',    '05354445566', NULL,               'Bahçelievler Mah. Bartın');

INSERT INTO calisanlar (ad, soyad, telefon, uzmanlik, maas) VALUES
('Zeynep',  'Arslan',   '05321110011', 'Saç Kesim ve Renklendirme',  18000.00),
('Burak',   'Koç',      '05337772233', 'Saç Kesim Erkek',            15000.00),
('Selin',   'Öztürk',   '05441234500', 'Manikür ve Pedikür',         14000.00);

INSERT INTO hizmetler (hizmet_adi, kategori, sure_dakika, fiyat, aciklama) VALUES
('Saç Kesimi (Bayan)',   'Saç',      60,  250.00, 'Yıkama ve şekillendirme dahil'),
('Saç Kesimi (Erkek)',   'Saç',      30,  120.00, 'Tıraş dahil'),
('Saç Boyama',           'Saç',      120, 500.00, 'Tek renk uygulaması'),
('Röfle / Balayage',     'Saç',      180, 800.00, 'Kısmi ya da tam röfle'),
('Manikür',              'El-Tırnak',45,  200.00, 'Oje dahil'),
('Pedikür',              'Ayak',     60,  250.00, 'Oje dahil'),
('Kalıcı Oje',           'El-Tırnak',30,  150.00, 'Gel oje uygulaması'),
('Keratin Bakım',        'Saç',      90,  600.00, 'Düzleştirici protein bakımı');

INSERT INTO randevular (musteri_id, calisan_id, hizmet_id, randevu_tarihi, durum) VALUES
(1, 1, 1, '2026-05-20 10:00:00', 'Tamamlandi'),
(2, 3, 5, '2026-05-21 14:00:00', 'Tamamlandi'),
(3, 2, 2, '2026-05-22 11:00:00', 'Tamamlandi'),
(4, 1, 3, '2026-05-25 09:00:00', 'Tamamlandi'),
(5, 2, 2, '2026-06-05 15:30:00', 'Bekliyor'),
(1, 3, 6, '2026-06-06 13:00:00', 'Bekliyor');

INSERT INTO odemeler (randevu_id, tutar, odeme_turu, aciklama) VALUES
(1, 250.00, 'Nakit',          'Tam ödeme'),
(2, 200.00, 'Kredi Karti',    'Tam ödeme'),
(3, 120.00, 'Nakit',          'Tam ödeme'),
(4, 500.00, 'Banka Transferi','Tam ödeme');
