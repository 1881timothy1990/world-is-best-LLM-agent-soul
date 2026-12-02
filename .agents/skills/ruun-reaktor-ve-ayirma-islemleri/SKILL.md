---
name: ruun-reaktor-ve-ayirma-islemleri
description: "Reaktör ve ayırma işlemleri: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Reaktör ve ayırma işlemleri

- Reaksiyon stoichiometry, rate law, temperature dependence (ör. Arrhenius), equilibrium, heat generation/removal, mixing ve residence-time distribution'ı ayır.
- Batch/CSTR/PFR modellerinde ideal karışım/plug-flow varsayımını gerçek ekipmana otomatik taşıma.
- Distilasyonda feed condition, reflux, stage assumptions, relative volatility, pressure, azeotrope ve energy duty; absorpsiyonda equilibrium curve, solvent capacity, flooding ve mass-transfer limits'i kontrol et.
- Hesap değerleri yalnızca ön boyutlandırma ise bunu açıkça yaz; vendor datası veya rigorous simulator doğrulaması gereken yerde dur.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
