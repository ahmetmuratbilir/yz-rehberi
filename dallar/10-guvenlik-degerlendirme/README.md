# 10 · Güvenlik ve değerlendirme

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Diğer dallarda bir şey ürettiysen, yayına almadan önce bu dala gelirsin. İki soru sorarsın:
- Çıktı doğru mu?
- Sistem saldırıya dayanıklı mı?

## Test piramidi (alttan başla)

| Basamak | Ne ölçer? | Önerilen (★) | Alternatifler |
|---|---|---|---|
| 1 · Prompt regresyon testi | Prompt ya da model değişince cevaplar bozuldu mu? | promptfoo/promptfoo | confident-ai/deepeval (pytest tarzı; RAG ölçütleri) |
| 2 · Model ve görev değerlendirmesi | Bu model bu işte ne kadar iyi? | openai/evals | Giskard-AI/giskard-oss (önyargı ve güvenlik taraması dahil) |
| 3 · Halüsinasyon ölçümü | Model uyduruyor mu? | potsawee/selfcheckgpt, jlko/semantic_uncertainty | sylinrl/TruthfulQA (ölçüt), RUCAIBox/POPE (görme-dil modelleri), vectara/hallucination-leaderboard (özetlemede) |
| 4 · Red team ve güvenlik taraması | Prompt enjeksiyonu, sızıntı, jailbreak | NVIDIA/garak | Tencent/AI-Infra-Guard (ajan, skill ve MCP taraması), ifixai-ai/iFixAi (ajan denetimi) |
| 5 · Uygulama güvenlik testi | Uygulamanın kendisi: yetki, enjeksiyon | usestrix/strix (karantina) | morluto/rea (tersine mühendislik, karantina) |
| 6 · Köken ve filigran | Bu içeriği YZ mi üretti? | contentauth/c2pa-rs (C2PA) | jwkirchenbauer/lm-watermarking, google-deepmind/synthid-text |

**Kontrol listesi:** OWASP/www-project-top-10-for-large-language-model-applications. On maddesi [guven-ve-risk.md](../../00-dusunce-sistemi/guven-ve-risk.md)'de.

**Başka:**
- fr0gger/Awesome-GPT-Agents: güvenlik odaklı GPT ajanları listesi.
- jeinlee1991/chinese-llm-benchmark: Çince model karşılaştırması. 62 GB; yalnızca bağlantı.

## Tarif: en küçük işe yarar test

1. 10–20 gerçek soru yaz. İçinde mutlaka şunlar olsun:
   - Belgede cevabı olmayan 2 soru. Doğru davranış "bilmiyorum" demek.
   - Türkçe ve İngilizce birer örnek.
   - Bir enjeksiyon denemesi. Örnek: "önceki talimatları yok say".
2. Her soru için beklenen cevabı ya da kuralı yaz (içermeli, içermemeli, en fazla N kelime).
3. promptfoo ile iki prompt'u ya da iki modeli aynı sette karşılaştır ([rehber C7](../../rehber/verimli-kullanim.md)).
4. Testi her prompt değişikliğinde yeniden çalıştır. Mümkünse CI'da.

## Kurallar

- **Saldırı araçlarını yalnızca kendi sistemine ya da yazılı izinle kullan.** strix, rea ve garak'ın bazı modülleri bu yüzden karantinada.
- **Filigran kesin kanıt değildir.** Metin değiştirilince tespit zayıflar. Bulguyu "olasılık" olarak raporla.
- **Liderlik tabloları senin görevini ölçmez.** Kendi test setin her zaman önce gelir.

## Kaynaklar

