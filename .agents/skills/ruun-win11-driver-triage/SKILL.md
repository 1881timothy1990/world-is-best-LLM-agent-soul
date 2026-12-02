---
name: ruun-win11-driver-triage
description: "Sürücü, PnP ve aygıt hataları: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# Sürücü, PnP ve aygıt hataları

## Uygulama
Hardware ID, driver version/provider, Device Manager code ve setupapi logunu eşleştir; OEM/signed sürücüleri karşılaştır; DDU gibi agresif yöntemleri yalnızca gerekli olduğunda planla.

## Doğrulama ve teslim
Aygıt çalışması, event log, uyku/uyanma, önceki sürücüye dönüş.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Gerçek Windows cihazına otomatik işlem yapma. Değişiklik öncesi build/edition/donanım, yetki, yedek ve rollback doğrula. Defender, Secure Boot, BitLocker, güncelleme ve kurtarma işlevlerini performans bahanesiyle devre dışı bırakma.

## Kaynak başlangıç noktaları
- https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information
- https://learn.microsoft.com/windows-hardware/test/wpt/
- https://learn.microsoft.com/sysinternals/
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
