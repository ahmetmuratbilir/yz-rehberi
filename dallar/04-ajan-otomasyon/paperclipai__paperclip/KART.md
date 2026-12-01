# paperclipai/paperclip

> The open-source app everyone uses to manage agents at work

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/paperclipai/paperclip |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `2f9dc4a4c6dddd63ccba881c974add8833c28c22` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 117.057 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 565.8 MB |
| Son push | 2026-11-26 |
| Konular | acpx, agent-orchestration, agent-skills, agentic-ai, ai-agents, ai-engineering, ai-governance, ai-tools, autonomous-agents, claude, claude-code, claude-skills, codex, hermes, llm, mcp, multi-agent, openclaw, project-management, workflow-automation |
| Kopya | 217 dosya, 2.0 MB; 1242 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Sign up for the Paperclip Cloud waitlist →

## Hangi işte kullanılır?

- [04.1 · Tekrarlayan bir işi otomatikleştirmek](../../04-ajan-otomasyon/GOREVLER.md#k04-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Or install it yourself**

```bash
npx paperclipai@latest onboard --yes
```

**Or install it yourself**

```bash
ANTHROPIC_API_KEY=... npx paperclipai test-drive
OPENAI_API_KEY=... npx paperclipai test-drive --harness codex
OPENROUTER_API_KEY=... npx paperclipai test-drive \
  --harness opencode \
  --model openrouter/anthropic/claude-sonnet-4.5
```

**Or install it yourself**

```bash
npx paperclipai@latest onboard --yes --bind lan
# or:
npx paperclipai@latest onboard --yes --bind tailnet
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- ✅ You want to build autonomous AI organizations
- ✅ You coordinate many different agents (OpenClaw, Codex, Claude, Cursor) toward a common goal
- ✅ You have 20 simultaneous Claude Code terminals open and lose track of what everyone is doing
- ✅ You want agents running autonomously 24/7, but still want to audit work and chime in when needed
- ✅ You want to monitor costs and enforce budgets
- ✅ You want a process for managing agents that feels like using a task manager
- ✅ You want to manage your autonomous businesses from your phone
- ✅ Plugin system (e.g. add a knowledge base, custom tracing, queues, etc)
- ✅ Get OpenClaw / claw-style agent employees
- ✅ companies.sh - import and export entire organizations
- ✅ Easy AGENTS.md configurations
- ✅ Skills Manager, Skill Studio & Skills Store
- ✅ Scheduled Routines
- ✅ Better Budgeting
- ✅ Agent Reviews and Approvals
- ✅ Multiple Human Users
- ✅ Cloud / Sandbox agents (e2b, Cloudflare, Daytona, Modal, Novita, boxd, self-hosted Kubernetes)
- ✅ Artifacts & Work Products
- ✅ Deep Planning (planning mode, revisioned plans, plan approvals)
- ✅ Enforced Outcomes (watchdogs, recovery actions, review gates)

## README başlıkları (içerik haritası)

- Paperclip is the app people use to manage AI agents for work.
  - Paperclip is right for you if
  - The four pillars
  - Features
    - 🔌 Bring Your Own Agent
    - 🎯 Goal Alignment
    - 💓 Heartbeats
    - 💰 Cost Control
    - 🏢 Multi-Organization
    - 🎫 Task Threads
    - 🛡️ Governance
    - 📊 Org Chart
    - 📱 Mobile Ready
    - 🔗 Apps & Connections
    - 👥 Shared Agents, Personal Accounts
    - 🧠 Skills & Skill Studio
    - 📅 Scheduled Routines
    - 📎 Artifacts & Feedback
    - 📦 Ready-Made Teams
  - Problems Paperclip solves
  - Why Paperclip is special
  - What's Under the Hood
    - The Systems
  - What Paperclip is not
  - Quickstart
    - Just ask your agent to install Paperclip
    - Or install it yourself
  - FAQ
  - Development
  - Roadmap
  - Community & Plugins
  - Observability
  - Telemetry
  - Contributing
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/paperclipai__paperclip/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile paperclipai/paperclip`
