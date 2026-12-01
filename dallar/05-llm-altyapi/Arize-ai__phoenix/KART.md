# Arize-ai/phoenix

> AI Observability & Evaluation

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Arize-ai/phoenix |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `731b6817a2f881492c1a89f771a03016144aacd2` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 12.426 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 568.1 MB |
| Son push | 2026-11-26 |
| Konular | agents, ai-monitoring, ai-observability, aiengineering, anthropic, datasets, evals, langchain, llamaindex, llm-eval, llm-evaluation, llmops, llms, openai, prompt-engineering, smolagents |
| Kopya | 232 dosya, 2.0 MB; 2062 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

🇺🇸 English • 🇨🇳 中文 • 🇹🇼 繁體中文 • 🇯🇵 日本語 • 🇵🇹 Português • 🇧🇷 Português • 🇰🇷 한국어 • 🇪🇸 Español • 🇩🇪 Deutsch • 🇫🇷 Français • 🇮🇱 עברית • 🇸🇦 العربية • 🇷🇺 Русский • 🇵🇱 Polski • 🇨🇿 Čeština •

## Hangi işte kullanılır?

- [05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek](../../05-llm-altyapi/GOREVLER.md#k05-5) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Run Locally**

```shell
pip install arize-phoenix
phoenix serve
```

**Run Locally**

```shell
uvx arize-phoenix serve
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Tracing - Trace your LLM application's runtime using OpenTelemetry-based instrumentation.
- Evaluation - Leverage LLMs to benchmark your application's performance using response and retrieval evals.
- Datasets - Create versioned datasets of examples for experimentation, evaluation, and fine-tuning.
- Experiments - Track and evaluate changes to prompts, LLMs, and retrieval.
- Playground- Optimize prompts, compare models, adjust parameters, and replay traced LLM calls.
- Prompt Management- Manage and test prompt changes systematically using version control, tagging, and experimentation.
- PXI (Phoenix Intelligence) - An AI engineering agent built into Phoenix for debugging traces, iterating on prompts, and navigating the product.
- Remote MCP Server - Connect Claude Code, Cursor, and other MCP clients directly to your Phoenix instance's /mcp endpoint to query traces, datasets, experiments, and more.
- Claude Code or Codex. Install the Arize Phoenix plugin. It registers the Phoenix MCP server and installs the Phoenix skills.
- Any other agent. Add the Remote MCP Server at your instance's /mcp endpoint. It serves your Phoenix data and the Phoenix skills, which match your server version.
- Optional CLI. The Phoenix CLI, npx @arizeai/phoenix-cli, runs Phoenix commands in a terminal, and px setup instruments your app through your coding agent.
- 📚 Read our documentation.
- 🌟 Leave a star on our GitHub.
- 🐞 Report bugs with GitHub Issues.
- 𝕏 Follow us on 𝕏.
- 💼 Follow us on LinkedIn.
- 🗺️ Check out our roadmap to see where we're heading next.
- 🧑‍🏫 Deep dive into everything Agents and LLM Evaluations on Arize's Learning Hubs.

## README başlıkları (içerik haritası)

  - Run Locally
  - Trace Your Application
  - Deploy
  - Packages
    - Python Subpackages
    - TypeScript Subpackages
  - Tracing Integrations
  - Span Processors
    - JavaScript Integrations
    - Java Integrations
    - Go Integrations
    - Platforms
    - Vector Databases
  - Sandboxes
  - For Humans and Coding Agents
  - Security & Privacy
    - Telemetry
  - Community
  - Breaking Changes

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/Arize-ai__phoenix/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Arize-ai/phoenix`
