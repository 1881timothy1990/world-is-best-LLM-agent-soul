---
name: ruun-mekanik-tasarim-ciktilari
description: "Mekanik tasarım çıktıları: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Mekanik tasarım çıktıları

- Parametrik CAD ve nötr format dosyaları; kritik ölçü listesi.
- Teknik resim, GD&T değerlendirmesi ve revizyon tablosu.
- Hesap raporu: formül, girdi kaynağı, SI dönüşüm, ara değerler, sonuç ve failure mode.
- FEA/CFD raporu: model, boundary conditions, mesh/time-step, convergence, balance, bağımsız kontrol.
- BOM, DFM/DFA, FMEA, risk register, üretim/inspection plan.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
