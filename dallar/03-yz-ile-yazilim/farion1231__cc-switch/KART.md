# farion1231/cc-switch

> A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness and more. Only official website: ccswitch.io

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/farion1231/cc-switch |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `9d464634b1d19c8d083df6da08922bd7b5441543` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 157.164 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 120.5 MB |
| Son push | 2026-11-25 |
| Konular | ai-tools, claude-code, codex, deepseek-harness, desktop-app, grok, grokbuild, hermes, kimi-code, mcp, open-source, opencode, pi, provider-management, rust, skills, skills-management, tauri, wsl-support |
| Kopya | 124 dosya, 2.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Switch API providers in one click and manage MCP, Skills, and Prompts in one place — no more hand-editing JSON / TOML / YAML config files.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Download & Installation**

```bash
brew install --cask cc-switch
```

**Download & Installation**

```bash
brew upgrade --cask cc-switch
```

**Download & Installation**

```bash
paru -S cc-switch-bin
```

## Özellikler (README'den otomatik)

- One App, Twelve Tools — Claude Code, Claude Desktop, Codex, Gemini CLI, Grok Build, OpenCode, OpenClaw, Hermes, Pi, MiniMax Code, Kimi Code, and Oh My Pi
- No More Manual Editing — 90+ provider presets including AWS Bedrock, NVIDIA NIM, and community relays
- Direct, Routing, or Aggregation — Your Choice — Direct connects the tool straight to the provider; Routing forwards requests through your machine, converting API formats and failin
- Centralized MCP, Skills & Prompts — Add MCP servers and Skills once, then choose which tools to sync them to; prompts are maintained separately for each tool
- Sessions You Can Read — Turns each tool's session logs into a reading view: what each turn did, which files changed, and which step failed, all at a glance
- Usage & Quotas at a Glance — Track token usage and spending even without local routing; remaining subscription quota and account balances show right on provider cards and in the tr
- Cross-Platform — Native desktop app for Windows, macOS, and Linux, built with Tauri 2
- Switch: only one provider is active at a time; Coexist: multiple providers are written into the tool's own config at the same time, and you pick one inside the tool.
- Local Routing: CC Switch forwards requests on your machine and converts API formats; see Local Routing & Failover below. Claude Desktop providers can use "Direct" or "Model Mapping
- Aggregation: Puts models from several providers into one model list and sends each request to the provider of the model you pick; see Aggregation Mode below.
- Sessions: Browse and search conversation history, open the reading view, and copy a resume command to continue a conversation (resuming OpenClaw and Hermes sessions isn't supported
- Usage Stats: Without local routing, usage is collected from each tool's local session logs; requests that go through local routing are counted as well.
- The MCP, Skills, Prompts, and Sessions panels opened from the Claude Desktop page apply to Claude Code.

## README başlıkları (içerik haritası)

- CC Switch
    - The All-in-One Manager for Claude Code, Claude Desktop, Codex, Gemini CLI, Grok Build, OpenCode, OpenClaw, Hermes Agent, Pi, MiniMax Code, Kimi Code & Oh My Pi
    - 🌐 The Only Official Website: ccswitch.io
  - Why CC Switch?
  - Screenshots
  - Download & Installation
    - System Requirements
    - Windows Users
    - macOS Users
    - Arch Linux Users
    - Linux Users
  - Quick Start
    - Basic Usage
    - MCP, Prompts, Skills, Projects & Sessions
  - Features
    - Supported Features by Tool
    - Provider Management
    - Local Routing & Failover
    - Aggregation Mode
    - MCP, Prompts & Skills
    - Usage & Cost Tracking
    - Session Manager & Workspace
    - System & Platform
  - FAQ
  - Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/farion1231__cc-switch/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile farion1231/cc-switch`
