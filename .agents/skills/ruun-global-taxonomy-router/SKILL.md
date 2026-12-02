---
name: ruun-global-taxonomy-router
description: Her alandaki görevi üç ayrı sınıflandırma eksenine eşleştirip ilgili RUUN skilllerini seç.
---
# Küresel eğitim, meslek ve sektör yönlendiricisi

## İş akışı
1. Görevin eğitim/akademik, mesleki veya sektör odaklı olup olmadığını belirle; gerekiyorsa üçünü ayrı ayrı eşleştir. Katalogdaki `education-router`, `occupation-router`, `sector-router` gruplarını kullan.
2. 11 ISCED-F ana alanı (00–10), 43 ISCO-08 alt ana meslek grubu ve 22 ISIC Rev.5 sektör ana grubundan en ilgili olanları seç. Kesin kodu resmi kaynaktan doğrula.
3. İlgili akademik alan skillini ve eski v7 uzmanlık skilllerini seç; ihtiyaç varsa `ruun-specialty-profile-builder` ile daha dar kapsamlı profil çıkar. Binlerce skill'i bağlama topluca yükleme.
4. Ülkeye ve kuruma özel farkları, uzman yetkisini ve veri güncelliğini değerlendir. Çıktıyı görev türüne göre doğrula.

## Referanslar
https://unstats.un.org/unsd/classifications/Family/Detail/1046
https://www.ilo.org/publications/international-standard-classification-occupations-2008-isco-08-structure
https://unstats.un.org/unsd/classifications/Family/Detail/2095
https://esco.ec.europa.eu/en/classification
https://www.onetcenter.org/database.html
https://nces.ed.gov/ipeds/cipcode/browse.aspx?y=56
