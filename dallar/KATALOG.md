# Repo kataloğu

224 repo · otomatik üretildi (2026-12-23) · kaynak: `repolar.json`

★ çekirdek (önce buna bak) · ⚠ riskli ya da lisanssız (yalnızca bağlantı) · Halka: A global, B projeye kurulur, C raf · Arşiv: tam = kodun tamamı, belge = yalnızca belgeler, submodul = yalnızca bağlantı · Durum: [seçim kuralı](../00-dusunce-sistemi/guven-ve-risk.md#durum)

## Ölçülen repolar

Kaynak: `olcumler/repo-olcum.json`. Ölçüm Durum'u yalnızca düşürür.

| Repo | Durum | Ölçüm |
|---|---|---|
| [rtk-ai/rtk](03-yz-ile-yazilim/rtk-ai__rtk/KART.md) | Dikkatli | (sentetik) 2026-12-16: git status/log/diff ve pytest çıktısında %25–78 kısalma, bilgi kaybı yok; rtk log aynı türden 3 hata satırını birleştirip 3 hata kodundan 2'sini kaybetti (2 koşuda da) |
| [PaddlePaddle/PaddleOCR](06-rag-veri/PaddlePaddle__PaddleOCR/KART.md) | Önerilir | (sentetik) 2026-12-16: Türkçe (lang=tr, PP-OCRv6) 12 görüntüde karakter hatası %1,8–2,1; hatalar ı/i, Ğ ve büyük İ'de. Görüntüyü kendisi okuyan ana model %0 aldı; PaddleOCR gizli belge ya da yüzlerce sayfa için yedek |
| [openai/whisper](08-tasarim-medya/openai__whisper/KART.md) | Önerilir | (sentetik) 2026-12-16: ölçülmedi (torch ~1 GB, disk yetmedi). Aynı ağırlıkların CTranslate2 sürümü faster-whisper small, 10 sentetik Türkçe seste kelime hatası %8,6–16,6 ile kart 08.3'ün geçici şampiyonu |
| [ultralytics/ultralytics](08-tasarim-medya/ultralytics__ultralytics/KART.md) | Kullanılabilir | 2026-12-15: MOT17 eğitim videolarında (MOTChallenge, Dendorfer vd. 2020, motchallenge.net; yalnızca sayılar) en iyi dedektör YOLO11s 1280 px. Yüksek kamerada 640 px'ten 1280 px'e çıkmak MOTA'yı 0,24'ten 0,45'e taşıdı. Lisansı temiz RF-DETR (Apache-2.0) göz hizasında başa baş, yüksek kamerada çöktü (0,16) |
| [roboflow/trackers](08-tasarim-medya/roboflow__trackers/KART.md) | Kullanılabilir | 2026-12-15: MOT17 eğitim videolarında (MOTChallenge, Dendorfer vd. 2020, motchallenge.net; yalnızca sayılar) ultralytics'in AGPL izleyicisiyle aynı düzeyde (yolo11n: MOTA 0,517 / 0,522). Aynı dedektörle 9 karşılaştırmada ByteTrack MOTA'da 8'ini, OC-SORT kimlik sürekliliğinde (IDF1) 5'ini kazandı ve 7'sinde daha az kimlik değişimi yaptı |

## [01 · Öğrenme](01-ogrenme/README.md) · 29 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [microsoft/generative-ai-for-beginners](./01-ogrenme/microsoft__generative-ai-for-beginners/KART.md) | Önerilir | kurs | C | belge | MIT | 124.233 | 21 Lessons, Get Started Building with Generative AI  |
| ★ | [rasbt/LLMs-from-scratch](./01-ogrenme/rasbt__LLMs-from-scratch/KART.md) | Önerilir | kurs | C | tam | NOASSERTION | 109.055 | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step |
| ★ | [mlabonne/llm-course](./01-ogrenme/mlabonne__llm-course/KART.md) | Önerilir | kurs | C | tam | Apache-2.0 | 85.234 | Course to get into Large Language Models (LLMs) with roadmaps and Colab notebooks. |
| ★ | [microsoft/ai-agents-for-beginners](./01-ogrenme/microsoft__ai-agents-for-beginners/KART.md) | Önerilir | kurs | C | belge | MIT | 80.979 | 18 Lessons to Get Started Building AI Agents |
|  | [Snailclimb/JavaGuide](./01-ogrenme/Snailclimb__JavaGuide/KART.md) | Kullanılabilir | kurs | C | tam | Apache-2.0 | 159.680 | Java 面试 & 后端通用面试指南，覆盖计算机基础、数据库、分布式、高并发、系统设计与 AI 应用开发 |
|  | [Shubhamsaboo/awesome-llm-apps](./01-ogrenme/Shubhamsaboo__awesome-llm-apps/KART.md) | Kullanılabilir | liste | C | belge | Apache-2.0 | 145.716 | 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source. |
|  | [microsoft/ML-For-Beginners](./01-ogrenme/microsoft__ML-For-Beginners/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 92.488 | 12 weeks, 26 lessons, 52 quizzes, classic Machine Learning for all |
|  | [datawhalechina/hello-agents](./01-ogrenme/datawhalechina__hello-agents/KART.md) | Kullanılabilir | kurs | C | belge | NOASSERTION | 87.953 | 📚 《从零开始构建智能体》——从零开始的智能体原理与实践教程 |
| ⚠ | [Developer-Y/cs-video-courses](./01-ogrenme/Developer-Y__cs-video-courses/KART.md) | Dikkatli | liste | C | submodul | yok | 84.992 | List of Computer Science courses with video lectures. |
|  | [d2l-ai/d2l-zh](./01-ogrenme/d2l-ai__d2l-zh/KART.md) | Eskimiş | kurs | C | belge | Apache-2.0 | 82.736 | 《动手学深度学习》：面向中文读者、能运行、可讨论。中英文版被70多个国家的500多所大学用于教学。 |
|  | [rohitg00/ai-engineering-from-scratch](./01-ogrenme/rohitg00__ai-engineering-from-scratch/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 80.130 | Learn AI Engineering! Learn it. Build it. Ship it for others. |
|  | [binhnguyennus/awesome-scalability](./01-ogrenme/binhnguyennus__awesome-scalability/KART.md) | Kullanılabilir | liste | C | tam | MIT | 76.041 | The Patterns of Scalable, Reliable, and Performant Large-Scale Systems |
|  | [microsoft/AI-For-Beginners](./01-ogrenme/microsoft__AI-For-Beginners/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 71.263 | 12 Weeks, 24 Lessons, AI for All! |
|  | [HKUDS/DeepTutor](./01-ogrenme/HKUDS__DeepTutor/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 62.780 | DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/. |
|  | [bojieli/ai-agent-book](./01-ogrenme/bojieli__ai-agent-book/KART.md) | Kullanılabilir | kurs | C | belge | Apache-2.0 | 59.941 | 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码 |
|  | [d2l-ai/d2l-en](./01-ogrenme/d2l-ai__d2l-en/KART.md) | Eskimiş | kurs | C | belge | NOASSERTION | 30.116 | Interactive deep learning book with multi-framework code, math, and discussions. Adopted at 500 universities f |
| ⚠ | [AiHubCN/Awesome-Chinese-LLM](./01-ogrenme/AiHubCN__Awesome-Chinese-LLM/KART.md) | Dikkatli | liste | C | submodul | yok | 22.781 | 整理开源的中文大语言模型，以规模较小、可私有化部署、训练成本较低的模型为主，包括底座模型，垂直领域微调及应用，数据集与教程等。 |
|  | [dipakkr/awesome-ai-engineering](./01-ogrenme/dipakkr__awesome-ai-engineering/KART.md) | Kullanılabilir | liste | C | tam | MIT | 22.639 | 🚀 A curated collection of AI engineering resources, roadmaps, tools, and projects covering LLMs, RAG, AI Agent |
| ⚠ | [BradyFU/Awesome-Multimodal-Large-Language-Models](./01-ogrenme/BradyFU__Awesome-Multimodal-Large-Language-Models/KART.md) | Dikkatli | liste | C | submodul | yok | 18.097 | :sparkles::sparkles:Latest Advances on Multimodal Large Language Models |
|  | [Arindam200/awesome-ai-apps](./01-ogrenme/Arindam200__awesome-ai-apps/KART.md) | Kullanılabilir | liste | C | belge | MIT | 17.125 | A collection of projects showcasing RAG, agents, workflows, and other AI use cases |
|  | [steven2358/awesome-generative-ai](./01-ogrenme/steven2358__awesome-generative-ai/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 12.866 | A curated list of modern Generative Artificial Intelligence projects and services |
|  | [WangRongsheng/awesome-LLM-resources](./01-ogrenme/WangRongsheng__awesome-LLM-resources/KART.md) | Kullanılabilir | liste | C | tam | Apache-2.0 | 9.105 | 🧑‍🚀 全世界最好的LLM资料总结（多模态生成、Agent、辅助编程、AI审稿、数据处理、模型训练、模型推理、o1 模型、MCP、小语言模型、视觉语言模型） / Summary of the world's best L |
|  | [WenyuChiou/awesome-agentic-ai-zh](./01-ogrenme/WenyuChiou__awesome-agentic-ai-zh/KART.md) | Kullanılabilir | liste | C | tam | MIT | 8.886 | A trilingual (繁中 / English / 简中) learning roadmap for agentic AI: from LLM basics to multi-agent systems, with |
|  | [ed-donner/llm_engineering](./01-ogrenme/ed-donner__llm_engineering/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 8.061 | Repo to accompany my mastering LLM engineering course |
| ⚠ | [DataTalksClub/llm-zoomcamp](./01-ogrenme/DataTalksClub__llm-zoomcamp/KART.md) | Dikkatli | kurs | C | submodul | yok | 7.751 | LLM Zoomcamp - a free online course about real-life applications of LLMs. In 10 weeks you will learn how to bu |
|  | [hijkzzz/Awesome-LLM-Strawberry](./01-ogrenme/hijkzzz__Awesome-LLM-Strawberry/KART.md) | Kullanılabilir | liste | C | tam | Apache-2.0 | 6.899 | A collection of LLM papers, blogs, and projects, with a focus on OpenAI o1 🍓 and reasoning techniques. |
|  | [ikaijua/Awesome-AITools](./01-ogrenme/ikaijua__Awesome-AITools/KART.md) | Kullanılabilir | liste | C | tam | CC-BY-4.0 | 6.385 | This repo collects awesome AI tools. Welcome everyone to recommend more awesome AI tools together! |
| ⚠ | [Tongji-KGLLM/RAG-Survey](./01-ogrenme/Tongji-KGLLM__RAG-Survey/KART.md) | Eskimiş | liste | C | submodul | yok | 2.138 |  |
| ⚠ | [a16z-infra/llm-app-stack](./01-ogrenme/a16z-infra__llm-app-stack/KART.md) | Eskimiş | liste | C | submodul | yok | 1.320 |  |

## [02 · Bilim temelleri](02-bilim-temelleri/README.md) · 19 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [pytorch/pytorch](./02-bilim-temelleri/pytorch__pytorch/KART.md) | Önerilir | kutuphane | B | belge | NOASSERTION | 105.761 | Tensors and Dynamic neural networks in Python with strong GPU acceleration |
| ★ | [openai/tiktoken](./02-bilim-temelleri/openai__tiktoken/KART.md) | Önerilir | kutuphane | B | tam | MIT | 19.725 | tiktoken is a fast BPE tokeniser for use with OpenAI's models. |
| ★ | [karpathy/minbpe](./02-bilim-temelleri/karpathy__minbpe/KART.md) | Eskimiş | kutuphane | B | tam | MIT | 11.085 | Minimal, clean code for the Byte Pair Encoding (BPE) algorithm commonly used in LLM tokenization. |
|  | [tensorflow/tensorflow](./02-bilim-temelleri/tensorflow__tensorflow/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 201.832 | An Open Source Machine Learning Framework for Everyone |
|  | [scikit-learn/scikit-learn](./02-bilim-temelleri/scikit-learn__scikit-learn/KART.md) | Kullanılabilir | kutuphane | B | tam | BSD-3-Clause | 68.334 | scikit-learn: machine learning in Python |
|  | [labmlai/annotated_deep_learning_paper_implementations](./02-bilim-temelleri/labmlai__annotated_deep_learning_paper_implementations/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 67.796 | 🧑‍🏫 60+ Implementations/tutorials of deep learning papers with side-by-side notes 📝; including transformers (o |
|  | [keras-team/keras](./02-bilim-temelleri/keras-team__keras/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 64.452 | Deep Learning for humans |
|  | [google-research/bert](./02-bilim-temelleri/google-research__bert/KART.md) | Eskimiş | makale | C | tam | Apache-2.0 | 40.019 | TensorFlow code and pre-trained models for BERT |
|  | [microsoft/unilm](./02-bilim-temelleri/microsoft__unilm/KART.md) | Kullanılabilir | makale | C | belge | MIT | 22.252 | Large-scale Self-supervised Pre-training Across Tasks, Languages, and Modalities |
|  | [Physical-Intelligence/openpi](./02-bilim-temelleri/Physical-Intelligence__openpi/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 14.766 |  |
|  | [microsoft/LoRA](./02-bilim-temelleri/microsoft__LoRA/KART.md) | Kullanılabilir | makale | C | tam | MIT | 13.941 | Code for loralib, an implementation of "LoRA: Low-Rank Adaptation of Large Language Models" |
|  | [google/sentencepiece](./02-bilim-temelleri/google__sentencepiece/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.182 | Unsupervised text tokenizer for Neural Network-based text generation. |
|  | [artidoro/qlora](./02-bilim-temelleri/artidoro__qlora/KART.md) | Kullanılabilir | makale | C | belge | MIT | 11.073 | QLoRA: Efficient Finetuning of Quantized LLMs |
|  | [yzhao062/pyod](./02-bilim-temelleri/yzhao062__pyod/KART.md) | Kullanılabilir | kutuphane | B | tam | BSD-2-Clause | 10.101 | A Python library for anomaly detection across tabular, time series, graph, text, image, and audio data. 60+ de |
|  | [princeton-nlp/tree-of-thought-llm](./02-bilim-temelleri/princeton-nlp__tree-of-thought-llm/KART.md) | Kullanılabilir | makale | C | tam | MIT | 6.088 | [NeurIPS 2023] Tree of Thoughts: Deliberate Problem Solving with Large Language Models |
|  | [ysymyth/ReAct](./02-bilim-temelleri/ysymyth__ReAct/KART.md) | Kullanılabilir | makale | C | tam | MIT | 4.295 | [ICLR 2023] ReAct: Synergizing Reasoning and Acting in Language Models |
|  | [facebookresearch/MobileLLM](./02-bilim-temelleri/facebookresearch__MobileLLM/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 1.472 | MobileLLM Optimizing Sub-billion Parameter Language Models for On-Device Use Cases. In ICML 2024. |
| ⚠ | [kojima-takeshi188/zero_shot_cot](./02-bilim-temelleri/kojima-takeshi188__zero_shot_cot/KART.md) | Dikkatli | makale | C | submodul | yok | 447 | Prod Env |
|  | [nelson-liu/lost-in-the-middle](./02-bilim-temelleri/nelson-liu__lost-in-the-middle/KART.md) | Kullanılabilir | makale | C | tam | MIT | 405 | Code and data for "Lost in the Middle: How Language Models Use Long Contexts" |

## [03 · YZ ile yazılım geliştirme](03-yz-ile-yazilim/README.md) · 26 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [obra/superpowers](./03-yz-ile-yazilim/obra__superpowers/KART.md) | Önerilir | skill | B | tam | MIT | 326.619 | An agentic skills framework & software development methodology that works. |
| ★ | [Graphify-Labs/graphify](./03-yz-ile-yazilim/Graphify-Labs__graphify/KART.md) | Önerilir | skill | B | tam | Apache-2.0 | 153.390 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphif |
| ★ | [rtk-ai/rtk](./03-yz-ile-yazilim/rtk-ai__rtk/KART.md) | Dikkatli | arac | B | tam | Apache-2.0 | 87.848 | CLI proxy that reduces LLM token consumption by 60-90% on common dev commands. Single Rust binary, zero depend |
| ★ | [colbymchenry/codegraph](./03-yz-ile-yazilim/colbymchenry__codegraph/KART.md) | Önerilir | skill | B | belge | MIT | 78.708 | Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode |
| ★ | [upstash/context7](./03-yz-ile-yazilim/upstash__context7/KART.md) | Önerilir | skill | B | belge | MIT | 65.471 | Context7 Platform -- Up-to-date docs for AI agents |
| ★ | [jarrodwatts/claude-hud](./03-yz-ile-yazilim/jarrodwatts__claude-hud/KART.md) | Önerilir | skill | A | tam | MIT | 29.302 | A Claude Code plugin that shows what's happening - context usage, active tools, running agents, and todo progr |
|  | [affaan-m/ECC](./03-yz-ile-yazilim/affaan-m__ECC/KART.md) | Dikkatli | skill | B | belge | MIT | 310.737 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first dev |
|  | [deepseek-ai/deepseek-harness](./03-yz-ile-yazilim/deepseek-ai__deepseek-harness/KART.md) | Kullanılabilir | arac | B | belge | MIT | 287.075 | DeepSeek Harness: Everything is a Plugin. |
| ⚠ | [multica-ai/andrej-karpathy-skills](./03-yz-ile-yazilim/multica-ai__andrej-karpathy-skills/KART.md) | Dikkatli | skill | B | submodul | yok | 235.717 | A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM co |
|  | [DietrichGebert/ponytail](./03-yz-ile-yazilim/DietrichGebert__ponytail/KART.md) | Dikkatli | skill | B | tam | MIT | 198.736 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
|  | [farion1231/cc-switch](./03-yz-ile-yazilim/farion1231__cc-switch/KART.md) | Kullanılabilir | arac | B | belge | MIT | 157.164 | A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness and more. Only |
|  | [garrytan/gstack](./03-yz-ile-yazilim/garrytan__gstack/KART.md) | Dikkatli | skill | B | belge | MIT | 142.669 | Use Garry Tan's exact Claude Code setup: 23 opinionated tools that serve as CEO, Designer, Eng Manager, Releas |
| ⚠ | [stablyai/orca](./03-yz-ile-yazilim/stablyai__orca/KART.md) | Karantina | arac | C | submodul | MIT | 138.028 | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available o |
|  | [JuliusBrussee/caveman](./03-yz-ile-yazilim/JuliusBrussee__caveman/KART.md) | Dikkatli | skill | B | tam | Apache-2.0 | 122.867 | why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller to |
|  | [addyosmani/agent-skills](./03-yz-ile-yazilim/addyosmani__agent-skills/KART.md) | Kullanılabilir | skill | B | tam | MIT | 120.435 | Production-grade engineering skills for AI coding agents. |
|  | [thedotmack/claude-mem](./03-yz-ile-yazilim/thedotmack__claude-mem/KART.md) | Dikkatli | skill | B | belge | Apache-2.0 | 119.777 | Persistent Context Across Sessions for Every Agent –  Captures everything your agent does during sessions, com |
|  | [google-gemini/gemini-cli](./03-yz-ile-yazilim/google-gemini__gemini-cli/KART.md) | Kullanılabilir | arac | B | belge | Apache-2.0 | 109.123 | An open-source AI agent that brings the power of Gemini directly into your terminal. |
|  | [tt-a1i/archify](./03-yz-ile-yazilim/tt-a1i__archify/KART.md) | Kullanılabilir | skill | B | belge | Apache-2.0 | 99.922 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architectur |
|  | [punkpeye/awesome-mcp-servers](./03-yz-ile-yazilim/punkpeye__awesome-mcp-servers/KART.md) | Kullanılabilir | liste | C | tam | MIT | 98.510 | A collection of MCP servers. |
|  | [headroomlabs-ai/headroom](./03-yz-ile-yazilim/headroomlabs-ai__headroom/KART.md) | Önerilir | arac | B | belge | Apache-2.0 | 80.868 | Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agen |
|  | [hesreallyhim/awesome-claude-code](./03-yz-ile-yazilim/hesreallyhim__awesome-claude-code/KART.md) | Kullanılabilir | liste | C | tam | NOASSERTION | 58.812 | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undispute |
|  | [github/awesome-copilot](./03-yz-ile-yazilim/github__awesome-copilot/KART.md) | Kullanılabilir | liste | C | belge | MIT | 41.566 | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Cop |
|  | [codewhale-hq/Codewhale](./03-yz-ile-yazilim/codewhale-hq__Codewhale/KART.md) | Kullanılabilir | arac | B | belge | MIT | 41.210 | Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS |
|  | [alchaincyf/nuwa-skill](./03-yz-ile-yazilim/alchaincyf__nuwa-skill/KART.md) | Kullanılabilir | skill | B | tam | MIT | 39.029 | 你想蒸馏的下一个员工，何必是同事。蒸馏任何人的思维方式——心智模型、决策启发式、表达DNA。Distill how anyone thinks. |
| ⚠ | [composio-community/awesome-codex-skills](./03-yz-ile-yazilim/composio-community__awesome-codex-skills/KART.md) | Dikkatli | liste | C | submodul | yok | 17.434 | A curated list of practical Codex skills for automating workflows across the Codex CLI and API. |
|  | [heilcheng/awesome-agent-skills](./03-yz-ile-yazilim/heilcheng__awesome-agent-skills/KART.md) | Kullanılabilir | liste | C | tam | MIT | 6.434 | Tutorials, Guides and Agent Skills Directories |

## [04 · Ajan ve otomasyon](04-ajan-otomasyon/README.md) · 17 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [n8n-io/n8n](./04-ajan-otomasyon/n8n-io__n8n/KART.md) | Önerilir | platform | B | belge | NOASSERTION | 212.149 | Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code,  |
| ★ | [browser-use/browser-use](./04-ajan-otomasyon/browser-use__browser-use/KART.md) | Önerilir | kutuphane | B | tam | MIT | 122.077 | Open-source Python library for AI browser agents, plus Browser Use Cloud: stealth browsers and a hosted agent  |
| ★ | [langchain-ai/langgraph](./04-ajan-otomasyon/langchain-ai__langgraph/KART.md) | Önerilir | kutuphane | B | tam | MIT | 45.421 | Build resilient agents. |
|  | [NousResearch/hermes-agent](./04-ajan-otomasyon/NousResearch__hermes-agent/KART.md) | Kullanılabilir | platform | B | belge | MIT | 266.129 | The agent that grows with you |
|  | [Significant-Gravitas/AutoGPT](./04-ajan-otomasyon/Significant-Gravitas__AutoGPT/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 188.197 | AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the too |
|  | [langgenius/dify](./04-ajan-otomasyon/langgenius__dify/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 161.909 | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. De |
|  | [langflow-ai/langflow](./04-ajan-otomasyon/langflow-ai__langflow/KART.md) | Kullanılabilir | platform | B | belge | MIT | 156.950 | Langflow is a powerful tool for building and deploying AI-powered agents and workflows. |
|  | [langchain-ai/langchain](./04-ajan-otomasyon/langchain-ai__langchain/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 149.998 | The agent engineering platform. |
|  | [TauricResearch/TradingAgents](./04-ajan-otomasyon/TauricResearch__TradingAgents/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 123.775 | TradingAgents: Towards Agentic Finance Research |
|  | [paperclipai/paperclip](./04-ajan-otomasyon/paperclipai__paperclip/KART.md) | Kullanılabilir | platform | B | belge | MIT | 117.057 | The open-source app everyone uses to manage agents at work |
|  | [mem0ai/mem0](./04-ajan-otomasyon/mem0ai__mem0/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 69.477 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists.  |
|  | [HKUDS/nanobot](./04-ajan-otomasyon/HKUDS__nanobot/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 50.331 | Your lightweight open-source personal agent. |
|  | [bytedance/UI-TARS-desktop](./04-ajan-otomasyon/bytedance__UI-TARS-desktop/KART.md) | Eskimiş | platform | B | belge | Apache-2.0 | 39.597 | The Open-Source Multimodal AI Agent Stack: Connecting Cutting-Edge AI Models and Agent Infra |
|  | [screenpipe/screenpipe](./04-ajan-otomasyon/screenpipe__screenpipe/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 22.549 | YC (S26) / Screenpipe finds the work worth automating / Continuously record computer work locally, discover re |
|  | [kyrolabs/awesome-langchain](./04-ajan-otomasyon/kyrolabs__awesome-langchain/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 9.603 | 😎 Awesome list of tools and projects with the awesome LangChain framework |
|  | [open-multi-agent/open-multi-agent](./04-ajan-otomasyon/open-multi-agent__open-multi-agent/KART.md) | Kullanılabilir | kutuphane | B | tam | MIT | 7.080 | Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, approve it, au |
|  | [Q00/ouroboros](./04-ajan-otomasyon/Q00__ouroboros/KART.md) | Kullanılabilir | platform | B | belge | MIT | 6.387 | Agent OS: the agent gets smarter on its own. We just hold the line: Interview-gated, staged evaluation, budget |

## [05 · LLM altyapısı](05-llm-altyapi/README.md) · 33 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [ollama/ollama](./05-llm-altyapi/ollama__ollama/KART.md) | Önerilir | arac | B | belge | MIT | 188.140 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. |
| ★ | [huggingface/transformers](./05-llm-altyapi/huggingface__transformers/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 169.333 | 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, a |
| ★ | [ggml-org/llama.cpp](./05-llm-altyapi/ggml-org__llama.cpp/KART.md) | Önerilir | arac | B | belge | MIT | 136.285 | LLM inference in C/C++ |
| ★ | [unslothai/unsloth](./05-llm-altyapi/unslothai__unsloth/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 80.253 | Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, G |
| ★ | [langfuse/langfuse](./05-llm-altyapi/langfuse__langfuse/KART.md) | Önerilir | platform | B | belge | NOASSERTION | 37.851 | 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, bu |
| ★ | [lm-sys/RouteLLM](./05-llm-altyapi/lm-sys__RouteLLM/KART.md) | Eskimiş | kutuphane | B | tam | Apache-2.0 | 5.739 | A framework for serving and evaluating LLM routers - save LLM costs without compromising quality |
|  | [open-webui/open-webui](./05-llm-altyapi/open-webui__open-webui/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 159.572 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
|  | [hiyouga/LlamaFactory](./05-llm-altyapi/hiyouga__LlamaFactory/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 76.284 | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) |
|  | [Mintplex-Labs/anything-llm](./05-llm-altyapi/Mintplex-Labs__anything-llm/KART.md) | Kullanılabilir | platform | B | tam | MIT | 68.648 | Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful local-first agent  |
| ⚠ | [tashfeenahmed/freellmapi](./05-llm-altyapi/tashfeenahmed__freellmapi/KART.md) | Karantina | platform | C | submodul | MIT | 58.375 | 10.1 billion tokens per month. 87 free LLM providers. 1,313 free model endpoints. All behind one /v1 endpoint, |
|  | [mudler/LocalAI](./05-llm-altyapi/mudler__LocalAI/KART.md) | Kullanılabilir | platform | B | belge | MIT | 50.546 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, voice, image, video - on any hardware. No  |
|  | [lyogavin/airllm](./05-llm-altyapi/lyogavin__airllm/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 43.428 | AirLLM 2.8T LLM inference with single 4GB GPU |
|  | [mlflow/mlflow](./05-llm-altyapi/mlflow__mlflow/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 28.971 | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to  |
|  | [mozilla-ai/llamafile](./05-llm-altyapi/mozilla-ai__llamafile/KART.md) | Kullanılabilir | arac | B | tam | NOASSERTION | 26.723 | Distribute and run LLMs with a single file. |
|  | [comet-ml/opik](./05-llm-altyapi/comet-ml__opik/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 23.516 | Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive trac |
|  | [huggingface/peft](./05-llm-altyapi/huggingface__peft/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 21.920 | 🤗 PEFT: State-of-the-art Parameter-Efficient Fine-Tuning. |
|  | [jina-ai/serve](./05-llm-altyapi/jina-ai__serve/KART.md) | Eskimiş | kutuphane | B | belge | Apache-2.0 | 21.851 | ☁️ Build multimodal AI applications with cloud-native stack |
|  | [modelscope/ms-swift](./05-llm-altyapi/modelscope__ms-swift/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 16.172 | Use PEFT or Full-parameter to CPT/SFT/DPO/GRPO 600+ LLMs (Qwen3.8, DeepSeek-V4, GLM-5.1, InternLM3, Llama4, .. |
|  | [ConardLi/easy-dataset](./05-llm-altyapi/ConardLi__easy-dataset/KART.md) | Kullanılabilir | platform | B | tam | NOASSERTION | 15.142 | A powerful tool for creating datasets for LLM fine-tuning 、RAG and Eval |
|  | [mnfst/awesome-free-llm-apis](./05-llm-altyapi/mnfst__awesome-free-llm-apis/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 14.196 | List of Permanent Free LLM API  (API Keys) |
|  | [axolotl-ai-cloud/axolotl](./05-llm-altyapi/axolotl-ai-cloud__axolotl/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.751 | Go ahead and axolotl questions |
|  | [openvinotoolkit/openvino](./05-llm-altyapi/openvinotoolkit__openvino/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 12.652 | OpenVINO™ is an open source toolkit for optimizing and deploying AI inference |
|  | [bentoml/OpenLLM](./05-llm-altyapi/bentoml__OpenLLM/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.618 | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. |
|  | [Arize-ai/phoenix](./05-llm-altyapi/Arize-ai__phoenix/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 12.426 | AI Observability & Evaluation |
|  | [ludwig-ai/ludwig](./05-llm-altyapi/ludwig-ai__ludwig/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 11.792 | Low-code framework for building custom LLMs, neural networks, and other AI models |
|  | [mistralai/mistral-inference](./05-llm-altyapi/mistralai__mistral-inference/KART.md) | Eskimiş | kutuphane | B | tam | Apache-2.0 | 10.819 | Official inference library for Mistral models |
|  | [MakazhanAlpamys/Soup](./05-llm-altyapi/MakazhanAlpamys__Soup/KART.md) | Kullanılabilir | arac | B | belge | Apache-2.0 | 10.784 | Fine-tune LLMs from one YAML. Layer streaming trains an 8B model on a 4 GB laptop GPU. |
|  | [RunanywhereAI/runanywhere-sdks](./05-llm-altyapi/RunanywhereAI__runanywhere-sdks/KART.md) | Kullanılabilir | kutuphane | B | belge | NOASSERTION | 10.354 | Production ready toolkit to run AI locally |
|  | [oumi-ai/oumi](./05-llm-altyapi/oumi-ai__oumi/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 9.442 | Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! |
|  | [Helicone/helicone](./05-llm-altyapi/Helicone__helicone/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 6.293 | 🧊 Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓 |
|  | [maziyarpanahi/openmed](./05-llm-altyapi/maziyarpanahi__openmed/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 5.848 | Local-first healthcare AI: clinical NER and HIPAA PII de-identification on hardware you control. 2,200+ medica |
|  | [Kiln-AI/Kiln](./05-llm-altyapi/Kiln-AI__Kiln/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 5.297 | Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, |
|  | [h2oai/h2o-llmstudio](./05-llm-altyapi/h2oai__h2o-llmstudio/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 5.200 | H2O LLM Studio - a framework and no-code GUI for fine-tuning LLMs. Documentation: https://docs.h2o.ai/h2o-llms |

## [06 · RAG ve veri](06-rag-veri/README.md) · 19 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [firecrawl/firecrawl](./06-rag-veri/firecrawl__firecrawl/KART.md) | Önerilir | platform | B | tam | AGPL-3.0 | 210.044 | Knowledge infrastructure to make your agents smarter. Search, scrape and access 550+ data providers through on |
| ★ | [PaddlePaddle/PaddleOCR](./06-rag-veri/PaddlePaddle__PaddleOCR/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 93.218 | Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that brid |
| ★ | [scrapy/scrapy](./06-rag-veri/scrapy__scrapy/KART.md) | Önerilir | kutuphane | B | tam | BSD-3-Clause | 65.625 | Scrapy, a fast high-level web crawling & scraping framework for Python. |
| ★ | [run-llama/llama_index](./06-rag-veri/run-llama__llama_index/KART.md) | Önerilir | kutuphane | B | belge | MIT | 53.010 | LlamaIndex is the document processing platform for AI |
| ⚠ | [Panniantong/Agent-Reach](./06-rag-veri/Panniantong__Agent-Reach/KART.md) | Karantina | arac | C | submodul | MIT | 114.738 | Give your AI agent eyes to see the entire internet. Read & search Twitter, Reddit, YouTube, GitHub, Bilibili,  |
| ⚠ | [D4Vinci/Scrapling](./06-rag-veri/D4Vinci__Scrapling/KART.md) | Karantina | kutuphane | C | submodul | BSD-3-Clause | 105.792 | 🕷️ The BEST Web Scraping framework that handles everything from a single request to a full-scale crawl! Don't  |
|  | [infiniflow/ragflow](./06-rag-veri/infiniflow__ragflow/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 94.713 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infr |
|  | [koala73/worldmonitor](./06-rag-veri/koala73__worldmonitor/KART.md) | Kullanılabilir | platform | B | belge | AGPL-3.0 | 91.193 | Real-time global intelligence dashboard. AI-powered news aggregation, geopolitical monitoring, and infrastruct |
|  | [unclecode/crawl4ai](./06-rag-veri/unclecode__crawl4ai/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 87.909 | Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free API key, 1,000  |
|  | [tesseract-ocr/tesseract](./06-rag-veri/tesseract-ocr__tesseract/KART.md) | Kullanılabilir | arac | B | tam | Apache-2.0 | 77.663 | Tesseract Open Source OCR Engine (main repository) |
|  | [openbq-org/OpenBB](./06-rag-veri/openbq-org__OpenBB/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 75.741 | Open Data Platform for analysts, quants and AI agents. |
|  | [mvanhorn/last30days-skill](./06-rag-veri/mvanhorn__last30days-skill/KART.md) | Dikkatli | skill | B | tam | MIT | 75.110 | AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthes |
|  | [Tencent/WeKnora](./06-rag-veri/Tencent__WeKnora/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 38.220 | Open-source LLM knowledge platform: turn raw documents into a queryable RAG, an autonomous reasoning agent, an |
|  | [NirDiamant/RAG_Techniques](./06-rag-veri/NirDiamant__RAG_Techniques/KART.md) | Kullanılabilir | kurs | C | tam | NOASSERTION | 30.542 | This repository showcases various advanced techniques for Retrieval-Augmented Generation (RAG) systems. Each t |
|  | [MODSetter/SurfSense](./06-rag-veri/MODSetter__SurfSense/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 16.956 | Air-gapped, private AI for confidential documents. Open-source NotebookLM alternative that runs on your comput |
| ⚠ | [datawhalechina/all-in-rag](./06-rag-veri/datawhalechina__all-in-rag/KART.md) | Dikkatli | kurs | C | submodul | yok | 13.350 | 🔍大模型应用开发实战一：RAG 技术全栈指南，在线阅读地址：https://datawhalechina.github.io/all-in-rag/ |
|  | [StarTrail-org/PixelRAG](./06-rag-veri/StarTrail-org__PixelRAG/KART.md) | Kullanılabilir | makale | C | belge | Apache-2.0 | 10.977 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginning of scalable pixel-native search. link: |
|  | [apache/seatunnel](./06-rag-veri/apache__seatunnel/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 9.835 | SeaTunnel is a multimodal, high-performance, distributed, massive data integration tool. |
|  | [LearningCircuit/local-deep-research](./06-rag-veri/LearningCircuit__local-deep-research/KART.md) | Kullanılabilir | platform | B | belge | MIT | 9.654 |  ~95% on SimpleQA (e.g. Qwen3.6-27B on a 3090). Supports all local and cloud LLMs (llama.cpp, Ollama, Google,  |

## [07 · Web, SEO ve pazarlama](07-web-seo-pazarlama/README.md) · 5 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [coreyhaines31/marketingskills](./07-web-seo-pazarlama/coreyhaines31__marketingskills/KART.md) | Dikkatli | skill | B | tam | MIT | 62.652 | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| ★ | [AgriciDaniel/claude-seo](./07-web-seo-pazarlama/AgriciDaniel__claude-seo/KART.md) | Dikkatli | skill | B | tam | MIT | 32.426 | Universal SEO skill for Claude Code. 26 sub-skills + 19 sub-agents covering technical SEO, E-E-A-T, schema, GE |
|  | [blader/humanizer](./07-web-seo-pazarlama/blader__humanizer/KART.md) | Kullanılabilir | skill | B | tam | MIT | 73.592 | Agent skill that removes signs of AI-generated writing from text |
|  | [zubair-trabzada/geo-seo-claude](./07-web-seo-pazarlama/zubair-trabzada__geo-seo-claude/KART.md) | Dikkatli | skill | B | tam | MIT | 11.859 | GEO-first SEO skill for Claude Code. Comprehensive AI search optimization for any website — citability scoring |
|  | [AienTech/dossier](./07-web-seo-pazarlama/AienTech__dossier/KART.md) | Kullanılabilir | skill | B | tam | AGPL-3.0 | 5.504 | A self-hosted job search and resume builder app that writes tailored resumes and cover letters from your profi |

## [08 · Tasarım ve medya](08-tasarim-medya/README.md) · 40 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [Comfy-Org/ComfyUI](./08-tasarim-medya/Comfy-Org__ComfyUI/KART.md) | Önerilir | platform | B | tam | GPL-3.0 | 148.619 | The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest l |
| ★ | [pbakaus/impeccable](./08-tasarim-medya/pbakaus__impeccable/KART.md) | Önerilir | skill | B | belge | Apache-2.0 | 116.898 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, cat |
| ★ | [openai/whisper](./08-tasarim-medya/openai__whisper/KART.md) | Önerilir | makale | C | tam | MIT | 113.538 | Robust Speech Recognition via Large-Scale Weak Supervision |
| ★ | [Nutlope/hallmark](./08-tasarim-medya/Nutlope__hallmark/KART.md) | Önerilir | skill | B | belge | MIT | 61.101 | Anti-AI-slop design skill for Claude Code, Cursor, and Codex. |
| ★ | [huggingface/diffusers](./08-tasarim-medya/huggingface__diffusers/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 34.976 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and audio generation in PyTorch. |
|  | [AUTOMATIC1111/stable-diffusion-webui](./08-tasarim-medya/AUTOMATIC1111__stable-diffusion-webui/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 165.390 | Stable Diffusion web UI |
|  | [nextlevelbuilder/ui-ux-pro-max-skill](./08-tasarim-medya/nextlevelbuilder__ui-ux-pro-max-skill/KART.md) | Dikkatli | skill | B | tam | MIT | 154.213 | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. |
|  | [harry0703/MoneyPrinterTurbo](./08-tasarim-medya/harry0703__MoneyPrinterTurbo/KART.md) | Kullanılabilir | platform | B | tam | MIT | 145.709 | 利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频。Generate HD short videos from a topic or keyword with an automated AI workf |
|  | [shadcn-ui/ui](./08-tasarim-medya/shadcn-ui__ui/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 129.094 | Composable, accessible components with thoughtful defaults. Build your own component library with code you can |
|  | [Leonxlnx/taste-skill](./08-tasarim-medya/Leonxlnx__taste-skill/KART.md) | Dikkatli | skill | B | belge | MIT | 121.567 | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of gen |
|  | [ruvnet/RuView](./08-tasarim-medya/ruvnet__RuView/KART.md) | Kullanılabilir | platform | B | belge | MIT | 105.196 | π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence |
|  | [opencv/opencv](./08-tasarim-medya/opencv__opencv/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 91.733 | Open Source Computer Vision Library |
|  | [OpenMontageInc/OpenMontage](./08-tasarim-medya/OpenMontageInc__OpenMontage/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 83.344 | World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent sk |
|  | [CompVis/stable-diffusion](./08-tasarim-medya/CompVis__stable-diffusion/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 73.610 | A latent text-to-image diffusion model |
|  | [ultralytics/ultralytics](./08-tasarim-medya/ultralytics__ultralytics/KART.md) | Kullanılabilir | kutuphane | B | tam | AGPL-3.0 | 63.751 | Ultralytics YOLO27, YOLO26, YOLO11, YOLOv8 — object detection, instance segmentation, semantic segmentation, i |
| ⚠ | [CorentinJ/Real-Time-Voice-Cloning](./08-tasarim-medya/CorentinJ__Real-Time-Voice-Cloning/KART.md) | Karantina | makale | C | submodul | NOASSERTION | 60.253 | Clone a voice in 5 seconds to generate arbitrary speech in real-time |
| ⚠ | [Anil-matcha/Open-Generative-AI](./08-tasarim-medya/Anil-matcha__Open-Generative-AI/KART.md) | Karantina | platform | C | submodul | MIT | 36.309 | Uncensored AI Image & Video Generator — Free AI image & video generation studio with 800+ models (Flux, Midjou |
|  | [freestylefly/awesome-gpt-image-2](./08-tasarim-medya/freestylefly__awesome-gpt-image-2/KART.md) | Kullanılabilir | liste | C | belge | MIT | 36.136 | Prompt as Code / GPT Image 2 / 2.5 提示词与案例库，530+ 个案例、20+ 套工业级模板与可复用 Skills，新增 2.5 同提示词对比专区，附完整提示词与生成记录，持续更新。 |
|  | [ahujasid/mcp-for-blender](./08-tasarim-medya/ahujasid__mcp-for-blender/KART.md) | Kullanılabilir | skill | B | tam | MIT | 35.797 | Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the official Blender F |
|  | [openai/CLIP](./08-tasarim-medya/openai__CLIP/KART.md) | Kullanılabilir | makale | C | tam | MIT | 34.660 | CLIP (Contrastive Language-Image Pretraining),  Predict the most relevant text snippet given an image |
|  | [lllyasviel/ControlNet](./08-tasarim-medya/lllyasviel__ControlNet/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 34.160 | Let us control diffusion models! |
| ⚠ | [hypit-ai/hypit](./08-tasarim-medya/hypit-ai__hypit/KART.md) | Karantina | platform | C | submodul | NOASSERTION | 31.513 | Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-r |
|  | [invoke-ai/InvokeAI](./08-tasarim-medya/invoke-ai__InvokeAI/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 29.161 | Invoke is a leading creative engine that uses image and video generation models to empower professionals, arti |
|  | [Stability-AI/generative-models](./08-tasarim-medya/Stability-AI__generative-models/KART.md) | Kullanılabilir | makale | C | tam | MIT | 27.345 | Generative Models by Stability AI |
|  | [haotian-liu/LLaVA](./08-tasarim-medya/haotian-liu__LLaVA/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 25.091 | [NeurIPS'23 Oral] Visual Instruction Tuning (LLaVA) built towards GPT-4V level capabilities and beyond. |
|  | [QwenAudio/CosyVoice](./08-tasarim-medya/QwenAudio__CosyVoice/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 24.507 | Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. |
|  | [Sanster/IOPaint](./08-tasarim-medya/Sanster__IOPaint/KART.md) | Eskimiş | platform | B | tam | Apache-2.0 | 23.282 | Image inpainting tool powered by SOTA AI Model. Remove any unwanted object, defect, people from your pictures  |
|  | [deepseek-ai/Janus](./08-tasarim-medya/deepseek-ai__Janus/KART.md) | Kullanılabilir | makale | C | tam | MIT | 17.778 | Janus-Series: Unified Multimodal Understanding and Generation Models |
|  | [camenduru/stable-diffusion-webui-colab](./08-tasarim-medya/camenduru__stable-diffusion-webui-colab/KART.md) | Kullanılabilir | kurs | C | tam | Unlicense | 15.880 | stable diffusion webui colab |
|  | [mlfoundations/open_clip](./08-tasarim-medya/mlfoundations__open_clip/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 14.288 | An open source implementation of CLIP. |
|  | [divamgupta/diffusionbee-stable-diffusion-ui](./08-tasarim-medya/divamgupta__diffusionbee-stable-diffusion-ui/KART.md) | Eskimiş | platform | B | tam | AGPL-3.0 | 13.594 | Diffusion Bee is the easiest way to run Stable Diffusion locally on your M1 Mac. Comes with a one-click instal |
|  | [rerun-io/rerun](./08-tasarim-medya/rerun-io__rerun/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 11.867 | Visualize, query, and stream to train on multimodal robotics data. |
| ⚠ | [hua1995116/awesome-ai-painting](./08-tasarim-medya/hua1995116__awesome-ai-painting/KART.md) | Eskimiş | liste | C | submodul | yok | 11.769 | AI绘画资料合集（包含国内外可使用平台、使用教程、参数教程、部署教程、业界新闻等等） Stable diffusion、AnimateDiff、Stable Cascade 、Stable SDXL Turbo |
|  | [Acly/krita-ai-diffusion](./08-tasarim-medya/Acly__krita-ai-diffusion/KART.md) | Kullanılabilir | platform | B | tam | GPL-3.0 | 10.953 | Streamlined interface for generating images with AI in Krita. Inpaint and outpaint with optional text prompt,  |
|  | [Baiyuetribe/paper2gui](./08-tasarim-medya/Baiyuetribe__paper2gui/KART.md) | Eskimiş | liste | C | tam | MIT | 10.692 | Convert AI papers to GUI，Make it easy and convenient for everyone to use artificial intelligence technology。让每 |
|  | [LykosAI/StabilityMatrix](./08-tasarim-medya/LykosAI__StabilityMatrix/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 9.080 | Multi-Platform Package Manager for Stable Diffusion |
|  | [cloneofsimo/lora](./08-tasarim-medya/cloneofsimo__lora/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 7.555 | Using Low-rank adaptation to quickly fine-tune diffusion models. |
|  | [dograh-hq/dograh](./08-tasarim-medya/dograh-hq__dograh/KART.md) | Kullanılabilir | platform | B | belge | BSD-2-Clause | 6.271 | Open source voice AI platform. Self-hosted alternative to Vapi and Retell. On Prem, BYOK across  Speech to Spe |
|  | [roboflow/trackers](./08-tasarim-medya/roboflow__trackers/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 4.043 | Trackers gives you clean, modular re-implementations of leading multi-object tracking algorithms released unde |
|  | [rinongal/textual_inversion](./08-tasarim-medya/rinongal__textual_inversion/KART.md) | Kullanılabilir | makale | C | tam | MIT | 3.054 |  |

## [09 · Prompt ve bağlam](09-prompt-baglam/README.md) · 16 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [dair-ai/Prompt-Engineering-Guide](./09-prompt-baglam/dair-ai__Prompt-Engineering-Guide/KART.md) | Önerilir | kurs | C | belge | MIT | 80.373 | 🐙 Guides, papers, lessons, notebooks and resources for prompt engineering, context engineering, RAG, and AI Ag |
| ★ | [openai/openai-cookbook](./09-prompt-baglam/openai__openai-cookbook/KART.md) | Önerilir | kurs | C | belge | MIT | 77.503 | Examples and guides for using the OpenAI API |
| ★ | [anthropics/claude-cookbooks](./09-prompt-baglam/anthropics__claude-cookbooks/KART.md) | Önerilir | kurs | C | belge | MIT | 55.233 | A collection of notebooks/recipes showcasing some fun and effective ways of using Claude. |
| ★ | [stanfordnlp/dspy](./09-prompt-baglam/stanfordnlp__dspy/KART.md) | Önerilir | kutuphane | B | tam | MIT | 39.236 | DSPy: The framework for programming—not prompting—language models |
| ★ | [microsoft/LLMLingua](./09-prompt-baglam/microsoft__LLMLingua/KART.md) | Önerilir | kutuphane | B | tam | MIT | 6.861 | [EMNLP'23, ACL'24] To speed up LLMs' inference and enhance LLM's perceive of key information, compress the pro |
|  | [f/prompts.chat](./09-prompt-baglam/f__prompts.chat/KART.md) | Kullanılabilir | prompt | C | belge | NOASSERTION | 178.530 | f.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free and open source  |
| ⚠ | [asgeirtj/system_prompts_leaks](./09-prompt-baglam/asgeirtj__system_prompts_leaks/KART.md) | Karantina | prompt | C | submodul | CC0-1.0 | 72.655 | Leaked system prompts of ChatGPT, Claude, Gemini and more. The hidden system prompt of every popular chatbot,  |
|  | [Imbad0202/academic-research-skills](./09-prompt-baglam/Imbad0202__academic-research-skills/KART.md) | Kullanılabilir | skill | B | tam | NOASSERTION | 58.558 | Academic Research Skills for Claude Code: research → write → review → revise → finalize |
| ⚠ | [elder-plinius/CL4R1T4S](./09-prompt-baglam/elder-plinius__CL4R1T4S/KART.md) | Karantina | prompt | C | submodul | AGPL-3.0 | 53.829 | LEAKED SYSTEM PROMPTS FOR CHATGPT, CLAUDE, GEMINI, GROK, PERPLEXITY, CURSOR, LOVABLE, REPLIT, AND MORE! - AI S |
|  | [linshenkx/prompt-optimizer](./09-prompt-baglam/linshenkx__prompt-optimizer/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 42.501 | An AI prompt optimizer for writing better prompts and getting better AI results. |
| ⚠ | [anthropics/prompt-eng-interactive-tutorial](./09-prompt-baglam/anthropics__prompt-eng-interactive-tutorial/KART.md) | Dikkatli | kurs | C | submodul | yok | 39.779 | Anthropic's Interactive Prompt Engineering Tutorial |
|  | [anthropics/courses](./09-prompt-baglam/anthropics__courses/KART.md) | Eskimiş | kurs | C | belge | NOASSERTION | 23.199 | Anthropic's educational courses |
|  | [google-gemini/cookbook](./09-prompt-baglam/google-gemini__cookbook/KART.md) | Kullanılabilir | kurs | C | tam | Apache-2.0 | 17.984 | Examples and guides for using the Gemini API |
|  | [ai-boost/awesome-prompts](./09-prompt-baglam/ai-boost__awesome-prompts/KART.md) | Kullanılabilir | prompt | C | tam | GPL-3.0 | 9.322 | Curated prompts, frameworks and papers for LLMs and agents, with an engineering bias. Prompt engineering, cont |
|  | [gepa-ai/gepa](./09-prompt-baglam/gepa-ai__gepa/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 7.581 | Optimize prompts, code, and more with AI-powered Reflective Optimization |
|  | [microsoft/promptbase](./09-prompt-baglam/microsoft__promptbase/KART.md) | Kullanılabilir | makale | C | tam | MIT | 5.779 | All things prompt engineering |

## [10 · Güvenlik ve değerlendirme](10-guvenlik-degerlendirme/README.md) · 20 repo

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [promptfoo/promptfoo](./10-guvenlik-degerlendirme/promptfoo__promptfoo/KART.md) | Önerilir | arac | B | belge | MIT | 27.688 | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance |
| ★ | [confident-ai/deepeval](./10-guvenlik-degerlendirme/confident-ai__deepeval/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 19.667 | The LLM Evaluation Framework |
| ★ | [NVIDIA/garak](./10-guvenlik-degerlendirme/NVIDIA__garak/KART.md) | Önerilir | arac | B | tam | Apache-2.0 | 10.184 | the LLM vulnerability scanner |
| ★ | [OWASP/www-project-top-10-for-large-language-model-applications](./10-guvenlik-degerlendirme/OWASP__www-project-top-10-for-large-language-model-applications/KART.md) | Önerilir | olcut | C | tam | NOASSERTION | 1.513 | OWASP Top 10 for Large Language Model Apps (Part of the GenAI Security Project) |
| ⚠ | [morluto/rea](./10-guvenlik-degerlendirme/morluto__rea/KART.md) | Karantina | platform | C | submodul | MIT | 478.487 | Reverse engineer anything with agents, from app behavior down to native binaries. |
| ⚠ | [usestrix/strix](./10-guvenlik-degerlendirme/usestrix__strix/KART.md) | Karantina | arac | C | submodul | Apache-2.0 | 77.602 | Open-source AI penetration testing tool to find and fix your app’s vulnerabilities. |
|  | [ifixai-ai/iFixAi](./10-guvenlik-degerlendirme/ifixai-ai__iFixAi/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 47.347 | Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial question in th |
|  | [openai/evals](./10-guvenlik-degerlendirme/openai__evals/KART.md) | Kullanılabilir | kutuphane | B | tam | NOASSERTION | 19.805 | Evals is a framework for evaluating LLMs and LLM systems, and an open-source registry of benchmarks. |
|  | [Tencent/AI-Infra-Guard](./10-guvenlik-degerlendirme/Tencent__AI-Infra-Guard/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 7.747 | A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra sc |
|  | [fr0gger/Awesome-GPT-Agents](./10-guvenlik-degerlendirme/fr0gger__Awesome-GPT-Agents/KART.md) | Eskimiş | liste | C | tam | Apache-2.0 | 6.608 | A curated list of GPT agents for cybersecurity |
| ⚠ | [jeinlee1991/chinese-llm-benchmark](./10-guvenlik-degerlendirme/jeinlee1991__chinese-llm-benchmark/KART.md) | Dikkatli | olcut | C | submodul | yok | 6.529 | 非线智能 NoneLinear - ReLE评测：中文AI大模型能力评测（持续更新）：目前已囊括374个大模型，覆盖chatgpt、gpt-5.4、谷歌gemini-3.1-pro、Claude-4.6、文心ERNIE- |
|  | [Giskard-AI/giskard-oss](./10-guvenlik-degerlendirme/Giskard-AI__giskard-oss/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 5.972 | 🐢 Open-Source Evaluation & Testing library for LLM Agents |
|  | [vectara/hallucination-leaderboard](./10-guvenlik-degerlendirme/vectara__hallucination-leaderboard/KART.md) | Kullanılabilir | olcut | C | tam | Apache-2.0 | 3.331 | Leaderboard Comparing LLM Performance at Producing Hallucinations when Summarizing Short Documents |
|  | [google-deepmind/synthid-text](./10-guvenlik-degerlendirme/google-deepmind__synthid-text/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 1.259 |  |
|  | [sylinrl/TruthfulQA](./10-guvenlik-degerlendirme/sylinrl__TruthfulQA/KART.md) | Kullanılabilir | olcut | C | tam | Apache-2.0 | 959 | TruthfulQA: Measuring How Models Imitate Human Falsehoods |
|  | [jwkirchenbauer/lm-watermarking](./10-guvenlik-degerlendirme/jwkirchenbauer__lm-watermarking/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 711 |  |
|  | [potsawee/selfcheckgpt](./10-guvenlik-degerlendirme/potsawee__selfcheckgpt/KART.md) | Kullanılabilir | makale | C | tam | MIT | 636 | SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models |
|  | [contentauth/c2pa-rs](./10-guvenlik-degerlendirme/contentauth__c2pa-rs/KART.md) | Kullanılabilir | kutuphane | B | belge | NOASSERTION | 455 | Rust SDK for the core C2PA (Coalition for Content Provenance and Authenticity) specification |
|  | [jlko/semantic_uncertainty](./10-guvenlik-degerlendirme/jlko__semantic_uncertainty/KART.md) | Kullanılabilir | makale | C | tam | BSD-3-Clause-Clear | 431 | Codebase for reproducing the experiments of the semantic uncertainty paper (short-phrase and sentence-length e |
|  | [RUCAIBox/POPE](./10-guvenlik-degerlendirme/RUCAIBox__POPE/KART.md) | Kullanılabilir | olcut | C | tam | MIT | 269 | The official GitHub page for ''Evaluating Object Hallucination in Large Vision-Language Models'' |
