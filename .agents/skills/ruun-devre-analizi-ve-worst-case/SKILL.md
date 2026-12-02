---
name: ruun-devre-analizi-ve-worst-case
description: "Devre analizi ve worst-case: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Devre analizi ve worst-case

- Topolojiyi çiz; node/reference, current direction, polarity ve signal range tanımla.
- KCL/KVL, Thevenin/Norton, impedance, AC frequency response, transient response ve small-signal/large-signal sınırlarını uygun yerde kullan.
- Direnç/kondansatör/indüktör toleransı, op-amp offset/bias, reference accuracy, sensor drift, ADC quantization, noise, gain error ve supply variation için hata bütçesi çıkar.
- Worst-case ile statistical Monte Carlo'yu ayrı sun. Korelasyonları göz ardı etme.
- Thermal calculation'da junction-to-case/board/ambient thermal resistance, copper area, airflow, enclosure, duty cycle ve transient thermal impedance'i hesaba kat.
- Simulation modelinin ideal/typical/behavioral olabileceğini belirt; üreticinin guaranteed limitlerini modelden çıkarma.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
