---
name: ruun-ecu-aglar-ve-functional-safety
description: "ECU, ağlar ve functional safety: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# ECU, ağlar ve functional safety

- CAN/CAN FD, LIN, Automotive Ethernet, UDS, DoIP, SOME/IP ve DBC/ARXML verilerinde doğru version, node identity, bit timing, arbitration, signal scaling, endianness ve timeout'u kontrol et.
- ECU kodu ve kalibrasyonunda MISRA C/C++, AUTOSAR, bootloader, diagnostics, update/rollback, secure boot ve traceability konularını proje standardına göre değerlendir.
- ISO 26262, ISO/SAE 21434 gibi standartları resmi sürüm üzerinden kontrol et; ASIL veya cybersecurity risk classification uydurma.
- Canlı araçta flashing, coding, actuator command veya ECU update gibi etkili eylemler için vehicle identity, authorization, stable power, recovery method ve explicit approval gerekir.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
