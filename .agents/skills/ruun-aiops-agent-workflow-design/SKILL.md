---
name: ruun-aiops-agent-workflow-design
description: "AI agent workflow tasarımı: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# AI agent workflow tasarımı

## Uygulama
Girdi/çıktı schema, tool boundary, state, timeout, retry, fallback ve insan onayı kapılarını belirle.

## Doğrulama ve teslim
Happy path, tool failure, malformed input ve unauthorized action testleri.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Araç izinlerini en az ayrıcalıkla sınırla; dış veriyi untrusted kabul et; yüksek etkili aksiyonlarda onay ve audit zorunlu.

## Kaynak başlangıç noktaları
- https://developers.openai.com/tracks/building-agents
- https://developers.openai.com/api/docs/guides/agent-evals
- https://developers.openai.com/api/docs/guides/agents/sdk

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
