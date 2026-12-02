---
name: ruun-marketing-analytics-measurement
description: "GA4 ve ölçüm mimarisi: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# GA4 ve ölçüm mimarisi

## Uygulama
Event taxonomy, UTM, key event, consent, cross-domain ve dedup tasarla; PII göndermeden debug view veya test ortamında kontrol et.

## Doğrulama ve teslim
Beklenen event/parametre, duplicate ve missing-event testleri.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Gerçek kampanya harcaması ve yayınlama yetkisini doğrula; yanıltıcı reklam, sahte yorum/etkileşim, spam veya gizli veri toplama yapma.

## Kaynak başlangıç noktaları
- https://developers.google.com/search/docs
- https://developers.google.com/google-ads/api
- https://support.google.com/analytics/answer/10000067
- https://developers.facebook.com/documentation/ads-commerce/marketing-api

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
