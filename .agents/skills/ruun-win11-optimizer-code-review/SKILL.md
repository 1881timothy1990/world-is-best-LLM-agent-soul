---
name: ruun-win11-optimizer-code-review
description: "Win11 optimizer kod ve script denetimi: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# Win11 optimizer kod ve script denetimi

## Uygulama
Registry, servis, task, paket, boot ve security değişikliklerini sınıflandır; her satırın etki/kanıt/geri dönüşünü incele; internetten alınan scripti çalıştırmadan önce statik analiz.

## Doğrulama ve teslim
Risk matrisi, no-op/VM test, değişiklik manifestosu ve restore testi.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Gerçek Windows cihazına otomatik işlem yapma. Değişiklik öncesi build/edition/donanım, yetki, yedek ve rollback doğrula. Defender, Secure Boot, BitLocker, güncelleme ve kurtarma işlevlerini performans bahanesiyle devre dışı bırakma.

## Kaynak başlangıç noktaları
- https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information
- https://learn.microsoft.com/windows-hardware/test/wpt/
- https://learn.microsoft.com/sysinternals/
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
