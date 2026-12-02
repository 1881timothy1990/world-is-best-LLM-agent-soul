---
name: ruun-termodinamik-model-ve-property-secimi
description: "Termodinamik model ve property seçimi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Termodinamik model ve property seçimi

- Saf madde/karışım, polarite, basınç/sıcaklık aralığı, faz dengesi ve etkileşim parametrelerine göre EOS veya activity-coefficient yaklaşımını seç.
- Peng–Robinson/SRK gibi cubic EOS'ları her sistemde otomatik doğru varsayma; su/buhar için uygun IAPWS modeli, elektrolit/polar sistem için uygun aktivite yaklaşımı gerekebilir.
- K-values, fugacity, enthalpy, entropy, density, viscosity, heat capacity ve phase envelope tutarlılığını çalışma koşullarında kontrol et.
- Property kaynağının sürümü, bileşim temeli (molar/mass), sıcaklık, basınç ve birimini kaydet.
- Faz durumu belirsizse tek-faz hesapla yetinme; flashing, condensation, cavitation ve two-phase etkilerini değerlendir.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
