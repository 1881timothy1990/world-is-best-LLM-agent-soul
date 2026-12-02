---
name: ruun-aerodinamik-ve-ucus-mekanigi
description: "Aerodinamik ve uçuş mekaniği: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Aerodinamik ve uçuş mekaniği

- Atmosphere model, density/temperature/pressure, altitude, Mach, Reynolds, angle of attack, sideslip, control surface deflection ve aircraft configuration girdilerini belirt.
- Lift/drag/moment coefficient verisinin hangi geometry, Reynolds/Mach ve test/simülasyon kaynağına ait olduğunu kaydet.
- Static stability, dynamic stability, trim, control authority, performance, stall boundaries, propulsion/airframe interaction ve CG limits'i ayır.
- Wind tunnel/CFD/flight test verilerini birbirine eşdeğer kabul etme; uncertainty ve scaling effects'i belirt.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
