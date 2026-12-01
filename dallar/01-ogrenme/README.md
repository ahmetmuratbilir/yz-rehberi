# 01 · Öğrenme

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Bir konuyu ilk kez öğreneceksen ya da bir araca geçmeden önce temeli oturtmak istiyorsan. Diátaxis'teki adıyla bu dal "öğretici" (tutorial) türündedir: yaparak öğrenirsin.

## Öğrenme yolu (sırayla)

| Basamak | Hedef | Önce bunu (★) | Sonra ya da alternatif |
|---|---|---|---|
| 1 · Genel tablo | Üretken YZ nedir, ne yapar, nerede hata yapar? | microsoft/generative-ai-for-beginners | microsoft/AI-For-Beginners, microsoft/ML-For-Beginners (klasik ML) |
| 2 · LLM'in içi | Tokenizer, dikkat (attention), eğitim, ince ayar | rasbt/LLMs-from-scratch (kitabın resmî kodu) | karpathy/minbpe ([02](../02-bilim-temelleri/README.md)), d2l-ai/d2l-en (derin öğrenme kitabı) |
| 3 · Yol haritası | Hangi konuyu hangi sırayla çalışayım? | mlabonne/llm-course | rohitg00/ai-engineering-from-scratch, ed-donner/llm_engineering, DataTalksClub/llm-zoomcamp |
| 4 · Ajanlar | Araç kullanan, plan yapan sistemler | microsoft/ai-agents-for-beginners | datawhalechina/hello-agents (Çince), bojieli/ai-agent-book |
| 5 · Uygulama örnekleri | Gerçek proje kodu görmek | Shubhamsaboo/awesome-llm-apps | Arindam200/awesome-ai-apps |
| 6 · Mimari | Bir YZ uygulamasının katmanları | a16z-infra/llm-app-stack | [00-dusunce-sistemi/baglantilar.md](../../00-dusunce-sistemi/baglantilar.md) |
| 7 · Takip | Yeni araç ve makale keşfi | steven2358/awesome-generative-ai, dipakkr/awesome-ai-engineering | WangRongsheng/awesome-LLM-resources, BradyFU/Awesome-Multimodal-Large-Language-Models |

## Kurallar

- **Bir kursu bitirmeden araç kurmaya geçme.** Temel kavram eksikse araçlar sihir gibi görünür ve hatayı ayıklayamazsın. [Yorum]
- **Derleme listeler (awesome) keşif içindir, güven için değil.** Listede olmak sınandığı anlamına gelmez. Bkz. [güven merdiveni](../../00-dusunce-sistemi/guven-ve-risk.md).
- **Kurs tarihine bak.** 2023 öncesi LLM içerikleri model adları ve fiyatlar konusunda eskimiş olabilir. Kavramlar genelde geçerlidir.
- **Kodu çalıştırarak oku.** `kod/` klasöründeki not defterlerini (notebook) kopyalayıp kendi ortamında çalıştır. Arşivdeki kopya değişmeden kalsın.

## Diğer dallarla bağlantı

- Bir kavramın kaynağını görmek istersen: [02 Bilim temelleri](../02-bilim-temelleri/README.md).
- Prompt yazmayı öğreneceksen: [09 Prompt ve bağlam](../09-prompt-baglam/README.md). Anthropic ve OpenAI'nin resmî kursları ile cookbook'ları orada.
- Öğrendiğin bir tekniği gerçek işe dönüştürmek için: [00 karar ağacı](../../00-dusunce-sistemi/README.md).

## Kaynaklar

