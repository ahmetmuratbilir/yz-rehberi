# 06 · RAG ve veri

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** İki durumda bu dala gelirsin:
- Modelin **senin belgelerine dayanarak** cevap vermesini istiyorsan. Buna RAG (retrieval-augmented generation) denir.
- Web'den, PDF'ten ya da görüntüden veri toplaman gerekiyorsa.

## RAG hattı (sırayla)

```text
topla  →  metne çevir  →  böl + göm + indeksle  →  ara + cevapla  →  ölç
scrapy     PaddleOCR        llama_index              llama_index      promptfoo / deepeval (10)
```

| Adım | Önerilen (★) | Alternatifler | Not |
|---|---|---|---|
| Web'den toplama | scrapy/scrapy (kurallı, büyük ölçek), firecrawl/firecrawl (LLM'e hazır markdown) | unclecode/crawl4ai | robots.txt'e ve site şartlarına uy. Hız sınırı koy |
| Gündem ve sosyal kaynak | mvanhorn/last30days-skill | Panniantong/Agent-Reach (karantina) | Sosyal medya kaynaktır, kanıt değildir |
| Derin araştırma ajanı | LearningCircuit/local-deep-research | — | Bulduğu her kaynağı aç ve kontrol et |
| PDF ve görüntüden metin | PaddlePaddle/PaddleOCR | tesseract-ocr/tesseract (klasik, hafif) | Türkçe karakterleri örnek bir sayfada test et |
| Böl, göm, indeksle, sorgula | run-llama/llama_index | — | Parça boyutu ve örtüşme ayarı sonuç kalitesini en çok etkileyen ayardır [Genel Bilgi] |
| Hazır RAG platformu | infiniflow/ragflow | Tencent/WeKnora, MODSetter/SurfSense (çevrimdışı, gizli belgeler) | Kendi kodunu yazmadan kurum içi kullanım için |
| Görüntü tabanlı RAG | StarTrail-org/PixelRAG | — | Yeni bir makale (2026); erken aşama |
| Büyük veri entegrasyonu | apache/seatunnel | — | Veri ambarı ölçeği |
| Finans ve gündem verisi | openbq-org/OpenBB, koala73/worldmonitor | — | Yatırım tavsiyesi değildir |

## RAG'i öğrenmek

- NirDiamant/RAG_Techniques: onlarca tekniğin not defteri. Örnekler: yeniden sıralama, sorgu genişletme, hiyerarşik indeks.
- datawhalechina/all-in-rag (Çince).
- Tongji-KGLLM/RAG-Survey: Gao ve ark. (2023) derlemesinin reposu.

## Kurallar

- **Önce aramayı ölç, sonra cevabı.** Doğru parça getirilmiyorsa model ne kadar iyi olursa olsun cevap yanlış olur. Test setinde iki ayrı ölçü tut: getirme doğruluğu ve cevap sadakati.
- **Parça sayısını sınırla, en ilgiliyi başa koy.** Lost in the Middle bulgusu (Liu ve ark., 2024): uzun bağlamın ortasındaki bilgi daha az kullanılır.
- **"Bilmiyorum" demeyi zorunlu kıl.** Belgede yoksa söylesin: [rehber Şablon 1](../../rehber/verimli-kullanim.md).
- **Kişisel ve gizli veri:** Toplanan veride kişisel bilgi varsa KVKK ve GDPR yükümlülüklerini düşün. Gizli belgeler için yerel model kullan ([05](../05-llm-altyapi/README.md)).

## Kaynaklar

