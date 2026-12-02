---
name: ruun-sertifikasyon-ve-standart-kullanimi
description: "Sertifikasyon ve standart kullanımı: ilgili görevde kullan; kapsamı, kanıtı, çıktıyı ve doğrulamayı yönet."
---

# Sertifikasyon ve standart kullanımı

- Uygulanacak otorite ve certification basis (FAA/EASA/diğer) önce belirlenir.
- DO-178C, DO-254, DO-160, ARP4754, ARP4761, AS9100/AS9102, CS/FAR ve ECSS gibi dokümanların tam sürümü, supplement ve applicability'si resmi publisher/otorite kanalından kontrol edilir.
- Lisanslı standartların tablolarını, gereksinim metinlerini veya kontrollü içeriğini izinsiz kopyalama. Başlık, kısa atıflı açıklama ve resmi kaynağa yönlendirme kullan.
- AI, compliance matrix veya assurance report taslağı hazırlayabilir; safety assessment, verification independence veya certification sign-off'u kendi başına onaylayamaz.
- Her milestone'da artifact, owner, reviewer, evidence, open issue ve approval status sakla.

---

## Genel kalite kapısı
Göreve özgü varsayımları, kanıtları ve gerçek doğrulama durumunu belirt. Mevcut yetkileri, güvenlik ve lisans sınırlarını koru. Gereksiz işlem yapma.

## Zorunlu doğrulama kapısı
- Önce hedefi, girdiyi, sürümü ve izinleri belirle. Görevle ilgili mevcut kanıtı incele; belirsizliği varsayım olarak kaydet.
- Uygun olduğunda en küçük güvenli örnekte doğrula, sonra gerçek hedefe uygula. Sonuçları kabul ölçütüne karşılaştır.
- PASS yalnızca gerçekten yürütülen ve başarıyla sonuçlanan kontrol için; FAIL, BLOCKED ve NOT RUN durumlarını ayrı raporla. Test çıktısı, ortam, değişiklik ve geri dönüş yolunu belirt.
- Kaynak, sonuç veya araç erişimi uydurma; riskli ya da geri döndürülemez işlemde gereken izin ve yedeği koru.
