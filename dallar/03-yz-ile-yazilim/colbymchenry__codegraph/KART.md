# colbymchenry/codegraph

> Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent — fewer tokens, fewer tool calls, 100% local

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.1) · son güncelleme 2026-11-23 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/colbymchenry/codegraph |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `73c6cff66e525a92bff65675b6b0c46687e91ef1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 78.708 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 59.1 MB |
| Son push | 2026-11-23 |
| Konular | — |
| Kopya | 80 dosya, 2.0 MB; 98 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.1**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

The fastest complete code graph · surgical context · built for how agents actually work · 100% local

## Hangi işte kullanılır?

- [03.3 · Büyük bir kod tabanını anlamak](../../03-yz-ile-yazilim/GOREVLER.md#k03-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**1. Install the CLI**

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/colbymchenry/codegraph/main/install.sh | sh

# Windows (PowerShell)
irm https://raw.githubusercontent.com/colbymchenry/codegraph/main/install.ps1 | iex
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**1. Install the CLI**

```bash
npm i -g @colbymchenry/codegraph
```

**Uninstall**

```bash
codegraph uninstall
```

## Özellikler (README'den otomatik)

- File watcher with debounced auto-sync. A native FSEvents / inotify / ReadDirectoryChangesW watcher captures every source-file create / modify / delete and triggers a re-index after
- Per-file staleness banner. During the brief debounce window, MCP tool responses that would reference a still-pending file prepend a ⚠️ banner naming it and telling the agent to Rea
- Connect-time catch-up. When the MCP server (re)connects, codegraph runs a fast (size, mtime) + content-hash reconciliation against the working tree before answering the first query

## README başlıkları (içerik haritası)

- CodeGraph
    - Supercharge Claude Code, Cursor, Codex, OpenCode, Hermes Agent, Gemini, Antigravity, Kiro, GitHub Copilot, and more with Semantic Code Intelligence
    - Documentation & Website →
  - Get Started
    - 1. Install the CLI
    - 2. Wire up your agent(s)
    - 3. Initialize each project
    - 4. No more syncing!
    - Uninstall
  - Language Support
  - Why CodeGraph?
    - Benchmark Results
  - Built for speed — the Rust kernel
  - Key Features
  - Framework-aware Routes
    - Routers — routes and the navigation between them
  - Mixed iOS / React Native / Expo bridging
  - Quick Start
    - 1. Run the Installer
    - 2. Restart Your Agent
    - 3. Initialize Projects
  - How It Works
  - CLI Reference
    - codegraph affected
  - MCP Tools
  - Library Usage
  - Configuration
    - Custom file extensions
    - PHP includes from the web root
  - Telemetry
  - Verified releases
  - Supported Platforms
  - Supported Agents
  - Supported Languages
  - Measured cross-file coverage
  - Troubleshooting
  - Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/colbymchenry__codegraph/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile colbymchenry/codegraph`