- Lewis, P. ve ark. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS*.
- Gao, Y. ve ark. (2023). Retrieval-Augmented Generation for Large Language Models: A Survey. arXiv:2312.10997.
- Liu, N. F. ve ark. (2024). Lost in the Middle. *TACL*.

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [firecrawl/firecrawl](./firecrawl__firecrawl/KART.md) | Önerilir | platform | B | tam | AGPL-3.0 | 210.044 | Knowledge infrastructure to make your agents smarter. Search, scrape and access 550+ data providers through on |
| ★ | [PaddlePaddle/PaddleOCR](./PaddlePaddle__PaddleOCR/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 93.218 | Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that brid |
| ★ | [scrapy/scrapy](./scrapy__scrapy/KART.md) | Önerilir | kutuphane | B | tam | BSD-3-Clause | 65.625 | Scrapy, a fast high-level web crawling & scraping framework for Python. |
| ★ | [run-llama/llama_index](./run-llama__llama_index/KART.md) | Önerilir | kutuphane | B | belge | MIT | 53.010 | LlamaIndex is the document processing platform for AI |
| ⚠ | [Panniantong/Agent-Reach](./Panniantong__Agent-Reach/KART.md) | Karantina | arac | C | submodul | MIT | 114.738 | Give your AI agent eyes to see the entire internet. Read & search Twitter, Reddit, YouTube, GitHub, Bilibili,  |
| ⚠ | [D4Vinci/Scrapling](./D4Vinci__Scrapling/KART.md) | Karantina | kutuphane | C | submodul | BSD-3-Clause | 105.792 | 🕷️ The BEST Web Scraping framework that handles everything from a single request to a full-scale crawl! Don't  |
|  | [infiniflow/ragflow](./infiniflow__ragflow/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 94.713 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infr |
|  | [koala73/worldmonitor](./koala73__worldmonitor/KART.md) | Kullanılabilir | platform | B | belge | AGPL-3.0 | 91.193 | Real-time global intelligence dashboard. AI-powered news aggregation, geopolitical monitoring, and infrastruct |
|  | [unclecode/crawl4ai](./unclecode__crawl4ai/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 87.909 | Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free API key, 1,000  |
|  | [tesseract-ocr/tesseract](./tesseract-ocr__tesseract/KART.md) | Kullanılabilir | arac | B | tam | Apache-2.0 | 77.663 | Tesseract Open Source OCR Engine (main repository) |
|  | [openbq-org/OpenBB](./openbq-org__OpenBB/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 75.741 | Open Data Platform for analysts, quants and AI agents. |
|  | [mvanhorn/last30days-skill](./mvanhorn__last30days-skill/KART.md) | Dikkatli | skill | B | tam | MIT | 75.110 | AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthes |
|  | [Tencent/WeKnora](./Tencent__WeKnora/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 38.220 | Open-source LLM knowledge platform: turn raw documents into a queryable RAG, an autonomous reasoning agent, an |
|  | [NirDiamant/RAG_Techniques](./NirDiamant__RAG_Techniques/KART.md) | Kullanılabilir | kurs | C | tam | NOASSERTION | 30.542 | This repository showcases various advanced techniques for Retrieval-Augmented Generation (RAG) systems. Each t |
|  | [MODSetter/SurfSense](./MODSetter__SurfSense/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 16.956 | Air-gapped, private AI for confidential documents. Open-source NotebookLM alternative that runs on your comput |
| ⚠ | [datawhalechina/all-in-rag](./datawhalechina__all-in-rag/KART.md) | Dikkatli | kurs | C | submodul | yok | 13.350 | 🔍大模型应用开发实战一：RAG 技术全栈指南，在线阅读地址：https://datawhalechina.github.io/all-in-rag/ |
|  | [StarTrail-org/PixelRAG](./StarTrail-org__PixelRAG/KART.md) | Kullanılabilir | makale | C | belge | Apache-2.0 | 10.977 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginning of scalable pixel-native search. link: |
|  | [apache/seatunnel](./apache__seatunnel/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 9.835 | SeaTunnel is a multimodal, high-performance, distributed, massive data integration tool. |
|  | [LearningCircuit/local-deep-research](./LearningCircuit__local-deep-research/KART.md) | Kullanılabilir | platform | B | belge | MIT | 9.654 |  ~95% on SimpleQA (e.g. Qwen3.6-27B on a 3090). Supports all local and cloud LLMs (llama.cpp, Ollama, Google,  |

<!-- REPOLAR:SON -->
