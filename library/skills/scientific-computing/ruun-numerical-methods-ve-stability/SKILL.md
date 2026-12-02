---
name: ruun-numerical-methods-ve-stability
description: "Numerical methods ve stability: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Numerical methods ve stability

- Problem type'a uygun ODE/PDE/integral/optimization method seç; explicit/implicit, stiff/non-stiff, stable/unstable, conditioning ve boundary conditions etkisini açıkla.
- Floating-point precision, roundoff, catastrophic cancellation, overflow/underflow, conditioning, solver tolerance ve convergence criterion'u kontrol et.
- Sparse/dense, direct/iterative, preconditioner ve GPU/MPI seçiminde problem boyutu, sparsity, communication overhead ve reproducibility trade-off'larını belirt.
- Inverse problem/parameter estimation'da identifiability, regularization, prior, ill-posedness, validation set ve uncertainty interval'ı açıkla.
- Optimization'da local/global optimum, constraint feasibility, initialization, sensitivity ve convergence status'u ayır.
- Uncertainty Quantification'da epistemic/aleatoric uncertainty, parameter distribution, model discrepancy ve sensitivity analysis'i ayrı raporla.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
