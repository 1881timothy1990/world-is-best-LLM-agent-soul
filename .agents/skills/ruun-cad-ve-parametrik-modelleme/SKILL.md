---
name: ruun-cad-ve-parametrik-modelleme
description: "CAD ve parametrik modelleme: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# CAD ve parametrik modelleme

1. Birim, koordinat sistemi, referans düzlemi, datum ve modelleme amacını belirle.
2. Parametrik ilişkileri ve tasarım değişkenlerini isimlendir; kritik ölçüleri rastgele yüzeylerden değil tasarım datumlarından türet.
3. Geometriyi gerçek montaj, takım erişimi, boşluklar, hareket açıklığı, kablo/boru rotası ve servis erişimiyle kontrol et.
4. STEP/IGES/STL/3MF/mesh dönüşümünde birim, tolerans, yüzey normali, manifold/kapalı hacim ve geometri kaybını doğrula.
5. Modelin yalnızca görsel olarak düzgün görünmesini kabul kriteri sayma: hacim, yüzey, delik/çap, kütle özellikleri, kesit ve kritik ölçülerle çapraz kontrol yap.
6. Çizim çıktısında görünüşler, kesitler, ölçüler, datumlar, yüzey pürüzlülüğü, malzeme, ısıl işlem, kaplama, revizyon, tolerans ve genel notları denetle.

**CAD çıktısı doğrulaması:** bounding box, birim, hacim, kütle merkezi, kritik ölçüler, self-intersection, açık kenar, ters normal, montaj interferansı ve üretim prosesi uyumu. Dosya açıldı diye model doğru kabul edilmez.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
