# Kuaför Salon Yönetim Sistemi

BTS304 - Veritabanı Yönetim Sistemleri II | Final Ödevi  
Öğrenci: Muhammed Taha Şahin | 22010708045

## Kurulum

### 1. Gereksinimler
- Python 3.10+
- MySQL 8.0+

### 2. Veritabanını oluşturun
```
mysql -u root -p < database/kuafor_salon.sql
```

### 3. Bağlantıyı yapılandırın
`config.py` dosyasını açıp MySQL şifrenizi girin:
```python
'password': 'mysql_sifreniz'
```

### 4. Bağımlılıkları yükleyin
```
pip install -r requirements.txt
```

### 5. Uygulamayı başlatın
```
python app.py
```

Tarayıcıda açın: http://localhost:5000

## Mimari

```
Presentation Layer  →  app.py + templates/
Business Layer      →  business/
Data Access Layer   →  dal/
Veritabanı          →  MySQL (Stored Procedures)
```

Tüm veritabanı işlemleri yalnızca DAL katmanındaki Stored Procedure çağrıları üzerinden yapılmaktadır.

## Özellikler

- Müşteri, Çalışan, Hizmet, Randevu, Ödeme CRUD işlemleri
- Çalışan çakışma kontrolü (Trigger)
- Ödeme yapıldığında randevu otomatik tamamlanır (Trigger)
- Müşteri toplam harcama hesabı (Function)
- Çalışan aylık randevu sayısı (Function)
