# ai-boost/awesome-prompts

> Curated prompts, frameworks and papers for LLMs and agents, with an engineering bias. Prompt engineering, context engineering, agent harnesses, red teaming.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans GPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ai-boost/awesome-prompts |
| Dal | [09-prompt-baglam](../README.md) |
| Tür | Prompt kütüphanesi |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `8acf111dc82c02eac89e9648d98668063ce944d3` (2026-11-26) |
| Lisans | GPL-3.0 |
| Yıldız | 9.322 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 27.0 MB |
| Son push | 2026-11-25 |
| Konular | agents, awesome, awesome-list, chatgpt, context-engineering, llm, papers, prompt, prompt-engineering |
| Kopya | 474 dosya, 46.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Curated prompts, frameworks, and papers for LLMs — with an engineering bias.

## Hangi işte kullanılır?

- [09.1 · İyi bir prompt yazmak](../../09-prompt-baglam/GOREVLER.md#k09-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Be specific — include details, constraints, and format expectations
- Assign a role — "You are an expert in..." sets tone and behavior
- Use delimiters — separate instructions from content with """ or XML tags
- Show examples — few-shot examples outperform instructions alone
- Break into steps — for complex tasks, specify the reasoning steps
- Control output — "in 3 bullet points", "respond in JSON", "under 200 words"
- Context window management — what to include, compress, or exclude
- Memory — short-term (in-context) vs. long-term (persisted across sessions)
- Dynamic retrieval — fetching relevant context at inference time (RAG)
- Tool integration — giving the model structured access to external systems
- Agentic RAG — agents that decide when and how to retrieve, not just static retrieval pipelines
- Effective Context Engineering for AI Agents — Anthropic
- Context Engineering Guide — Prompt Engineering Guide
- davidkimai/Context-Engineering — first-principles handbook on context design, orchestration, and optimization
- Meirtz/Awesome-Context-Engineering — curated papers, frameworks, and implementation guides
- muratcankoylan/Agent-Skills-for-Context-Engineering — comprehensive, MIT-licensed collection of Agent Skills for context engineering, multi-agent architectures, and production agen
- NanoNets/Graft — Open-source codebase context layer for coding agents — builds a persistent, queryable code graph and pulls matching nodes into each prompt; 46% fewer tool calls, 4
- redhat-et/ripwire — "The ripgrep of AI context" (Red Hat): zero-dependency C++23 CLI + MCP server that lets coding agents find what they need without reading the whole repo — tree-
- JuliusBrussee/caveman — "why use many token when few token do trick" — the viral caveman-voice token optimizer for coding agents: six composable parts behind one local install — Sa
- Spec: modelcontextprotocol.io

## README başlıkları (içerik haritası)

  - Prompt Library
  - Prompts
    - Coding & Development
    - DevOps & SRE
    - Data Engineering
    - AI & ML
    - Product & Strategy
    - Project Management
    - Healthcare & Clinical
    - Industrial & Automotive
    - Legal & Compliance
    - Knowledge & Documentation
    - Writing & Academic
    - Learning & Education
    - Research & Analysis
    - Productivity & Tasks
    - Safety & Compliance
    - Meta & Prompt Engineering
    - Image, Video & Audio Generation
    - Creative & Role-play
    - Game Development
    - Translation
    - Legacy (2023 era — kept for reference)
  - Frameworks
    - Prompt Programming
    - Automatic Prompt Optimization
    - Tool Use & Reliability
    - Eval & Testing
    - Red Team & Security
      - Jailbreak Technique Reference
    - Eval & Observability
    - Low-Code & Workflow Platforms
  - System Prompt Leaks
  - Prompt Engineering
    - Fundamentals
    - Prompt Attack & Defense
  - Context Engineering
    - Prompts
  - Agent Ecosystem
    - Frameworks
    - MCP — Model Context Protocol
    - A2A — Agent-to-Agent Protocol
    - Agentic Payments
    - Agent Identity
    - Agent Skills

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/09-prompt-baglam/ai-boost__awesome-prompts/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ai-boost/awesome-prompts`
