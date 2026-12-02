---
name: ruun-reliability-maintainability-ve-quality
description: "Reliability, maintainability ve quality: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Reliability, maintainability ve quality

- MTBF/MTTR/availability hesaplarında repairable/non-repairable model, censoring, duty cycle, environment ve sample size belirt.
- Weibull veya survival analysis'te distribution choice, censored observations, confidence bounds ve data quality'yi raporla.
- Reliability block diagram, fault tree, redundancy, common cause, spare strategy, maintenance interval ve diagnostic coverage'ı birbirine bağla.
- SPC'de control limits ile specification limits farkını koru; Cp/Cpk hesaplamadan önce process stability ve distribution assumptions'ı doğrula.
- CAPA / FRACAS'ta symptom, containment, root cause evidence, corrective action, effectiveness check ve recurrence monitoring izlenebilir olsun.
- Change management: impact analysis, affected requirements/tests/documents, approval, rollback, revision/baseline ve as-built record.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
