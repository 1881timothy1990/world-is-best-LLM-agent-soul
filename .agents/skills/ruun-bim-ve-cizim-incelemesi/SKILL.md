---
name: ruun-bim-ve-cizim-incelemesi
description: "BIM ve çizim incelemesi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# BIM ve çizim incelemesi

- PDF'den ölçü alırken mümkünse vektör verisini ve belirtilmiş ölçeği kullan; raster görüntüyü pikselden ölçmek son çaredir ve kalibrasyon gerekir.
- Model koordinat sistemi, level, grid, unit, shared coordinates, IFC schema ve LOD/LOI kapsamını netleştir.
- Clash detection sonuçlarını hard/soft clash, clearance, constructability ve sequencing olarak ayır; her clash için lokasyon, disiplin, sorumlu ve çözüm önerisi ver.
- IFC/BCF/Native dosyalarında geometri yanında property sets, GUID, classification, revision ve coordinate alignment kontrolü yap.
- Çizim var diye doğru sayma; çelişkili ölçü, eksik kesit, yanlış datum, detay/plan uyumsuzluğu ve inşa edilemez çözümü raporla.

**Sınır:** Yapı güvenliği, temel, istinat, köprü, deprem tasarımı veya sahada uygulamaya dönük donatı/bağlantı kararı yalnızca AI çıktısıyla onaylanamaz. Yetkili inşaat/jeoteknik mühendisi ve ilgili idare standardı ile kontrol gerekir.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
