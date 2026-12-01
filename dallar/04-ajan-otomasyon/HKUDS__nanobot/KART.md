# HKUDS/nanobot

> Your lightweight open-source personal agent.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/HKUDS/nanobot |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `5b17369b584e0b7300bf7ad00e845d46f6515336` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 50.331 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 88.0 MB |
| Son push | 2026-11-25 |
| Konular | agent-framework, ai-agent, ai-agents, chatbot, chatops, discord-bot, llm-agents, llms, local-llm, mcp, model-context-protocol, multi-agent, openai-compatible, openclaw, personal-ai-assistant, python, self-hosted, telegram-bot-ai-assistant, webui, workflow-automation |
| Kopya | 123 dosya, 1.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

🐈 nanobot is a lightweight, open-source, self-hosted personal AI agent written in Python. Chat with it from your browser, terminal, or favorite chat app to work with files, remembe

## Hangi işte kullanılır?

- [04.3 · Araç kullanan bir ajan kurmak](../../04-ajan-otomasyon/GOREVLER.md#k04-3) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**📦 Install**

```bash
curl -fsSL https://raw.githubusercontent.com/HKUDS/nanobot/main/scripts/install.sh | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**📦 Install**

```powershell
irm https://raw.githubusercontent.com/HKUDS/nanobot/main/scripts/install.ps1 | iex
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**📦 Install**

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/HKUDS/nanobot/main/scripts/install.sh | sh -s -- --dry-run
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

## Özellikler (README'den otomatik)

- Lightweight & low footprint: Small Python core with fast startup and low memory usage—runs comfortably on a personal laptop or a modest VPS without heavyweight infrastructure.
- Polished WebUI & native TUI out of the box: Includes a clean, responsive browser workbench (multi-pane topics, live tool activity, inline file diffs, context usage, themes, and cus
- Works where you already chat: Connect seamlessly to 15+ chat apps including Telegram, Discord, Slack, Feishu, WeChat, WhatsApp, Email, Mattermost, and Linear.
- Real tools, memory & automations: Reads images, PDFs, and Office files (.docx, .xlsx, .pptx), edits files, connects to MCP servers and plugins, builds long-term memory with Dream, 
- Model freedom & full control: Use any cloud API (OpenRouter, Anthropic, OpenAI, Gemini, DeepSeek), OAuth subscription (OpenAI Codex, GitHub Copilot, xAI Grok), or local server (Oll

## README başlıkları (içerik haritası)

- nanobot
  - 💡 Why nanobot
  - Start Here
  - 📦 Install
  - 🚀 Quick Start
  - ☁️ Deploy
  - 🌐 WebUI
    - Keep related work side by side
    - Inspect every step and token
    - Connect tools, skills, and chat apps
    - Automate recurring work
  - Architecture
  - Docs
  - Releases
  - Open Source Partners
  - 🤝 Contribute
  - Maintainers

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/HKUDS__nanobot/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile HKUDS/nanobot`
