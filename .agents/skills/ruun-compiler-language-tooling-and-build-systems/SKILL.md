---
name: ruun-compiler-language-tooling-and-build-systems
description: "Compiler, language tooling and build systems: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Compiler, language tooling and build systems

Lexer/parser/AST/IR, type checker, optimizer, codegen, linker/loader, ABI, symbols, relocations, JIT/AOT, bytecode, FFI, CMake/Ninja/MSBuild/Bazel/Gradle/Maven, package resolution ve reproducible build.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