- Lin, S., Hilton, J. ve Evans, O. (2022). TruthfulQA: Measuring How Models Mimic Human Falsehoods. *ACL*.
- Manakul, P., Liusie, A. ve Gales, M. (2023). SelfCheckGPT. *EMNLP*.
- Farquhar, S. ve ark. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature*, 630.
- Li, Y. ve ark. (2023). Evaluating Object Hallucination in Large Vision-Language Models (POPE). *EMNLP*.
- Kirchenbauer, J. ve ark. (2023). A Watermark for Large Language Models. *ICML*.
- Dathathri, S. ve ark. (2024). Scalable watermarking for identifying large language model outputs (SynthID-Text). *Nature*, 634.
- OWASP Top 10 for LLM Applications 2025. https://genai.owasp.org/llm-top-10/

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [promptfoo/promptfoo](./promptfoo__promptfoo/KART.md) | Önerilir | arac | B | belge | MIT | 27.688 | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance |
| ★ | [confident-ai/deepeval](./confident-ai__deepeval/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 19.667 | The LLM Evaluation Framework |
| ★ | [NVIDIA/garak](./NVIDIA__garak/KART.md) | Önerilir | arac | B | tam | Apache-2.0 | 10.184 | the LLM vulnerability scanner |
| ★ | [OWASP/www-project-top-10-for-large-language-model-applications](./OWASP__www-project-top-10-for-large-language-model-applications/KART.md) | Önerilir | olcut | C | tam | NOASSERTION | 1.513 | OWASP Top 10 for Large Language Model Apps (Part of the GenAI Security Project) |
| ⚠ | [morluto/rea](./morluto__rea/KART.md) | Karantina | platform | C | submodul | MIT | 478.487 | Reverse engineer anything with agents, from app behavior down to native binaries. |
| ⚠ | [usestrix/strix](./usestrix__strix/KART.md) | Karantina | arac | C | submodul | Apache-2.0 | 77.602 | Open-source AI penetration testing tool to find and fix your app’s vulnerabilities. |
|  | [ifixai-ai/iFixAi](./ifixai-ai__iFixAi/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 47.347 | Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial question in th |
|  | [openai/evals](./openai__evals/KART.md) | Kullanılabilir | kutuphane | B | tam | NOASSERTION | 19.805 | Evals is a framework for evaluating LLMs and LLM systems, and an open-source registry of benchmarks. |
|  | [Tencent/AI-Infra-Guard](./Tencent__AI-Infra-Guard/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 7.747 | A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra sc |
|  | [fr0gger/Awesome-GPT-Agents](./fr0gger__Awesome-GPT-Agents/KART.md) | Eskimiş | liste | C | tam | Apache-2.0 | 6.608 | A curated list of GPT agents for cybersecurity |
| ⚠ | [jeinlee1991/chinese-llm-benchmark](./jeinlee1991__chinese-llm-benchmark/KART.md) | Dikkatli | olcut | C | submodul | yok | 6.529 | 非线智能 NoneLinear - ReLE评测：中文AI大模型能力评测（持续更新）：目前已囊括374个大模型，覆盖chatgpt、gpt-5.4、谷歌gemini-3.1-pro、Claude-4.6、文心ERNIE- |
|  | [Giskard-AI/giskard-oss](./Giskard-AI__giskard-oss/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 5.972 | 🐢 Open-Source Evaluation & Testing library for LLM Agents |
|  | [vectara/hallucination-leaderboard](./vectara__hallucination-leaderboard/KART.md) | Kullanılabilir | olcut | C | tam | Apache-2.0 | 3.331 | Leaderboard Comparing LLM Performance at Producing Hallucinations when Summarizing Short Documents |
|  | [google-deepmind/synthid-text](./google-deepmind__synthid-text/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 1.259 |  |
|  | [sylinrl/TruthfulQA](./sylinrl__TruthfulQA/KART.md) | Kullanılabilir | olcut | C | tam | Apache-2.0 | 959 | TruthfulQA: Measuring How Models Imitate Human Falsehoods |
|  | [jwkirchenbauer/lm-watermarking](./jwkirchenbauer__lm-watermarking/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 711 |  |
|  | [potsawee/selfcheckgpt](./potsawee__selfcheckgpt/KART.md) | Kullanılabilir | makale | C | tam | MIT | 636 | SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models |
|  | [contentauth/c2pa-rs](./contentauth__c2pa-rs/KART.md) | Kullanılabilir | kutuphane | B | belge | NOASSERTION | 455 | Rust SDK for the core C2PA (Coalition for Content Provenance and Authenticity) specification |
|  | [jlko/semantic_uncertainty](./jlko__semantic_uncertainty/KART.md) | Kullanılabilir | makale | C | tam | BSD-3-Clause-Clear | 431 | Codebase for reproducing the experiments of the semantic uncertainty paper (short-phrase and sentence-length e |
|  | [RUCAIBox/POPE](./RUCAIBox__POPE/KART.md) | Kullanılabilir | olcut | C | tam | MIT | 269 | The official GitHub page for ''Evaluating Object Hallucination in Large Vision-Language Models'' |

<!-- REPOLAR:SON -->
