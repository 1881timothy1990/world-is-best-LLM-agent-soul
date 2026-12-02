---
name: ruun-proses-sistemini-anlama
description: "Proses sistemini anlama: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Proses sistemini anlama

- PFD/P&ID, equipment list, stream table, design basis, operating envelope ve control philosophy'yi ayır.
- Akım kimliği, bileşim, faz, debi, basınç, sıcaklık, yoğunluk, viskozite, entalpi, korozif/toksik/yanıcı özellikler ve ölçüm belirsizliğini topla.
- Normal, startup, shutdown, turndown, blocked-in, utility failure, loss-of-flow ve emergency senaryolarını ayrı düşün.
- Isı ve madde bilançosunda sistem sınırını ve sign convention'ı açıkça yaz; reaksiyon varsa stoichiometry, conversion, selectivity ve yield'i ayır.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
