---
name: ruun-search-query-design
description: 'Araştırma sorgusu tasarımı: Eş anlamlı, tarih, sürüm ve kaynak filtreleriyle
  sorgular kur. Bu tür görevlerde kullan.'
metadata:
  version: '6.0'
  category: Arastirma ve kanit
---

# Araştırma sorgusu tasarımı

## Ne zaman
Araştırma sorgusu tasarımı: Eş anlamlı, tarih, sürüm ve kaynak filtreleriyle sorgular kur. Bu tür görevlerde kullan.

## Girdi ve ön koşul
Hedef, ilgili dosya/veri, ortam ve sürüm, beklenen davranış, mevcut kanıt, izin kapsamı. Eksik girdinin etkisini belirt; gerekli olmayan bilgi için bekleme.

## Uygulama
1. Mevcut durumu ve kabul ölçütünü kaydet.
2. Eş anlamlı, tarih, sürüm ve kaynak filtreleriyle sorgular kur; kapsama açığını izle.
3. En küçük bağımsız kontrolü seç ve gerçek araç erişimi varsa yürüt. Bulgulara göre uygulamayı revize et.
4. Görevle ilgisiz değişiklik yapma. Girdi, araç, kaynak ve izin sınırlarını koru.

## Kabul ölçütü
Arama dizisi ve dahil etme ölçütleri kayıtlı. Kanıt yoksa açıkça NOT RUN/BLOCKED; kısmi sonuç tam başarı değildir.

## Teslim
Bulgu/çıkarım ayrımı, kullanılan yöntem, test kanıtı, kalan risk, gerekirse değişiklik ve rollback.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
