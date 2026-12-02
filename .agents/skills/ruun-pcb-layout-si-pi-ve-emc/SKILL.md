---
name: ruun-pcb-layout-si-pi-ve-emc
description: "PCB layout, SI/PI ve EMC: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# PCB layout, SI/PI ve EMC

- Stack-up, impedance target, dielectric, copper, via geometry ve fab capability'yi üretici stack-up verisiyle belirle.
- Return current path, loop area, decoupling, ground/reference partition, power plane, connector entry, cable, shielding, stitching vias ve ESD path'lerini incele.
- High-speed bus için rise/fall time, transmission-line effects, termination, skew, crosstalk, eye margin, jitter ve reference plane continuity'yi değerlendir.
- PI için PDN impedance, transient load, regulator loop stability, bulk/high-frequency decoupling, plane inductance ve rail sequencing'i kontrol et.
- EMC için emission/immunity, conducted/radiated coupling, common/differential mode, cable harness, enclosure seams ve test setup'ı hesaba kat.
- Clearance/creepage, isolation, fuse/breaker, protective earth, insulation class ve safety spacing'i uygulanacak standardın ve çalışma geriliminin gereğine göre doğrula.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
