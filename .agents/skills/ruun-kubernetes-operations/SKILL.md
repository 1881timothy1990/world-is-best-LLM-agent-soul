---
name: ruun-kubernetes-operations
description: 'Kubernetes operasyonları: Manifest, RBAC, resource limit ve rollout
  planını incele; dry-run ve sağlık kontrolü yap.'
metadata:
  version: '7.0'
  category: Yazılım
---

# Kubernetes operasyonları

## İş akışı
1. Hedef, kapsam, mevcut kanıt, ortam ve izinleri belirle.
2. Manifest, RBAC, resource limit ve rollout planını incele; dry-run ve sağlık kontrolü yap.
3. Uygun bağımsız kontrolü seç; sonuç ve belirsizliği kaydet.
4. Kabul ölçütüne göre sonucu değerlendir; başarısızlıkta yöntemi düzelt.

## Teslim ve doğrulama
Kullanılan kaynak/sürüm, varsayımlar, alan özelindeki kontrolün gerçek sonucu, risk ve sınırlamalar. Çalıştırılmayan kontrole PASS verme. Yüksek riskli uygulamalarda uzman incelemesi, gerekli izin ve geri dönüş planı kullan.
