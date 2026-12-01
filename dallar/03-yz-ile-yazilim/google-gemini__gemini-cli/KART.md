# google-gemini/gemini-cli

> An open-source AI agent that brings the power of Gemini directly into your terminal.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/google-gemini/gemini-cli |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `60f8082b14ffa7f10b608270232f3f57b5abbec8` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 109.123 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 103.4 MB |
| Son push | 2026-11-25 |
| Konular | ai, ai-agents, cli, gemini, gemini-api, mcp-client, mcp-server |
| Kopya | 170 dosya, 1.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Gemini CLI (gemini) is an open-source terminal agent maintained for enterprise Gemini Code Assist workflows on Google Cloud. Learn more in the

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Install**

```bash
# Using npx (no installation required)
npx @google/gemini-cli
```

**Install globally with npm**

```bash
npm install -g @google/gemini-cli
```

**Install globally with Homebrew (macOS/Linux)**

```bash
brew install gemini-cli
```

## Özellikler (README'den otomatik)

- Query and edit large codebases
- Generate new apps from PDFs, images, or sketches using multimodal capabilities
- Debug issues and troubleshoot with natural language
- Automate operational tasks like querying pull requests or handling complex
- Use MCP servers to connect new capabilities, including
- Run non-interactively in scripts for workflow automation
- Commands Reference
- Custom Commands
- Context Files (GEMINI.md)
- Checkpointing - Save
- Token Caching

## README başlıkları (içerik haritası)

- Gemini CLI
  - 📦 Installation
    - Quick Install
      - Run instantly with npx
      - Install globally with npm
      - Install globally with Homebrew (macOS/Linux)
      - Install globally with MacPorts (macOS)
      - Install with Anaconda (for restricted environments)
  - Release Channels
    - Preview
    - Stable
    - Nightly
  - 📋 Key Features
    - Code Understanding & Generation
    - Automation & Integration
  - 🔐 Authentication Options
    - Option 1: Sign in with Google (OAuth login using your Google Account)
    - Option 2: Gemini API Key
    - Option 3: Vertex AI
  - 🚀 Getting Started
    - Basic Usage
      - Start in current directory
      - Include multiple directories
      - Use specific model
      - Non-interactive mode for scripts
    - Quick Examples
      - Start a new project
      - Analyze existing code
  - 📚 Documentation
    - Getting Started
    - Core Features
    - Tools & Extensions
    - Advanced Topics
    - Troubleshooting & Support
    - Using MCP Servers
  - 🤝 Contributing
  - 📖 Resources
    - Uninstall
  - 📄 Legal

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/google-gemini__gemini-cli/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile google-gemini/gemini-cli`
