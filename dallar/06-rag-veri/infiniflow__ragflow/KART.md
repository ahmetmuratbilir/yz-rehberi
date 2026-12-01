# infiniflow/ragflow

> RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/infiniflow/ragflow |
| Dal | [06-rag-veri](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `bb7b3c28888c21e1610678d3d7b8c2094265a644` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 94.713 (26 Kasım 2026) |
| Dil | Go |
| Upstream boyutu | 194.8 MB |
| Son push | 2026-11-25 |
| Konular | agent-harness, agent-native-database, agentic-ai, agentic-retrieval, agentic-search, ai, ai-agents, context-engine, context-engineering, context-management, harness-engineering, knowledge-compilation, rag, retrieval-augmented-generation, retrieval-harness, search-harness |
| Kopya | 150 dosya, 1.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses cutting-edge RAG with Agent capabilities to create a superior context layer for LLMs. It off

## Hangi işte kullanılır?

- [06.1 · Belgelerimle konuşan bir asistan (RAG)](../../06-rag-veri/GOREVLER.md#k06-1)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- Deep document understanding-based knowledge extraction from unstructured data with complicated
- Finds "needle in a data haystack" of literally unlimited tokens.
- Intelligent and explainable.
- Plenty of template options to choose from.
- Compile content at the document and dataset levels into structured knowledge artifacts.
- Use compilation templates to generate Wikis, Graphs, Trees, PageIndex, Mind Maps, Timelines, and Skills for different knowledge organization and reuse needs.
- Configure compilation models and processing rules, and view, update, and regenerate knowledge artifacts.
- Perform multi-step retrieval for complex questions: the model analyzes the question and, when needed, breaks it down, retrieves knowledge, and verifies evidence.
- Gather more complete context through multiple rounds of retrieval and reasoning to help generate well-grounded answers.
- Choose Low, Medium, High, or Ultra thinking modes to control retrieval and reasoning depth according to question complexity.
- Visualization of text chunking to allow human intervention.
- Quick view of the key references and traceable citations to support grounded answers.
- Supports Word documents, PowerPoint presentations, Excel spreadsheets, TXT files, images, PDFs, scanned copies, structured data, web pages, and more.
- Streamlined RAG orchestration catered to both personal and large businesses.
- Configurable LLMs as well as embedding models.
- Multiple recall paired with fused re-ranking.
- Intuitive APIs for seamless integration with business.

## README başlıkları (içerik haritası)

  - 💡 What is RAGFlow?
  - 🎮 Get Started
  - 🔥 Latest Updates
  - 🌟 Key Features
    - 🍭 "Quality in, quality out"
    - 🍱 Template-based chunking
    - 🧩 Knowledge Compilation
    - 🧠 Agentic Retrieval
    - 🍔 Compatibility with heterogeneous data sources
    - 🛀 Automated and effortless RAG workflow
  - 🔎 System Architecture
  - 🏠 Local Deployment
    - 🐳 Docker Deployment
      - 📝 Docker Deployment Prerequisites
      - 🚀 Start up the server
      - ⚙️ Docker Configuration and Adjustment
    - 🔨 Launch from Source
      - 📝 Source Build Prerequisites
  - 📚 Documentation
  - 📜 Roadmap
  - 🏄 Community
  - 🙌 Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/infiniflow__ragflow/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile infiniflow/ragflow`
