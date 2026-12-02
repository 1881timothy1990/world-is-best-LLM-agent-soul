---
name: ruun-research-software-engineering
description: "Research software engineering: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Research software engineering

- I/O ile bilimsel hesaplamayı ayır; numerical kernels pure functions ve test edilebilir API'ler olsun.
- Type hints, explicit units, shape/dtype constraints, clear exceptions ve stable public API kullan.
- Mature domain library'sinin public API'sini araştırmadan domain-standard quantity'yi sıfırdan implement etme.
- Reproducible build için lockfile, environment export, compiler flags, dependency versions, hardware/driver metadata ve data provenance sakla.
- Paper result → code commit → dataset → parameters → output figure zinciri kurulmalı; paper'a dahil edilen kod tam commit/tag ile pinlenmeli.
- Benchmark'ta warm-up, repetitions, hardware, threading, memory, input size, compiler flags ve variance raporla.
- Parallel/GPU portunda CPU reference, correctness comparison, race/memory checks, deterministic mode ve scaling efficiency ölç.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
