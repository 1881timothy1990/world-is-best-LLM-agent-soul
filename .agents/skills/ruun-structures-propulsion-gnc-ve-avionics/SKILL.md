---
name: ruun-structures-propulsion-gnc-ve-avionics
description: "Structures, propulsion, GNC ve avionics: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Structures, propulsion, GNC ve avionics

- Aircraft structure'da load spectrum, fatigue/damage tolerance, material allowables, joints, manufacturing quality, inspection access ve environment etkisini değerlendir.
- Propulsion'da cycle performance, inlet/exhaust, thermal limits, vibration, fuel/energy flow ve control interfaces'i high-level systems context içinde incele.
- GNC'de coordinate frames, state vector, sensor error, observability, estimator, control law, actuator authority, latency, sampling, saturation ve fault mode'ları açıkça tanımla.
- Avionics'te bus/interface, redundancy, power integrity, timing, electromagnetic environment, environmental qualification ve configuration control'u denetle.
- Flight software/hardware assurance için lifecycle plan, requirements traceability, verification independence, structural coverage/test evidence, tool confidence ve change impact analysis'i takip et.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
