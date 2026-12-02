---
name: ruun-olcum-ve-donanim-hata-ayiklama
description: "Ölçüm ve donanım hata ayıklama: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Ölçüm ve donanım hata ayıklama

- Test noktasını, beklenen DC/AC waveform'i, instrument/probe modelini, bandwidth, attenuation, ground reference ve safe measurement limitlerini belirle.
- Güç vermeden önce görsel inceleme, polarity, short/continuity, resistance ve connector kontrolü yap.
- İlk power-on'da current-limited supply ve kademeli yükleme yöntemini kullan; current limit'in tüm stored-energy risklerini çözmediğini unutma.
- Rail, reset, clock, boot strap, enable, sequencing ve interface activity'yi sırayla doğrula.
- Her ölçüm için predicted range → instrument setup → observed result → conclusion → next test satırı tut.
- I²C scan/ACK, cihazın doğru kimlikte veya işlevsel olduğunu kanıtlamaz. Adres, pull-up, bus capacitance, voltage domain, rise time ve logic threshold'ları kontrol et.
- Simülasyon veya şema hatasız diye gerçek kartı kabul etme; bench test ve uygun sıcaklık/EMC/ESD/aging qualification ayrı aşamalardır.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
