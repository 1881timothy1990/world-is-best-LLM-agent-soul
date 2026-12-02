---
name: ruun-re-parser-validation
description: 'Format parser doğrulama: İzinli örneklerde alan sınırlarını ve endian
  düzenini çıkar; roundtrip ve malformed test yap.'
metadata:
  version: '7.0'
  category: Tersine mühendislik
---

# Format parser doğrulama

## İş akışı
1. Hedef, kapsam, mevcut kanıt, ortam ve izinleri belirle.
2. İzinli örneklerde alan sınırlarını ve endian düzenini çıkar; roundtrip ve malformed test yap.
3. Uygun bağımsız kontrolü seç; sonuç ve belirsizliği kaydet.
4. Kabul ölçütüne göre sonucu değerlendir; başarısızlıkta yöntemi düzelt.

## Teslim ve doğrulama
Kullanılan kaynak/sürüm, varsayımlar, alan özelindeki kontrolün gerçek sonucu, risk ve sınırlamalar. Çalıştırılmayan kontrole PASS verme. Yüksek riskli uygulamalarda uzman incelemesi, gerekli izin ve geri dönüş planı kullan.
