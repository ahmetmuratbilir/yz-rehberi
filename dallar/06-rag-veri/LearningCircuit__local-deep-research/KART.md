# LearningCircuit/local-deep-research

>  ~95% on SimpleQA (e.g. Qwen3.6-27B on a 3090). Supports all local and cloud LLMs (llama.cpp, Ollama, Google, ...). 10+ search engines - arXiv, PubMed, your private documents. Everything Local & Encrypted.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/LearningCircuit/local-deep-research |
| Dal | [06-rag-veri](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `424dfcdb21f6c4ef46aa5b649f259a193521140b` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 9.654 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 137.1 MB |
| Son push | 2026-11-26 |
| Konular | academia, anthropic, arxiv, brave, deep-research, encryption, home-automation, homeserver, local, local-deep-research, local-llm, mistral, ollama, openai, pubmed, research, research-tool, retrieval-augmented-generation, searxng, self-hosted |
| Kopya | 162 dosya, 2.0 MB; 183 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

AI-powered research assistant for deep, agentic research

## Hangi işte kullanılır?

- [06.4 · Bir konuyu kaynaklı derin araştırmak](../../06-rag-veri/GOREVLER.md#k06-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**⚡ Quick Start**

```bash
# Step 1: Pull and run Ollama
docker run -d -p 11434:11434 --name ollama ollama/ollama
docker exec ollama ollama pull gpt-oss:20b

# Step 2: Pull and run SearXNG for optimal search results
docker run -d -p 8080:8080 --name searxng searxng/searxng

# Step 3: Pull and run Local Deep Research
# (the URL line pins SearXNG's address AND marks it operator-approved —
#  private/localhost engine URLs are otherwise blocked by default since
#  v1.10.3. The URL becomes read-only in the web UI; docs/SearXNG-Setup.md
#  lists the alternatives, e.g. an origin allowlist.)
# ... (kısaltıldı; tamamı README'de)
```

**⚡ Quick Start**

```bash
curl -O https://raw.githubusercontent.com/LearningCircuit/local-deep-research/main/docker-compose.yml && docker compose up -d
```

**⚡ Quick Start**

```bash
curl -O https://raw.githubusercontent.com/LearningCircuit/local-deep-research/main/docker-compose.yml && \
curl -O https://raw.githubusercontent.com/LearningCircuit/local-deep-research/main/docker-compose.gpu.override.yml && \
docker compose -f docker-compose.yml -f docker-compose.gpu.override.yml up -d
```

## Özellikler (README'den otomatik)

- Quick Summary - Get answers in 30 seconds to 3 minutes with citations
- Detailed Research - Comprehensive analysis with structured findings
- Report Generation - Professional reports with sections and table of contents
- Document Analysis - Search your private documents with AI
- LangChain Integration - Use any vector store as a search engine
- REST API - Authenticated HTTP access with per-user databases
- Benchmarking - Test and optimize your configuration
- Analytics Dashboard - Track costs, performance, and usage metrics
- Journal Quality System - Automatic journal reputation scoring with 212K+ indexed sources, predatory detection, and quality dashboard. Powered by OpenAlex (CC0), DOAJ (CC0), and Sto
- Real-time Updates - WebSocket support for live research progress
- Chat Mode - Multi-turn research conversations with streaming progress and accumulated context across turns
- Export Options - Download results as PDF or Markdown
- Research History - Save, search, and revisit past research
- Adaptive Rate Limiting - Intelligent retry system that learns optimal wait times
- Keyboard Shortcuts - Navigate efficiently (ESC, Ctrl+Shift+1-4)
- All Features Guide
- Search Engines Guide
- Analytics Dashboard
- Incomplete Metrics Warning — Understand recording failures and missing metrics
- LangChain Integration
- Benchmarking System
- Elasticsearch Setup
- SearXNG Setup
- Korben.info - French tech blog ("Sherlock Holmes numérique")
- Roboto.fr - "L'alternative open-source gratuite à Deep Research d'OpenAI"
- KDJingPai AI Tools - AI productivity tools coverage
- AI Sharing Circle - AI resources coverage
- r/LocalLLaMA: 95.7% SimpleQA on a single 3090, fully local - Qwen3.6-27B benchmark announcement (161K views)
- r/WebAfterAI: LDR as the agentic layer on top of Ollama / LM Studio / LocalAI - Stack-positioning explainer
- Hacker News - 190+ points, community discussion

## README başlıkları (içerik haritası)

- Local Deep Research
  - 🚀 What is Local Deep Research?
  - ⚡ Quick Start
  - 🏗️ How It Works
    - Research
    - Build Your Knowledge Base
  - 🛡️ Security
    - 🌐 Egress control
    - 🔒 Privacy & Data
  - 📊 Benchmarks
  - ✨ Key Features
    - 🔍 Research Modes
    - 🛠️ Advanced Capabilities
    - 📰 News & Research Subscriptions
    - 🌐 Search Sources
      - Free Search Engines
      - Premium Search Engines
      - Custom Sources
  - 💻 Usage Examples
    - Python API
    - HTTP API
    - Command Line Tools
  - 🔗 Bring Your Own Knowledge Base
  - 🔌 MCP Server (Claude Integration)
    - Installation
    - Claude Desktop Configuration
    - Claude Code Configuration
    - Available Tools
    - Individual Search Engines
    - Example Usage
  - 🤖 Supported LLMs
    - Local Models
    - Cloud Models
    - Custom Endpoints
  - 🔄 Upgrading from Earlier Versions
  - 📚 Documentation
    - Getting Started
    - Core Features
    - Advanced Features
    - Development
    - Examples & Tutorials
  - 📰 Featured In
    - News & Articles
    - Community Discussions
    - International Coverage

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/LearningCircuit__local-deep-research/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile LearningCircuit/local-deep-research`
