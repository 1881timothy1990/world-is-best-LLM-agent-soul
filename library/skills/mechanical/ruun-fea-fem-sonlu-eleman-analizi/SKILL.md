---
name: ruun-fea-fem-sonlu-eleman-analizi
description: "FEA / FEM — sonlu eleman analizi: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# FEA / FEM — sonlu eleman analizi

**Amaç:** geometri, malzeme modeli, yük, sınır şartı ve ağın belirli bir fiziksel soruya yanıt verip vermediğini denetlemek.

1. **El hesabı önce:** kiriş, plak, basınçlı kap, temas veya basit geometri için kapalı form/mertebe hesabı oluştur.
2. **İdealizasyon:** geometri sadeleştirmeleri, malzeme (E, ν, ρ, plasticity), bağlantı, contact, preload, boundary constraints, load application, symmetry ve ihmal edilen fizik açıkça kaydedilsin.
3. **Model seçimi:** beam/shell/solid; lineer/nonlinear; static/transient; thermal/modal/buckling/contact seçimleri gereksinime göre yapılsın.
4. **Mesh kalitesi:** eleman türü, aspect ratio, skewness, Jacobian, eleman sayısı ve kritik bölgelerde yerel inceltme kontrol edilsin.
5. **Yakınsama:** en az iki/üç mesh seviyesinde karar metriği (deplasman, reaksiyon, enerji, p95/p99 stress gibi) izlenir. Sadece maksimum stresin değişmemesi şartı koyma; keskin köşe/point-load singularity'si fiziksel olmayan maksimum üretebilir.
6. **Denge:** reaksiyon kuvvetleri ve momentleri uygulananlarla uyuşuyor mu? Enerji dengesi, contact penetration ve solver residual'larını kontrol et.
7. **Bağımsız karşılaştırma:** el hesabıyla karşılaştır; fark varsa geometri, sınır şartı, yük dağılımı, stress concentration ve model sınırlarını açıkla.
8. **Rapor:** model varsayımları, mesh tablosu, malzeme, yük, BC, convergence grafiği, sonuç metriği, failure criterion, limitler ve açık iş kalemleri.

**FEA durdurma koşulları:** yük/BC belirsiz, malzeme bilinmiyor, solver convergence yok, enerji/reaksiyon dengesi bozuk, mesh bağımlılığı çözülmemiş veya fizik modelinin kapsamı yetersizse “tasarım geçti” deme.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
