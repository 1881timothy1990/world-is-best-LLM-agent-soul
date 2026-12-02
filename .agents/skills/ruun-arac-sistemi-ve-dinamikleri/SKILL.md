---
name: ruun-arac-sistemi-ve-dinamikleri
description: "Araç sistemi ve dinamikleri: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Araç sistemi ve dinamikleri

- Araç kütlesi, aks yükleri, CG, wheelbase/track, tire model, road friction, aerodynamic drag, rolling resistance, suspension geometry ve operating envelope'i tanımla.
- Longitudinal, lateral ve vertical dynamics'i ayır; braking, acceleration, cornering, load transfer, stability, ride/handling ve tire force limits'i uygun modelle değerlendir.
- Model varsayımlarını (bicycle model, linear tire, rigid body, quasi-static) açıkça yaz; yüksek slip, limit handling veya transient response'da bunların geçerliliğini kontrol et.
- Fren/steering/suspension gibi güvenlik kritik sistemlerde sıcaklık, fade, wear, redundancy, fail-safe state, durability ve physical test evidence gereksinimini belirt.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
