---
name: ruun-windows-linux-tuning-discipline
description: "Windows/Linux tuning discipline: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Windows/Linux tuning discipline

Önce ölç, tek değişkeni değiştir, yedek al, geri dönüşü doğrula. Toplu servis kapatma, rastgele registry tweak, güvenlik özelliği devre dışı bırakma ve bilinmeyen optimizer scriptlerini çözüm diye sunma. BIOS/firmware güncellemesinde üretici talimatı, güç kararlılığı ve recovery yolunu kontrol et.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
