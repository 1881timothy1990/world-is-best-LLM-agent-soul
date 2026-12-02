---
name: ruun-win11-component-health
description: "DISM, SFC ve bileşen deposu: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# DISM, SFC ve bileşen deposu

## Uygulama
Önce semptom ve disk sağlığı; DISM health/restore ve SFC sonuçlarını uygun sırada değerlendir; source sürümü uyumluluğunu denetle.

## Doğrulama ve teslim
CBS/DISM log özeti, gerçek çıkış kodu, yeniden üretim testi; her onarımı başarı sayma.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Gerçek Windows cihazına otomatik işlem yapma. Değişiklik öncesi build/edition/donanım, yetki, yedek ve rollback doğrula. Defender, Secure Boot, BitLocker, güncelleme ve kurtarma işlevlerini performans bahanesiyle devre dışı bırakma.

## Kaynak başlangıç noktaları
- https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information
- https://learn.microsoft.com/windows-hardware/test/wpt/
- https://learn.microsoft.com/sysinternals/
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
