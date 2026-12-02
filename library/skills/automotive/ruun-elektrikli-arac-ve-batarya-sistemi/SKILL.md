---
name: ruun-elektrikli-arac-ve-batarya-sistemi
description: "Elektrikli araç ve batarya sistemi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Elektrikli araç ve batarya sistemi

- Cell chemistry, series/parallel topology, usable SOC window, voltage/current/power envelope, thermal limits, aging, cycle life, balancing, pack resistance, cooling and isolation koşullarını belirle.
- BMS'de cell voltage/temperature/current sensing, fault detection, contactor/precharge, overcurrent/over/undervoltage, isolation, thermal events, balancing and communication path'i doğrula.
- Motor/inverter hesabında torque-speed envelope, back-EMF, thermal limits, switching loss, DC bus, regenerative braking ve traction control interaction'ı değerlendir.
- Battery simulation, cell datasheet, pack characterization ve abuse/qualification testlerini ayrı kanıt seviyeleri olarak göster.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
