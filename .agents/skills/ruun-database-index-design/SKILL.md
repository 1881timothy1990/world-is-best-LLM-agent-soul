---
name: ruun-database-index-design
description: 'Veritabanı indeks tasarımı: Gerçek sorgu planı ve cardinality incele;
  yazma maliyetiyle önce-sonra karşılaştır.'
metadata:
  version: '7.0'
  category: Yazılım
---

# Veritabanı indeks tasarımı

## İş akışı
1. Hedef, kapsam, mevcut kanıt, ortam ve izinleri belirle.
2. Gerçek sorgu planı ve cardinality incele; yazma maliyetiyle önce-sonra karşılaştır.
3. Uygun bağımsız kontrolü seç; sonuç ve belirsizliği kaydet.
4. Kabul ölçütüne göre sonucu değerlendir; başarısızlıkta yöntemi düzelt.

## Teslim ve doğrulama
Kullanılan kaynak/sürüm, varsayımlar, alan özelindeki kontrolün gerçek sonucu, risk ve sınırlamalar. Çalıştırılmayan kontrole PASS verme. Yüksek riskli uygulamalarda uzman incelemesi, gerekli izin ve geri dönüş planı kullan.
