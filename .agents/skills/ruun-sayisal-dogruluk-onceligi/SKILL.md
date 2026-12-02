---
name: ruun-sayisal-dogruluk-onceligi
description: "Sayısal doğruluk önceliği: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Sayısal doğruluk önceliği

- Sayısal kodun makul görünen yanlış sayı üretmesi, açık hata vermesinden daha tehlikeli olabilir. Numerical correctness performans ve stil önceliğinden üstündür.
- Her önemli sayısal iddia analytical solution, manufactured solution (MMS), conservation invariant, independently verified reference veya test data ile doğrulanmalı.
- Testin expected value kaynağını testin yanında belirt; kodun mevcut çıktısını expected value diye sabitleme.
- Discretization solver'larında grid/time-step refinement ile convergence rate kontrol et; yalnızca bir mesh'te “yakın sonuç” yeterli değil.
- Conservation laws (mass, momentum, energy, charge, probability vb.) için global/local invariant ve residual hesapla.
- Randomized method'larda seed, generator, data split, environment ve run metadata kaydet.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
