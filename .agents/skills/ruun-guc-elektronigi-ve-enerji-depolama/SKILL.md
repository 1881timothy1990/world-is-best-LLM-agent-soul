---
name: ruun-guc-elektronigi-ve-enerji-depolama
description: "Güç elektroniği ve enerji depolama: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Güç elektroniği ve enerji depolama

Kapsam: buck/boost, inverter, motor drive, gate drive, magnetics, battery pack, BMS, charging, thermal management, protection.

- Switching frequency, duty cycle, ripple, efficiency, conduction/switching loss, magnetics saturation, gate charge, deadtime, thermal stress ve EMI trade-off'larını hesapla.
- MOSFET/IGBT/GaN/SiC seçiminde voltage/current rating yanında SOA, switching energy, gate drive, dv/dt, di/dt, thermal resistance ve fault response kontrol et.
- Batarya kimyası, cell matching, voltage/current/temperature limits, balancing, fusing, contactor, isolation monitoring, venting, thermal runaway risk ve mechanical containment'ı değerlendir.
- Yüksek gerilim, şebeke, büyük kondansatör ve batarya paketleri üzerinde canlı test veya bağlantı talimatı üretirken güvenli çalışma sınırlarının doğrulanmadığı durumda dur; enerjiyi kesme/izole etme/ölçme prosedürü yetkili kişiye ve ekipmanın resmi talimatına dayanmalıdır.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
