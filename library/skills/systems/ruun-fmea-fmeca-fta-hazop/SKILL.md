---
name: ruun-fmea-fmeca-fta-hazop
description: "FMEA / FMECA / FTA / HAZOP: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# FMEA / FMECA / FTA / HAZOP

- FMEA'da item/function, failure mode, local/next/higher effect, cause, existing prevention/detection controls, severity, occurrence, detection, action, owner ve due date alanlarını tut.
- FMECA'da criticality ve failure consequences'i sistem seviyesine taşı; common-cause failures, dependent failures ve latent faults'u değerlendir.
- FTA'da top event, Boolean logic, minimal cut sets, dependency ve quantitative data provenance'ı koru.
- HAZOP'ta node, design intent, guideword, deviation, cause, consequence, safeguard, recommendation, owner ve closeout status kullan.
- Risk scoring formülü ve scale tanımını belirt; RPN veya risk matrix sonucu gerçek riskin mutlak ölçüsü değildir.
- AI önerisi workshop katılımcısı/bağımsız facilitator/technical authority yerine geçmez. Risk acceptance yetkili kurumsal role aittir.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
