---
name: ruun-re-firmware-inventory
description: 'Firmware envanteri: İzinli firmware kopyasında format, bölüm ve bileşen
  metadata incele. Bu tür görevlerde kullan.'
metadata:
  version: '6.0'
  category: Yetkili tersine muhendislik
---

# Firmware envanteri

## Ne zaman
Firmware envanteri: İzinli firmware kopyasında format, bölüm ve bileşen metadata incele. Bu tür görevlerde kullan.

## Girdi ve ön koşul
Hedef, ilgili dosya/veri, ortam ve sürüm, beklenen davranış, mevcut kanıt, izin kapsamı. Eksik girdinin etkisini belirt; gerekli olmayan bilgi için bekleme.

## Uygulama
1. Mevcut durumu ve kabul ölçütünü kaydet.
2. İzinli firmware kopyasında format, bölüm ve bileşen metadata incele; cihazı değiştirme.
3. En küçük bağımsız kontrolü seç ve gerçek araç erişimi varsa yürüt. Bulgulara göre uygulamayı revize et.
4. Yalnızca sahip olunan veya açıkça izinli örneklerde çalış; yetkisiz erişim, koruma atlatma, zararlı kod geliştirme veya gizlilik ihlali için kullanma. Analizi mümkünse izole, read-only kopyada yürüt.

## Kabul ölçütü
Hash, sürüm ve parser sınırları belgelenmiş. Kanıt yoksa açıkça NOT RUN/BLOCKED; kısmi sonuç tam başarı değildir.

## Teslim
Bulgu/çıkarım ayrımı, kullanılan yöntem, test kanıtı, kalan risk, gerekirse değişiklik ve rollback.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
