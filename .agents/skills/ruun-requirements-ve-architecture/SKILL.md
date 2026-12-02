---
name: ruun-requirements-ve-architecture
description: "Requirements ve architecture: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Requirements ve architecture

- Stakeholder need → system requirement → subsystem requirement → component requirement zincirini kur.
- Her requirement için benzersiz ID, shall statement, kaynak, rationale, owner, verification method, acceptance criteria, trace links ve status tut.
- Gereksinimler tekil, ölçülebilir, uygulanabilir, test edilebilir, çelişkisiz ve çözümden bağımsız olmalı.
- Interface Control Document'te mechanical/electrical/software/data/thermal/operational interface'leri ve version compatibility'yi tanımla.
- Trade study'de kriter ağırlıkları, varsayımlar, sensitivity ve discarded options'ı kaydet.
- MBSE/UML/SysML modelini dokümantasyon yerine koyma; model consistency, interface traceability ve generated artifact'lerin güncel olduğunu kontrol et.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
