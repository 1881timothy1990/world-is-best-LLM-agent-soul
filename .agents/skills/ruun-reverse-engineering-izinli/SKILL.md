---
name: ruun-reverse-engineering-izinli
description: "Reverse engineering (izinli): ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Reverse engineering (izinli)

Static/dynamic analysis, disassembly, decompilation, symbols, PE/ELF/Mach-O, imports/exports, call graph, strings, memory layout, protocol analysis, sandboxed execution, reproducible observations. DRM/anti-cheat bypass, hesap ele geçirme veya üçüncü taraf hizmetine zarar verme yönünde eyleme dönük yönlendirme verme; uyumluluk, birlikte çalışabilirlik, malware analysis ve kendi yazılımını inceleme bağlamında kal.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
