# ollama/ollama

> Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ollama/ollama |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `b207a5a319ba8bd21d5ca607cfb460b46ad6f946` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 188.140 (26 Kasım 2026) |
| Dil | Go |
| Upstream boyutu | 96.0 MB |
| Son push | 2026-11-26 |
| Konular | deepseek, gemma, glm, go, golang, gpt-oss, llama, llm, llms, minimax, mistral, muse, ollama, qwen |
| Kopya | 84 dosya, 0.4 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Start building with open models. Access the latest releases locally or in the cloud with complete privacy.

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Get started**

```text
ollama
```

**Get started**

```text
ollama launch claude
```

**Get started**

```text
ollama launch openclaw
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- ollama-python
- llama.cpp project founded by Georgi Gerganov.
- CLI reference
- REST API reference
- Importing models
- Modelfile reference
- Building from source
- Open WebUI - Extensible, self-hosted AI interface
- Onyx - Connected AI workspace
- LibreChat - Enhanced ChatGPT clone with multi-provider support
- Lobe Chat - Modern chat framework with plugin ecosystem (docs)
- NextChat - Cross-platform ChatGPT UI (docs)
- Perplexica - AI-powered search engine, open-source Perplexity alternative
- big-AGI - AI suite for professionals
- Lollms WebUI - Multi-model web interface
- ChatOllama - Chatbot with knowledge bases
- Bionic GPT - On-premise AI platform
- Chatbot UI - ChatGPT-style web interface
- Hollama - Minimal web interface
- Chatbox - Desktop and web AI client

## README başlıkları (içerik haritası)

- Ollama
  - Download
    - macOS
    - Windows
    - Linux
    - Docker
    - Libraries
    - Community
  - Get started
    - Coding
    - AI assistant
    - Chat with a model
  - REST API
    - Python
    - JavaScript
  - Supported backends
  - Documentation
  - Community Integrations
    - Chat Interfaces
      - Web
      - Desktop
      - Mobile
    - Code Editors & Development
    - Libraries & SDKs
    - Frameworks & Agents
    - RAG & Knowledge Bases
    - Bots & Messaging
    - Terminal & CLI
    - Productivity & Apps
    - Observability & Monitoring
    - Database & Embeddings
    - Infrastructure & Deployment
      - Cloud
      - Package Managers

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/ollama__ollama/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ollama/ollama`
