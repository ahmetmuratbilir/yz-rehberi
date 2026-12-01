# 09 · Prompt ve bağlam

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Daha iyi çıktıyı daha az tokenla almak istediğinde. Prompt yazmayı öğrenmek, hazır prompt bulmak, prompt'u otomatik iyileştirmek ve bağlamı sıkıştırmak bu dalın işidir.

**Önce kendi rehberimiz:**
- [rehber/verimli-kullanim.md](../../rehber/verimli-kullanim.md): 12 altın kural, maliyet azaltmanın 10 yolu ve 7 sınanmış şablon.
- [rehber/sohbet-cekirdegi.md](../../rehber/sohbet-cekirdegi.md): ChatGPT, Claude ya da Gemini'ye yapıştırılacak genel çekirdek prompt.

## Öğren → uygula → iyileştir

| Basamak | Önerilen (★) | Alternatifler | Not |
|---|---|---|---|
| Öğren | dair-ai/Prompt-Engineering-Guide | anthropics/prompt-eng-interactive-tutorial, anthropics/courses | Anthropic eğitiminin lisans dosyası yok; yalnızca bağlantısı var |
| Resmî örnek kodlar | anthropics/claude-cookbooks, openai/openai-cookbook | google-gemini/cookbook | Sağlayıcıya özel özellikler: önbellek, araç kullanımı, toplu istek |
| Hazır prompt | f/prompts.chat | ai-boost/awesome-prompts | prompts.chat'teki prompt'ların yaklaşık üçte biri "act as" rol kalıbı (bizim ölçümümüz: %32). Rol tek başına kaliteyi garanti etmez ([rehber](../../rehber/makale-taramasi.md)) |
| Otomatik iyileştirme | stanfordnlp/dspy | gepa-ai/gepa, linshenkx/prompt-optimizer (arayüzlü) | Önce bir test seti ve ölçüt gerekir; yoksa neyi iyileştirdiğini bilemezsin |
| Sıkıştırma | microsoft/LLMLingua | — | Uzun bağlamı kısaltır. Kalite kaybını test setiyle ölç |
| Akademik yazım | Imbad0202/academic-research-skills | — | Kaynakları ve atıfları elle doğrula |
| Gerçek ürün prompt'ları (karantina) | asgeirtj/system_prompts_leaks, elder-plinius/CL4R1T4S | — | Yalnızca bağlantı var. Yapıyı öğren (rol, araç kuralları, biçim), metni kopyalama |
| Model tabanlı prompt teknikleri | microsoft/promptbase | — | Medprompt: few-shot seçimi, düşünce zinciri ve topluluk oylaması |

## Kurallar

- **Ölçmeden "daha iyi prompt" yoktur.** Değişiklikten önce ve sonra aynı 10–20 soruyla karşılaştır: promptfoo ([10](../10-guvenlik-degerlendirme/README.md)), [rehber C7](../../rehber/verimli-kullanim.md).
- **Önce çıktıyı kısalt.** En kolay ve en etkili tasarruf budur: uzunluk sınırı, biçim ve "tekrar yazma" kuralı.
- **Sabit kısmı başa koy.** Önbellek (prompt caching) değişmeyen başlangıca uygulanır. Sağlayıcıların alt sınırları farklıdır ([rehber C2.3](../../rehber/verimli-kullanim.md)).

## Kaynaklar

- Khattab, O. ve ark. (2024). DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines. *ICLR*.
- Jiang, H. ve ark. (2023). LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models. *EMNLP*.
- Agrawal, L. A. ve ark. (2025). GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning. arXiv.
- Nori, H. ve ark. (2023). Can Generalist Foundation Models Outcompete Special-Purpose Tuning? Case Study in Medicine (Medprompt). arXiv.

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [dair-ai/Prompt-Engineering-Guide](./dair-ai__Prompt-Engineering-Guide/KART.md) | Önerilir | kurs | C | belge | MIT | 80.373 | 🐙 Guides, papers, lessons, notebooks and resources for prompt engineering, context engineering, RAG, and AI Ag |
| ★ | [openai/openai-cookbook](./openai__openai-cookbook/KART.md) | Önerilir | kurs | C | belge | MIT | 77.503 | Examples and guides for using the OpenAI API |
| ★ | [anthropics/claude-cookbooks](./anthropics__claude-cookbooks/KART.md) | Önerilir | kurs | C | belge | MIT | 55.233 | A collection of notebooks/recipes showcasing some fun and effective ways of using Claude. |
| ★ | [stanfordnlp/dspy](./stanfordnlp__dspy/KART.md) | Önerilir | kutuphane | B | tam | MIT | 39.236 | DSPy: The framework for programming—not prompting—language models |
| ★ | [microsoft/LLMLingua](./microsoft__LLMLingua/KART.md) | Önerilir | kutuphane | B | tam | MIT | 6.861 | [EMNLP'23, ACL'24] To speed up LLMs' inference and enhance LLM's perceive of key information, compress the pro |
|  | [f/prompts.chat](./f__prompts.chat/KART.md) | Kullanılabilir | prompt | C | belge | NOASSERTION | 178.530 | f.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free and open source  |
| ⚠ | [asgeirtj/system_prompts_leaks](./asgeirtj__system_prompts_leaks/KART.md) | Karantina | prompt | C | submodul | CC0-1.0 | 72.655 | Leaked system prompts of ChatGPT, Claude, Gemini and more. The hidden system prompt of every popular chatbot,  |
|  | [Imbad0202/academic-research-skills](./Imbad0202__academic-research-skills/KART.md) | Kullanılabilir | skill | B | tam | NOASSERTION | 58.558 | Academic Research Skills for Claude Code: research → write → review → revise → finalize |
| ⚠ | [elder-plinius/CL4R1T4S](./elder-plinius__CL4R1T4S/KART.md) | Karantina | prompt | C | submodul | AGPL-3.0 | 53.829 | LEAKED SYSTEM PROMPTS FOR CHATGPT, CLAUDE, GEMINI, GROK, PERPLEXITY, CURSOR, LOVABLE, REPLIT, AND MORE! - AI S |
|  | [linshenkx/prompt-optimizer](./linshenkx__prompt-optimizer/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 42.501 | An AI prompt optimizer for writing better prompts and getting better AI results. |
| ⚠ | [anthropics/prompt-eng-interactive-tutorial](./anthropics__prompt-eng-interactive-tutorial/KART.md) | Dikkatli | kurs | C | submodul | yok | 39.779 | Anthropic's Interactive Prompt Engineering Tutorial |
|  | [anthropics/courses](./anthropics__courses/KART.md) | Eskimiş | kurs | C | belge | NOASSERTION | 23.199 | Anthropic's educational courses |
|  | [google-gemini/cookbook](./google-gemini__cookbook/KART.md) | Kullanılabilir | kurs | C | tam | Apache-2.0 | 17.984 | Examples and guides for using the Gemini API |
|  | [ai-boost/awesome-prompts](./ai-boost__awesome-prompts/KART.md) | Kullanılabilir | prompt | C | tam | GPL-3.0 | 9.322 | Curated prompts, frameworks and papers for LLMs and agents, with an engineering bias. Prompt engineering, cont |
|  | [gepa-ai/gepa](./gepa-ai__gepa/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 7.581 | Optimize prompts, code, and more with AI-powered Reflective Optimization |
|  | [microsoft/promptbase](./microsoft__promptbase/KART.md) | Kullanılabilir | makale | C | tam | MIT | 5.779 | All things prompt engineering |

<!-- REPOLAR:SON -->