- Raschka, S. (2024). *Build a Large Language Model (From Scratch).* Manning. Kodu: rasbt/LLMs-from-scratch.
- Zhang, A., Lipton, Z. C., Li, M. ve Smola, A. J. *Dive into Deep Learning.* Cambridge University Press (2023). Kodu: d2l-ai/d2l-en.
- Microsoft "for Beginners" müfredatları: github.com/microsoft (repo README'leri) [Genel Bilgi]

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [microsoft/generative-ai-for-beginners](./microsoft__generative-ai-for-beginners/KART.md) | Önerilir | kurs | C | belge | MIT | 124.233 | 21 Lessons, Get Started Building with Generative AI  |
| ★ | [rasbt/LLMs-from-scratch](./rasbt__LLMs-from-scratch/KART.md) | Önerilir | kurs | C | tam | NOASSERTION | 109.055 | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step |
| ★ | [mlabonne/llm-course](./mlabonne__llm-course/KART.md) | Önerilir | kurs | C | tam | Apache-2.0 | 85.234 | Course to get into Large Language Models (LLMs) with roadmaps and Colab notebooks. |
| ★ | [microsoft/ai-agents-for-beginners](./microsoft__ai-agents-for-beginners/KART.md) | Önerilir | kurs | C | belge | MIT | 80.979 | 18 Lessons to Get Started Building AI Agents |
|  | [Snailclimb/JavaGuide](./Snailclimb__JavaGuide/KART.md) | Kullanılabilir | kurs | C | tam | Apache-2.0 | 159.680 | Java 面试 & 后端通用面试指南，覆盖计算机基础、数据库、分布式、高并发、系统设计与 AI 应用开发 |
|  | [Shubhamsaboo/awesome-llm-apps](./Shubhamsaboo__awesome-llm-apps/KART.md) | Kullanılabilir | liste | C | belge | Apache-2.0 | 145.716 | 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source. |
|  | [microsoft/ML-For-Beginners](./microsoft__ML-For-Beginners/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 92.488 | 12 weeks, 26 lessons, 52 quizzes, classic Machine Learning for all |
|  | [datawhalechina/hello-agents](./datawhalechina__hello-agents/KART.md) | Kullanılabilir | kurs | C | belge | NOASSERTION | 87.953 | 📚 《从零开始构建智能体》——从零开始的智能体原理与实践教程 |
| ⚠ | [Developer-Y/cs-video-courses](./Developer-Y__cs-video-courses/KART.md) | Dikkatli | liste | C | submodul | yok | 84.992 | List of Computer Science courses with video lectures. |
|  | [d2l-ai/d2l-zh](./d2l-ai__d2l-zh/KART.md) | Eskimiş | kurs | C | belge | Apache-2.0 | 82.736 | 《动手学深度学习》：面向中文读者、能运行、可讨论。中英文版被70多个国家的500多所大学用于教学。 |
|  | [rohitg00/ai-engineering-from-scratch](./rohitg00__ai-engineering-from-scratch/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 80.130 | Learn AI Engineering! Learn it. Build it. Ship it for others. |
|  | [binhnguyennus/awesome-scalability](./binhnguyennus__awesome-scalability/KART.md) | Kullanılabilir | liste | C | tam | MIT | 76.041 | The Patterns of Scalable, Reliable, and Performant Large-Scale Systems |
|  | [microsoft/AI-For-Beginners](./microsoft__AI-For-Beginners/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 71.263 | 12 Weeks, 24 Lessons, AI for All! |
|  | [HKUDS/DeepTutor](./HKUDS__DeepTutor/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 62.780 | DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/. |
|  | [bojieli/ai-agent-book](./bojieli__ai-agent-book/KART.md) | Kullanılabilir | kurs | C | belge | Apache-2.0 | 59.941 | 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码 |
|  | [d2l-ai/d2l-en](./d2l-ai__d2l-en/KART.md) | Eskimiş | kurs | C | belge | NOASSERTION | 30.116 | Interactive deep learning book with multi-framework code, math, and discussions. Adopted at 500 universities f |
| ⚠ | [AiHubCN/Awesome-Chinese-LLM](./AiHubCN__Awesome-Chinese-LLM/KART.md) | Dikkatli | liste | C | submodul | yok | 22.781 | 整理开源的中文大语言模型，以规模较小、可私有化部署、训练成本较低的模型为主，包括底座模型，垂直领域微调及应用，数据集与教程等。 |
|  | [dipakkr/awesome-ai-engineering](./dipakkr__awesome-ai-engineering/KART.md) | Kullanılabilir | liste | C | tam | MIT | 22.639 | 🚀 A curated collection of AI engineering resources, roadmaps, tools, and projects covering LLMs, RAG, AI Agent |
| ⚠ | [BradyFU/Awesome-Multimodal-Large-Language-Models](./BradyFU__Awesome-Multimodal-Large-Language-Models/KART.md) | Dikkatli | liste | C | submodul | yok | 18.097 | :sparkles::sparkles:Latest Advances on Multimodal Large Language Models |
|  | [Arindam200/awesome-ai-apps](./Arindam200__awesome-ai-apps/KART.md) | Kullanılabilir | liste | C | belge | MIT | 17.125 | A collection of projects showcasing RAG, agents, workflows, and other AI use cases |
|  | [steven2358/awesome-generative-ai](./steven2358__awesome-generative-ai/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 12.866 | A curated list of modern Generative Artificial Intelligence projects and services |
|  | [WangRongsheng/awesome-LLM-resources](./WangRongsheng__awesome-LLM-resources/KART.md) | Kullanılabilir | liste | C | tam | Apache-2.0 | 9.105 | 🧑‍🚀 全世界最好的LLM资料总结（多模态生成、Agent、辅助编程、AI审稿、数据处理、模型训练、模型推理、o1 模型、MCP、小语言模型、视觉语言模型） / Summary of the world's best L |
|  | [WenyuChiou/awesome-agentic-ai-zh](./WenyuChiou__awesome-agentic-ai-zh/KART.md) | Kullanılabilir | liste | C | tam | MIT | 8.886 | A trilingual (繁中 / English / 简中) learning roadmap for agentic AI: from LLM basics to multi-agent systems, with |
|  | [ed-donner/llm_engineering](./ed-donner__llm_engineering/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 8.061 | Repo to accompany my mastering LLM engineering course |
| ⚠ | [DataTalksClub/llm-zoomcamp](./DataTalksClub__llm-zoomcamp/KART.md) | Dikkatli | kurs | C | submodul | yok | 7.751 | LLM Zoomcamp - a free online course about real-life applications of LLMs. In 10 weeks you will learn how to bu |
|  | [hijkzzz/Awesome-LLM-Strawberry](./hijkzzz__Awesome-LLM-Strawberry/KART.md) | Kullanılabilir | liste | C | tam | Apache-2.0 | 6.899 | A collection of LLM papers, blogs, and projects, with a focus on OpenAI o1 🍓 and reasoning techniques. |
|  | [ikaijua/Awesome-AITools](./ikaijua__Awesome-AITools/KART.md) | Kullanılabilir | liste | C | tam | CC-BY-4.0 | 6.385 | This repo collects awesome AI tools. Welcome everyone to recommend more awesome AI tools together! |
| ⚠ | [Tongji-KGLLM/RAG-Survey](./Tongji-KGLLM__RAG-Survey/KART.md) | Eskimiş | liste | C | submodul | yok | 2.138 |  |
| ⚠ | [a16z-infra/llm-app-stack](./a16z-infra__llm-app-stack/KART.md) | Eskimiş | liste | C | submodul | yok | 1.320 |  |

<!-- REPOLAR:SON -->
