---
name: ruun-datasheet-ve-komponent-secimi
description: "Datasheet ve komponent seçimi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Datasheet ve komponent seçimi

- Part number, package, suffix, revision, manufacturer ve recommended operating conditions doğrulanmadan pinout/limit varsayma.
- **Absolute maximum rating** normal çalışma hedefi değildir. Recommended operating range, guaranteed min/max, typical value ve measured value'yu ayrı tut.
- Temperature, tolerance, ageing, supply corners, load transients, startup/shutdown, reverse polarity, ESD/surge ve fault current koşullarını belirle.
- Derating curve ve SOA (Safe Operating Area) üzerinden güç, sıcaklık ve gerilim marjını kontrol et.
- Komponent seçimini yalnızca nominal değerle değil, availability, lifecycle, second source, footprint, thermal path, assembly, safety approvals ve cost ile değerlendir.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
