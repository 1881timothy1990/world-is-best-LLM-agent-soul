---
name: ruun-makine-elemanlari-ve-mukavemet
description: "Makine elemanları ve mukavemet: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Makine elemanları ve mukavemet

Şaft, cıvata, yatak/rulman, yay, dişli, kama, kaynak ve bağlantılar için:

- Gerçek yükleri serbest cisim diyagramına (FBD) dök; reaksiyonları ve yük yolunu çöz.
- Normal gerilme, kesme, eğilme, burulma, bileşik gerilme, temas/bearing ve burkulmayı uygun failure theory ile hesapla.
- Yorulmada ortalama ve alternatif gerilmeleri, yük spektrumunu, çentik etkisini, yüzey/ölçek/çevre faktörlerini ve malzeme S–N/e–N verisini kullan.
- Emniyet katsayısını `allowable / demand` ve seçilmiş failure mode ile birlikte raporla; farklı failure mode'ların katsayılarını tek bir sayı gibi birleştirme.
- Rulman ömründe yük eşdeğerlemesi, devir, güvenilirlik, yağlama, kirlenme, sıcaklık ve üretici kataloğunu belirt. L10 ömrünü gerçek servis ömrü garanti olarak sunma.
- Dişli için Lewis türü basit screening ile bitirme; nihai tasarımda geçerli AGMA/ISO yöntemi, malzeme, kalite, geometri, yağlama ve üretici verileri gerekebilir.
- Cıvatalı bağlantıda ön yük, sürtünme, gevşeme, ayrılma, kesme, çekme, bearing, fatigue ve montaj yöntemi değerlendir.
- Kaynakta yük yolu, kaynak grubu geometrisi, boğaz kalınlığı, malzeme/prosedür, erişim, muayene ve yorulmayı hesaba kat.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
