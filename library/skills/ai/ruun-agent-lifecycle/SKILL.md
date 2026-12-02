---
name: ruun-agent-lifecycle
description: "Agent lifecycle: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Agent lifecycle

1. Scope: job, users, boundaries, success criteria.
2. Design: model, tools, memory, control flow, context strategy.
3. Implement: loop, schemas, tool adapters, traceability.
4. Evaluate: task set, graders, baseline, failure taxonomy.
5. Harden: permissions, sandbox, budgets, rate limits, policy enforcement in code.
6. Deploy: staged rollout, monitoring, rollback, fallback.
7. Observe: traces, cost, latency, quality, incidents → eval updates.

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
