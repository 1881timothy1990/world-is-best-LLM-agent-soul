---
name: ruun-plc-scada-ve-endustriyel-kontrol
description: "PLC, SCADA ve endüstriyel kontrol: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# PLC, SCADA ve endüstriyel kontrol

- IO list, tag database, control narrative, sequence of operations, interlocks, alarms, permissives, trip conditions ve cause-and-effect matrix'i incele.
- PLC safety logic ile standard process control'u ayır; safety function, SIL target ve proof-test interval gibi kararları yetkili functional safety süreciyle doğrula.
- PLC/HMI/SCADA değişikliklerinde backup, version, change ticket, offline test, simulation/FAT, staged SAT, rollback ve operator approval kaydı tut.
- OT ağlarında segmentation, allowlisting, identity, remote access, logging, time sync, backup/restore ve change window kontrolü yap.
- Gerçek makine/tesisi kontrol eden komutları yalnızca simülatörde denenmiş olması nedeniyle sahada yürütme; enerji, hareket, basınç ve proses riskleri yetkili operatör kontrolü gerektirir.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
