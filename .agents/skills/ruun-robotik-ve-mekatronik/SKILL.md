---
name: ruun-robotik-ve-mekatronik
description: "Robotik ve mekatronik: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Robotik ve mekatronik

- Coordinate frames, units, joint types, kinematic chain, forward/inverse kinematics, Jacobian, singularities, payload, reach, speed, torque and inertia'yı belirle.
- Motion planning'de collision geometry, keep-out zones, velocity/acceleration/jerk limits, stopping distance ve uncertainty margins'i kontrol et.
- Sensor fusion'da calibration, timestamp, frame alignment, noise model, bias, drift, observability ve synchronization'ı ele al.
- Simülasyonda collision-free trajectory çıkması gerçek robotun güvenli olduğunu kanıtlamaz; reduced-speed validation, safeguarding, e-stop, interlock ve workspace review gerekir.
- Gripper/end-effector ve tool change'de payload/center of gravity/air or electric supply/communication safety'yi hesaba kat.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
