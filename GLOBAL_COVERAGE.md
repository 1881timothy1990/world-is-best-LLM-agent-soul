# RUUN v8 — Dünya çapında uzmanlık kapsamı

Bu sürüm tüm ana eğitim alanlarını, ISCO-08 alt ana meslek gruplarını ve ISIC Rev.5 sektör ana gruplarını kapsayan bir yönlendirme kataloğudur. Dünyadaki her üniversitenin her dersini veya her mesleğin yetkinliklerini ayrı ayrı içeri almış değildir. 122 akademik profil özgün RUUN örnekleridir, tam resmi program listesi değildir. ISCO-08'in 436 birim grubunun ve ISIC Rev.5'in 463 ayrıntılı sınıfının her biri için ayrı skill üretilmedi. ESCO/O*NET/CIP veri setleri indirilmedi; resmi başvuru kaynakları olarak kaydedildi.

| Katman | Yeni dosya |
|---|---:|
| Akademik bölüm ve uzmanlık | 122 |
| ISCED-F ana alan yönlendiricileri | 11 |
| ISCO-08 alt ana meslek grupları | 43 |
| ISIC Rev.5 sektör ana grupları | 22 |
| Meta-skill | 3 |
| Toplam yeni | 201 |
| Korunan v7 | 382 |
| Toplam | 583 |

## Referanslar (2 Aralık 2026)
- education: https://unstats.un.org/unsd/classifications/Family/Detail/1046
- occupation: https://www.ilo.org/publications/international-standard-classification-occupations-2008-isco-08-structure
- sector: https://unstats.un.org/unsd/classifications/Family/Detail/2095
- esco: https://esco.ec.europa.eu/en/classification
- onet: https://www.onetcenter.org/database.html
- cip: https://nces.ed.gov/ipeds/cipcode/browse.aspx?y=56
- ISCO alt ana grup listesi: https://www.instat.gov.al/en/documentation/classifications/version/level/?levId=728
- ISCED genel kapsamı: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=International_Standard_Classification_of_Education_%28ISCED%29

## v9 ek kapsam (100)
- win11: 38
- marketing: 14
- product: 9
- smm: 7
- cm: 8
- aiops: 12
- trust: 9
- meta9: 3

Önceki global akademik ve mesleki kapsam korundu. Bütün Windows registry değerleri ve bütün platform API uçları tek tek kataloglanmış değildir.


## v10 extension
65 new cross-domain quality workflows: {'v10-qa': 40, 'v10-reason': 4, 'v10-research': 5, 'v10-engineering': 5, 'v10-meta': 11}. Existing educational and occupation coverage unchanged.

## v11 Mega Knowledge
- v11-quantum-foundations: 16
- v11-quantum-information: 20
- v11-quantum-matter: 15
- v11-cosmos: 16
- v11-physical-earth: 12
- v11-life-health: 10
- v11-global-professions: 10
- v11-knowledge-engineering: 10

Total: 857; 748 previous files preserved. This is not all knowledge. Occupational and academic dataset ingestion is opt-in via taxonomy_ingest.py; official full datasets not included.


## v12 extension
990 skills (857 preserved, 133 new). Run `python orchestrator.py plan tasks.json` to compute dependency/resource-safe waves; `python -m unittest -v test_orchestrator.py` for planner tests. Planner does not invoke LLMs, apps or external tools.


## v13 extension
1086 skills; 990 unchanged and 96 new. See GAP_AUDIT.md and RUNTIME_GUIDE.md. The executor runs registered read-only local QA checks, not arbitrary agents or commands.


## v14 update
12 automation workflows; local legacy MCP subset, bounded read-only tools, cross-platform CI definition and release gate. See MCP_GUIDE.md. Remote authentication, real client/agent and complete external data import remain separate work.
