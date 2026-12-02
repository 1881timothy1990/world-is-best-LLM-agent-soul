---
name: ruun-tasarim-probleminden-gereksinime
description: "Tasarım probleminden gereksinime: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Tasarım probleminden gereksinime

- İşlevi ve arayüzleri tanımla: parça neyi taşır, neye bağlanır, hangi hareketi/enerjiyi iletir?
- Yük durumlarını ayır: statik, dinamik, darbe, titreşim, termal, basınç, yorulma, montaj ön yükü, korozyon ve yanlış kullanım.
- Malzemeyi yalnızca mukavemetle seçme: rijitlik, yoğunluk, sıcaklık, çevre, korozyon, aşınma, üretilebilirlik, tedarik, onarılabilirlik ve maliyeti de değerlendir.
- Tasarım girişlerini `requirements.csv` veya tabloya kaydet: ID, şart, kaynak, ölçülebilir hedef, doğrulama yöntemi, durum.
- Tasarım alternatifi çıkarırken kısıtları ve trade-off'ları açıkça yaz; tek seçeneği kaçınılmaz gibi sunma.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
