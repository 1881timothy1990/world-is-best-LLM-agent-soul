# Kaynak dizini — 2 Aralık 2026

Kataloglar web üzerinden bulundu. Dış depoların tam içeriği, lisansı, commit ve çalıştırılabilir kodu tek tek denetlenmedi; paket içerisine kopyalanmadı ve kurulmadı. Yeni v5 skill akışları özgün kısa yönergelerdir. v4 skill içerikleri kullanıcının sağladığı arşivden dönüştürüldü.

- [OpenAI skill format](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI skills](https://github.com/openai/skills)
- [Agent Skills standard](https://github.com/agentskills/agentskills)
- [Superpowers](https://github.com/obra/superpowers)
- [Addy Osmani](https://github.com/addyosmani/agent-skills)
- [Anthropic](https://github.com/anthropics/skills)
- [Trail of Bits](https://github.com/trailofbits/skills)
- [Marketing Skills](https://github.com/coreyhaines31/marketingskills)
- [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)
- [Vercel skill discovery](https://github.com/vercel-labs/skills)
- [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Custom Instructions](https://help.openai.com/tr-tr/articles/8096356-chatgpt-custom-instructions)
## v6 — 2 Aralık 2026, incelenen kaynaklar
- https://agentskills.io/specification — biçim kuralları.
- https://learn.chatgpt.com/docs/build-skills — Codex keşif konumları.
- https://learn.chatgpt.com/docs/agent-configuration/agents-md — global/repo talimatları.
- https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra — katalog yükü.
- https://github.com/obra/superpowers — debugging ve test doğrulama yaklaşımı.
- https://github.com/K-Dense-AI/scientific-agent-skills — bilimsel kapsam için referans.
- https://github.com/trailofbits/skills — güvenlik ve RE kapsamı için referans.
Bu kaynaklar keşif ve tasarım referansıdır; üçüncü taraf kod/skill topluca kopyalanmamış veya kurulmamıştır. v6 yeni içerikleri özgün görev tanımlarıdır.

## v7
Önceki kaynak dizini korundu. Yeni modüller özgün kısa iş akışlarıdır; harici katalogların en iyi olduğu veya güncel sürümlerinin doğrulandığı iddia edilmez.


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

## v9 kaynak kontrolü — 2026-12-02
Resmî kaynak başlangıç noktaları; her API/ayar için göreve özgü belge yeniden doğrulanır.

### win11
- https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information
- https://learn.microsoft.com/windows-hardware/test/wpt/
- https://learn.microsoft.com/sysinternals/
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines

### marketing
- https://developers.google.com/search/docs
- https://developers.google.com/google-ads/api
- https://support.google.com/analytics/answer/10000067
- https://developers.facebook.com/documentation/ads-commerce/marketing-api

### product
- https://www.scrum.org/resources/what-product-goal

### smm
- https://developers.facebook.com/docs/
- https://developers.facebook.com/documentation/ads-commerce/marketing-api

### cm
- https://discord.com/safety-library
- https://discord.com/guidelines

### aiops
- https://developers.openai.com/tracks/building-agents
- https://developers.openai.com/api/docs/guides/agent-evals
- https://developers.openai.com/api/docs/guides/agents/sdk

### trust
- https://www.ftc.gov/business-guidance/resources/scams-your-small-business-guide-business
- https://consumer.ftc.gov/consumer-alerts/2026/05/run-small-business-pay-your-bills-not-scammers

### meta9
- https://learn.microsoft.com/en-us/windows/release-health/
- https://developers.openai.com/api/docs/guides/agent-evals

Microsoft tablosunda 19 Kasım 2026 itibarıyla 26H2 build 26300.10075, 25H2 build 26200.10075, yeni cihazlara özel 26H1 build 28000.3620 ve 24H2 build 26100.9974 (10 Kasım) listeleniyor. D güncellemeleri preview, B güvenlik güncellemesi; son tabloyu gerçek görevde yeniden kontrol et. 24H2 Home/Pro destek sonu ile Enterprise/Education farklıdır. Bu anlık kayıt daha yeni güncellemelerin olmadığı garantisi değildir.


## v10 references (2026-12-02)
- https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/ — testing concepts and risk management.
- https://learn.microsoft.com/en-us/windows-hardware/test/wpt/ — Windows performance tracing.
- https://developers.openai.com/api/docs/guides/agent-evals — repeatable agent evaluation.
Original RUUN workflows; no certification or external skill installation claimed.

## v11 research starting points — 2026-12-02
- MIT: [MIT OCW Quantum Physics I](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/)
- NIST: [NIST CODATA physical constants (2022 values; 2026 adjustment scheduled)](https://physics.nist.gov/cuu/Constants/)
- IBM: [IBM Quantum Learning course catalogue](https://quantum.cloud.ibm.com/learning/en/courses)
- PDG: [2026 Review of Particle Physics](https://pdg.lbl.gov/2026/)
- NASA: [NASA astrophysics research programs](https://science.nasa.gov/astrophysics/programs/research-programs/)
- ESA: [ESA Euclid overview](https://www.esa.int/Science_Exploration/Space_Science/Euclid_overview)
- IPCC: [IPCC AR6 synthesis](https://www.ipcc.ch/report/ar6/syr/)
- WHO: [WHO guidelines](https://www.who.int/publications/who-guidelines)
- ILO: [ILO ISCO-08](https://ilostat.ilo.org/methods/concepts-and-definitions/classification-occupation/)
- ESCO: [ESCO data downloads](https://esco.ec.europa.eu/en/use-esco/download)
- ONET: [O*NET database](https://www.onetcenter.org/database.html)
- ISCED: [UN ISCED-F classification](https://unstats.un.org/unsd/classifications/Family/Detail/1046)
- ISIC: [UN ISIC Rev.5](https://unstats.un.org/unsd/classifications/Family/Detail/2095)
- CROSSREF: [Crossref REST metadata](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)

Original workflows; no complete third-party datasets or course contents imported. Links are entry points, not proof of every module.


## v12 primary reference index (recheck versions before use)
- C#: https://learn.microsoft.com/en-us/dotnet/csharp/
- Rust: https://doc.rust-lang.org/stable/reference/
- Android: https://developer.android.com/training/testing/fundamentals
- Apple: https://developer.apple.com/documentation/testing/
- MDN: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility
- Windows: https://learn.microsoft.com/en-us/windows/apps/
- Linux: https://docs.kernel.org/
- Java: https://dev.java/learn/
- REA: https://github.com/morluto/rea
- REA Skill: https://github.com/smartworldarafath/REA_Skill
- After Effects: https://helpx.adobe.com/after-effects/desktop.html
- Premiere: https://www.adobe.com/learn/premiere-pro/web/create-edit-sequence
- Kubernetes: https://kubernetes.io/docs/
- Agent Skills: https://agentskills.io/specification
REA references only; upstream implementation not installed or vendored.


## v13 research starting points (reviewed 2026-12-02; verify versions and applicability for each task)
- ACM CS2023 knowledge areas: https://csed.acm.org/knowledge-areas/
- SFIA 9 skills directory: https://sfia-online.org/en/sfia-9/skills
- O*NET content model: https://www.onetcenter.org/content.html
- NIST generative AI risk profile: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- NIST incident response: https://csrc.nist.gov/projects/incident-response
- NIST PQC publications: https://csrc.nist.gov/Projects/post-quantum-cryptography/publications
- NIST smart manufacturing: https://www.nist.gov/programs-projects/digital-thread-smart-manufacturing
- OpenMP specifications: https://www.openmp.org/specifications/
- Cochrane handbook: https://www.cochrane.org/handbook
- EQUATOR reporting guidelines: https://equator-network.org/reporting-guidelines/
- FAO HACCP: https://www.fao.org/good-hygiene-practices-haccp-toolbox/haccp/introduction-to-haccp/en
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- NASA systems engineering handbook appendix: https://www.nasa.gov/reference/system-engineering-handbook-appendix/
Original task workflows, not a full reproduction or licensed import of the frameworks.


## v14 automation sources (reviewed 2026-12-02)
- https://blog.modelcontextprotocol.io/posts/mcp-roadmap/
- https://developers.openai.com/learn/docs-mcp
- https://developers.openai.com/plugins/build/mcp-server
- https://docs.github.com/en/actions
- https://docs.github.com/en/actions/reference/security/secure-use
- https://docs.github.com/en/actions/tutorials/build-and-test-code/python
- https://docs.github.com/en/pull-requests
- https://docs.github.com/en/repositories
- https://modelcontextprotocol.io/specification/2025-11-25

## v15 source references (checked 2026-12-02)
- https://docs.github.com/en/rest/repos/contents
- https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits
- https://developers.openai.com/api/docs/guides/supervised-fine-tuning
- https://help.openai.com/en/articles/8590148-memory-in-chatgpt

## v16 efficiency and integrations
- https://learn.chatgpt.com/docs/customization/overview — progressive skill disclosure and scoped customization.
- https://learn.chatgpt.com/docs/build-skills — metadata-first discovery and reviewed supporting resources.
- https://developers.openai.com/api/docs/guides/latency-optimization — reduce unnecessary requests and prompt/output size, measure latency.
- https://developers.openai.com/api/docs/guides/prompt-caching — stable prefix and provider usage metrics, model-specific caching.
