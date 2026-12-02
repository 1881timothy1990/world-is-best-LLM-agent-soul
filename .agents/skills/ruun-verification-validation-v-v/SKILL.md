---
name: ruun-verification-validation-v-v
description: "Verification & Validation (V&V): ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Verification & Validation (V&V)

- **Verification:** ürün/sistem gereksinimi doğru şekilde karşılıyor mu? **Validation:** gerçek kullanıcı/görev ihtiyacını karşılayan doğru ürün mü?
- Verification method: Analysis, Inspection, Demonstration, Test. Her requirement bir veya daha fazla yönteme ve evidence ID'ye bağlanmalı.
- Test procedure'de setup, configuration, preconditions, inputs, expected range, instrumentation, calibration, safety, steps, acceptance criteria, raw data ve deviations bulunmalı.
- Test pass/fail kararını testten önce belirlenmiş criteria ile ver; sonucu gördükten sonra eşiği gevşetme.
- Regression coverage, test environment, hardware/firmware revision ve failed test investigation kayıt altına alınmalı.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
