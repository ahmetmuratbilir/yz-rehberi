# open-multi-agent/open-multi-agent

> Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, approve it, audit it.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/open-multi-agent/open-multi-agent |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `4dd5abae82ec9ea21ff216ae84b2dd6459dd3fec` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 7.080 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 16.2 MB |
| Son push | 2026-11-25 |
| Konular | agent-framework, agent-orchestration, agentic-ai, ai-agents, ai-governance, anthropic, claude, claude-code, deepseek, gemini, llm, local-llm, mcp, multi-agent, observability, ollama, openai, self-hosted, typescript |
| Kopya | 684 dosya, 9.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Agents your organization can own, approve, and audit. OMA (Open Multi-Agent) is a self-hosted TypeScript agent runtime for coordinating agents, adding human approval gates, and inspecting runs offline.

## Hangi işte kullanılır?

- [04.3 · Araç kullanan bir ajan kurmak](../../04-ajan-otomasyon/GOREVLER.md#k04-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Get started**

```bash
npm create oma-app@latest my-oma
```

**Get started**

```bash
npm install @open-multi-agent/core
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- No telemetry, no hosted control plane. A library with no OMA backend or account, and none planned. It makes no analytics, license, update, or phone-home request. Self-hosting
- Your keys, your models. Built-in adapters for Anthropic, OpenAI, Azure OpenAI, Bedrock, Gemini, Grok, NVIDIA, Venice, and Copilot, and for DeepSeek, Doubao, Hunyuan, MiniMax, MiMo,
- Egress policy. offline or allowlist, checked before a built-in adapter connects. A child policy can only tighten its parent, an unenforceable transport fails closed, and process an
- temodar-agent by Ali Sünbül. WordPress security analysis platform running OMA's built-in tools (bash, file, grep) inside a Docker runtime. Confirmed production use.
- Mark Galyan runs OMA fully offline on local quantized models, using the coordinator and context compaction to keep autonomous agent loops alive under tight VRAM limits. Contributor
- Engram: "Git for AI memory." Syncs knowledge across agents instantly and flags conflicts. (repo)
- PR-Copilot by kidoom. AI pull-request review assistant running an OMA review team, with defineTool repo-context tools and a custom ContextStrategy for token-aware diff compression.
- StuFlow by znc15. Terminal AI coding assistant on OMA's orchestration core, driving runAgent / runTasks / runTeam with a custom coordinator, paired with DeepSeek.
- Reports to Charts Studio. Turns documents and research tables into slide-ready charts, using a five-role extraction council with structured outputs and deterministic validation.
- OrchestrAI: Visual multi-agent workspace using OMA for task-graph execution and peer review, with PostgreSQL-backed checkpoints for restart recovery.
- @agentsonar/oma: Sidecar detecting cross-run delegation cycles, repetition, and rate bursts.
- CodingScaffold: Agentic-coding scaffold that lists OMA as an optional orchestration backend, with a runTeam workflow template.
- baize-oma: HTTP adapter exposing OMA runAgent() and runTeam() as Baize slot capabilities.
- Atlas Cloud: Full-modal AI inference platform giving one API for video, image, and LLM across 300+ curated models. $5 credit vouchers for OMA users, first come first served. See th
- @open-multi-agent/core: Runtime, tools, memory, checkpoints, approvals, journal, traces, CLI, and offline Run Viewer.
- @open-multi-agent/otel: Optional OpenTelemetry adapter for teams with a centralized OpenTelemetry stack.
- create-oma-app: Scaffolder behind npm create oma-app; starter templates with a no-key local demo.

## README başlıkları (içerik haritası)

  - Get started
  - Durable approvals
  - Verifiable journal
  - Governance floor
  - Runs where you run
  - Built with OMA
  - Optional coordinator
  - Packages
  - Documentation
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/open-multi-agent__open-multi-agent/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile open-multi-agent/open-multi-agent`
