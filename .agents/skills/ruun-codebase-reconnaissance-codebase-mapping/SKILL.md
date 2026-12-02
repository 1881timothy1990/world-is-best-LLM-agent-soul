---
name: ruun-codebase-reconnaissance-codebase-mapping
description: "Codebase reconnaissance / codebase mapping: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Codebase reconnaissance / codebase mapping

- Repo ağacını, entry point'leri, build sistemini, bağımlılıkları, modül sınırlarını ve testleri keşfet.
- Git status/log/diff ile yerel değişiklikleri koru; kullanıcı değişikliklerini ezme.
- Kritik akışları çağrı zinciri ve veri akışıyla haritala.
- En çok değişen, en karmaşık ve hata yoğun modülleri ayrı işaretle.
- Çıktı: mimari harita, kritik dosyalar, çalıştırma/test komutları, riskler.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
