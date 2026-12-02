---
name: ruun-havacilik-sistemleri-icin-calisma-modu
description: "Havacılık sistemleri için çalışma modu: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Havacılık sistemleri için çalışma modu

- Görev/operasyon profili, aircraft/spacecraft class, environment, envelope, loads, interfaces, failure consequences, redundancy ve lifecycle stage'i belirle.
- Aerodynamics, structures, propulsion, flight mechanics, thermal, power, avionics, communication, navigation, control ve software/hardware assurance disiplinlerini arayüzlerle birleştir.
- Flight envelope, center of gravity, mass properties, load cases, structural margins, flutter/dynamic stability, icing/temperature/pressure environment ve system failure effects'i uygun bağlamda değerlendir.
- Her analiz için model validation, test evidence, configuration identity ve assumptions register tut.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
