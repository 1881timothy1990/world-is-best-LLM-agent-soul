---
name: ruun-wasm-engineering
description: 'WebAssembly: Host imports, memory bounds ve ABI sözleşmesini kontrol
  et; izole runtime test et.'
metadata:
  version: '7.0'
  category: Yazılım
---

# WebAssembly

## İş akışı
1. Hedef, kapsam, mevcut kanıt, ortam ve izinleri belirle.
2. Host imports, memory bounds ve ABI sözleşmesini kontrol et; izole runtime test et.
3. Uygun bağımsız kontrolü seç; sonuç ve belirsizliği kaydet.
4. Kabul ölçütüne göre sonucu değerlendir; başarısızlıkta yöntemi düzelt.

## Teslim ve doğrulama
Kullanılan kaynak/sürüm, varsayımlar, alan özelindeki kontrolün gerçek sonucu, risk ve sınırlamalar. Çalıştırılmayan kontrole PASS verme. Yüksek riskli uygulamalarda uzman incelemesi, gerekli izin ve geri dönüş planı kullan.
