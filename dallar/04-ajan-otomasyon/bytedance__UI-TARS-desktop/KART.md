# bytedance/UI-TARS-desktop

> The Open-Source Multimodal AI Agent Stack: Connecting Cutting-Edge AI Models and Agent Infra

**Durum: Eskimiş** · sahibi repoyu arşivlemiş, güncellenmiyor · son güncelleme 2026-10-09 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/bytedance/UI-TARS-desktop |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `3ac2cb8d946d78d5ff92ad17b318eaafa18c178c` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 39.597 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 188.5 MB |
| Son push | 2026-10-09 · upstream arşivlenmiş, güncellenmiyor |
| Konular | agent, agent-tars, browser-use, computer-use, cowork, gui-agent, gui-operator, mcp, mcp-server, multimodal, tars, ui-tars, vision, vlm |
| Kopya | 156 dosya, 2.0 MB; 206 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

TARS\ is a Multimodal AI Agent stack, currently shipping two projects: Agent TARS and UI-TARS-desktop:

## Hangi işte kullanılır?

- [04.2 · Tarayıcıda iş yaptırmak](../../04-ajan-otomasyon/GOREVLER.md#k04-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```bash
# Launch with `npx`.
npx @agent-tars/cli@latest

# Install globally, required Node.js >= 22
npm install @agent-tars/cli@latest -g

# Run with your preferred model provider
agent-tars --provider volcengine --model doubao-1-5-thinking-vision-pro-250428 --apiKey your-api-key
agent-tars --provider anthropic --model claude-3-7-sonnet-latest --apiKey your-api-key
```

## Özellikler (README'den otomatik)

- 🖱️ One-Click Out-of-the-box CLI - Supports both headful Web UI and headless server execution.
- 🌐 Hybrid Browser Agent - Control browsers using GUI Agent, DOM, or a hybrid strategy.
- 🔄 Event Stream - Protocol-driven Event Stream drives Context Engineering and Agent UI.
- 🧰 MCP Integration - The kernel is built on MCP and also supports mounting MCP Servers to connect to real-world tools.
- 🤖 Natural language control powered by Vision-Language Model
- 🖥️ Screenshot and visual recognition support
- 🎯 Precise mouse and keyboard control
- 💻 Cross-platform support (Windows/MacOS/Browser)
- 🔄 Real-time feedback and status display
- 🔐 Private and secure - fully local processing

## README başlıkları (içerik haritası)

  - Introduction
  - News
  - Agent TARS
    - Showcase
    - Core Features
    - Quick Start
    - Documentation
  - UI-TARS Desktop
    - Showcase
    - Features
    - Quick Start
  - Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/bytedance__UI-TARS-desktop/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile bytedance/UI-TARS-desktop`
