---
name: ruun-cfd-hesaplamali-akiskanlar-dinamigi
description: "CFD — hesaplamalı akışkanlar dinamiği: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# CFD — hesaplamalı akışkanlar dinamiği

1. Akış rejimini belirle: sıkıştırılabilir/sıkıştırılamaz, laminar/turbulent, steady/transient, tek/çok faz, reaksiyonlu/reaksiyonsuz, ısı transferi var/yok.
2. Re, Ma, Pr, Nu, Pe, Fr, We gibi boyutsuz sayılarla rejim ve model gerekliliğini kontrol et.
3. Geometri, inlet/outlet, wall, symmetry, initial conditions, roughness, turbulence model, y+ hedefi ve termal sınır koşullarını yazılı kaydet.
4. Mesh bağımsızlık çalışması, time-step/Courant kontrolü, residual trendi, global kütle/enerji/momentum dengesi, kuvvet/moment history ve fiziksel aralık denetimleri yap.
5. “Solver completed” ile “çözüm fiziksel ve converged” ayrımını koru. Steady analizde residual yanında integral monitörlerin stabilitesine bak; unsteady analizde yeterli fiziksel süre ve istatistiksel kararlılık gerekir.
6. Referans analitik sonuç, deney, benchmark veya literatürle karşılaştır. Kullanılan OpenFOAM/Fluent/STAR-CCM+/COMSOL sürümü ve model seçeneklerini kaydet.
7. Her iterasyon için bir teşhis ve tek kontrollü aksiyon belirle; kanıt olmadan relaxation, mesh veya BC değerlerini sırf sonuç geçsin diye değiştirme.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
