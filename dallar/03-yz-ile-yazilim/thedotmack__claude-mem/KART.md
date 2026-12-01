# thedotmack/claude-mem

> Persistent Context Across Sessions for Every Agent –  Captures everything your agent does during sessions, compresses it with AI, and injects relevant context back into future sessions. Works with Claude Code, OpenClaw, Codex, Gemini, Hermes, Copilot, OpenCode + More

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.6) · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/thedotmack/claude-mem |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `b684172947a7ab3090e6d300d3e2c061c3ded2b6` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 119.777 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 936.2 MB |
| Son push | 2026-11-26 |
| Konular | ai, ai-agents, ai-memory, anthropic, artificial-intelligence, chromadb, claude, claude-agent-sdk, claude-agents, claude-code, claude-code-plugin, claude-skills, embeddings, long-term-memory, mem0, memory-engine, openmemory, rag, sqlite, supermemory |
| Kopya | 210 dosya, 1.9 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.6**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

src="https://raw.githubusercontent.com/thedotmack/claude-mem/main/docs/public/cm-preview.gif"

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```bash
npx claude-mem install
```

**Quick Start**

```bash
/plugin marketplace add thedotmack/claude-mem

/plugin install claude-mem
```

**Quick Start**

```bash
npx claude-mem install --ide opencode
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 🧠 The next session starts where the last one left off. Each session opens with a compact index of past observations, layered so the agent opens full details only when it needs them
- 🔍 Find anything you worked on. The mem-search skill searches your project history in three steps (index, timeline, details), so the agent spends tokens only on what it opens.
- 🖥️ Watch it work, and keep track of yours. My Work shows live requests, progress, human handoffs and a saved review queue at the worker URL printed on startup. Guide. Memory, sessi
- 👥 Share with your team, if you want. TeamBrain is an optional shared workspace beside My Work, with real team work lists, member attribution and linked findings. Each person choose
- 💻 Search from Claude Desktop. Search your memory from Claude Desktop conversations.
- 🔒 Keep secrets out. Wrap anything in tags and it never gets stored.
- 🖼️ Screenshots, kept by default. Keep converted copies of tool screenshots under ~/.claude-mem/media-v1/ and show them in My Work, upload them to cmem.ai only when Cloud Sync is on
- ⚙️ Choose what gets injected. Fine-grained settings for what context a new session starts with.
- 🤖 Nothing to remember to do. It runs on its own once installed.
- 🔗 Point back to past work. Every observation has an ID you can cite through the worker API or open in the web viewer.
- Installation Guide - Quick start & advanced installation
- Usage Guide - How Claude-Mem works automatically
- Search Tools - Query your project history with natural language
- Cloud Sync - Back up your memory to cmem.ai — no daemon, the worker syncs on write
- Context Engineering - AI agent context optimization principles
- Progressive Disclosure - Philosophy behind Claude-Mem's context priming strategy
- Overview - System components & data flow
- Architecture Evolution - The journey from v3 to v5
- Hooks Architecture - How Claude-Mem uses lifecycle hooks
- Hooks Reference - Every hook entry explained

## README başlıkları (içerik haritası)

      - Your coding agent forgets everything between sessions. Claude-Mem remembers for it.
  - Quick Start
    - Other agents
      - Grok Bot
      - 🦞 OpenClaw Gateway
  - What You Get
  - Documentation
    - Getting Started
    - Best Practices
    - Architecture
    - Configuration & Development
  - How It Works
    - How it fits together
  - MCP Search Tools
  - System Requirements
    - Windows Setup Notes
  - Configuration
    - Mode & Language Configuration
      - How to Configure
      - Available Modes
      - After Changing Mode
  - Development
  - Troubleshooting
  - Bug Reports
  - Contributing
  - Support
    - What About CMEM?

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/thedotmack__claude-mem/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile thedotmack/claude-mem`
