# tt-a1i/archify

> Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architecture Diagnosis, Story video and PR walkthroughs. An Agent Skill for Claude Code, Codex, Cursor and more.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/tt-a1i/archify |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `95586bc667fa97ed73588efc13d2f14a5b3c4241` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 99.922 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 1881.7 MB |
| Son push | 2026-11-26 |
| Konular | agent-skills, ai-agents, architecture-diagram, claude-code, claude-skills, code-analysis, codex, coding-agents, deepseek-harness, developer-tools, diagrams, diagrams-as-code, dsh-plugin, flowchart, llm, mermaid, opencode, software-architecture, system-design, visualization |
| Kopya | 168 dosya, 2.0 MB; 235 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Official channels： archify.si · GitHubArchify is free and open source. Third-party online services and paid plans are operated by their respective providers and do not represent Ar

## Hangi işte kullanılır?

- [03.3 · Büyük bir kod tabanını anlamak](../../03-yz-ile-yazilim/GOREVLER.md#k03-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install, then describe your idea**

```text
Install Archify for me by reading https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt
```

**Install, then describe your idea**

```text
Use Archify to diagram a web request: Browser calls the API,
the API checks Redis, and a cache miss queries PostgreSQL and fills the cache.
```

**1. Install**

```text
Install Archify for me by reading https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt
```

## Özellikler (README'den otomatik)

- Layout judgment, with automatic placement when you want it — the agent chooses hierarchy, spacing, routes, and emphasis. Architecture diagrams can opt into layout.mode: "auto", whi
- Typed JSON IR — every renderer-backed mode has a schema and reproducible source.
- Atomic validation before delivery — schema, layout, HTML/SVG, route, and label-to-route clearance checks must all pass before a showcase artifact replaces the last known good outpu
- Failures come with a repair receipt — validate --json and deliver --json return stable rule codes, the exact subject, measured evidence, and only supported repair controls instead 
- Last-good live preview — an optional desktop loop watches one JSON file, refreshes only after the latest candidate passes every gate, and keeps the previous verified diagram visibl
- Truthful interaction — focus, upstream/downstream reach, exact routes, role comparison, and stories reuse authored nodes and relationships instead of inventing topology or claiming
- Source evidence, only when requested — Evidence-backed Architecture nodes mark themselves SRC n and open Git-verified files and line ranges pinned to one public commit; ordinary ar
- Portable by default — the result is one HTML file; exports remain full-diagram and free of temporary viewer state.

## README başlıkları (içerik haritası)

    - Turn anything you want to understand, plan, or share into an interactive visual.
  - See Archify in action
    - Install, then describe your idea
  - Ask a question, get a one-page answer
  - Show what matters
    - Understand a real repository
    - Diagnose a repository
    - Walk through it as a story, or a pull request
    - Easy to extend. More ways to make it yours.
    - Download it. Open it. Explore it.
  - Community and recognition
  - Preview
  - Quick start
    - 1. Install
    - Stay updated
    - 2. Start from a description — no repository required
    - 3. Refine in chat
  - Try it in DeepSeek Harness
  - Choose the right diagram
  - Why Archify
  - How it works
  - Explore and share the output
  - Installation options
  - Reference and scope
  - Community
  - Official channels and third-party services
  - Contributing
  - Support Archify

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/tt-a1i__archify/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile tt-a1i/archify`
