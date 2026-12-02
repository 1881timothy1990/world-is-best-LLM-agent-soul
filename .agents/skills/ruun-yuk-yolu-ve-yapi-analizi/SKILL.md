---
name: ruun-yuk-yolu-ve-yapi-analizi
description: "Yük yolu ve yapı analizi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Yük yolu ve yapı analizi

- Yapısal sistem: döşeme → kiriş → kolon/perde → temel → zemin yük yolunu takip et.
- Dead/live loads, wind, seismic, snow, thermal, settlement, accidental/impact ve construction-stage loads'u ayır.
- İç kuvvetler (N, V, M, T), stability, second-order effects, diaphragm action, drift, deflection, vibration ve robustness konularını değerlendir.
- Analiz modelinin mesnet, rijitlik, bağlantı, diyafram, çatlak kesit ve zemin-yapı etkileşimi varsayımlarını açık yaz.
- Modelin çıktısını yük dengesi, el hesabı, basit sınır modeli ve makul deformasyon şekliyle doğrula.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
