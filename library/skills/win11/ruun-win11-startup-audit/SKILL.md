---
name: ruun-win11-startup-audit
description: "Başlangıç ve Autoruns inceleme: ilgili görevde kanıt, uygulama ve doğrulama akışı."
---

# Başlangıç ve Autoruns inceleme

## Uygulama
Autoruns ve Task Manager ile publisher, imza, path, kullanım ve bağımlılıkları incele; Microsoft ve güvenlik girdilerini rastgele kapatma; gerekirse tek üçüncü taraf girdisini kontrollü devre dışı bırak.

## Doğrulama ve teslim
Logon süresi, hizmet/uygulama işlevleri ve orijinal başlangıç ayarları doğrulandı.
Kanıtı, varsayımı, gerçek test sonucu (PASS/FAIL/BLOCKED/NOT RUN), açık riskleri ve gerekiyorsa geri alma yolunu raporla.

## Güvenlik ve kapsam
Gerçek Windows cihazına otomatik işlem yapma. Değişiklik öncesi build/edition/donanım, yetki, yedek ve rollback doğrula. Defender, Secure Boot, BitLocker, güncelleme ve kurtarma işlevlerini performans bahanesiyle devre dışı bırakma.

## Kaynak başlangıç noktaları
- https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information
- https://learn.microsoft.com/windows-hardware/test/wpt/
- https://learn.microsoft.com/sysinternals/
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines

Kaynaklar kategori referansıdır; her işlem ve API için ilgili güncel birincil belgeyi ayrıca kontrol et.
