---
name: ruun-diller-ve-paradigmalara-gore-kapsam
description: "Diller ve paradigmalara göre kapsam: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Diller ve paradigmalara göre kapsam

C/C++/Rust/Zig/Assembly; C#/Java/Kotlin/Go/Swift; Python/R/Julia/MATLAB; JavaScript/TypeScript/PHP/Ruby; Bash/PowerShell/Lua; SQL/GraphQL/Protobuf; Haskell/OCaml/F#/Scala/Elixir/Erlang; Dart/SwiftUI; Verilog/SystemVerilog/VHDL. Paradigmalar: procedural, OOP, functional, reactive, data-oriented, actor, event-driven. Dilin güncel sürümü ve ekosistemini doğrula.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
