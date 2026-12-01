# Graphify-Labs/graphify

> Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphify skill for Claude Code, Cursor, Codex, and Gemini CLI: local deterministic AST parsing, every edge explained, no vector store.

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.1) · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Graphify-Labs/graphify |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `02c27dc246cd7bc359d0f4acaf53a3fce595bc1e` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 153.390 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 36.1 MB |
| Son push | 2026-11-25 |
| Konular | ai-agents, antigravity, ast, claude-code, code-analysis, code-search, codex, cursor, developer-tools, gemini, graphify, graphrag, knowledge-graph, leiden, llm, mcp, openclaw, rag, skills, tree-sitter |
| Kopya | 1298 dosya, 20.9 MB; 3 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.1**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

English | 简体中文 | 日本語 | 한국어 | Deutsch | Français | Español | हिन्दी | Português | Русский | العربية | فارسی | Italiano | Polski | Nederlands | Türkçe | Українська | Tiếng Việt | Bah

## Hangi işte kullanılır?

- [03.3 · Büyük bir kod tabanını anlamak](../../03-yz-ile-yazilim/GOREVLER.md#k03-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
uv tool install graphifyy   # recommended, isolated env (if 'graphify' isn't found after, run: uv tool update-shell)
pipx install graphifyy      # alternative
pip install graphifyy       # may need PATH setup, see Troubleshooting below
```

**Install**

```bash
graphify install --project
graphify install --project --platform codex
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Code maps for free, fully local. Code is parsed with tree-sitter AST: deterministic, no LLM, nothing leaves your machine. (Docs, PDFs, images and video use your assistant's model, 
- Every edge is explained. Each connection is tagged EXTRACTED (explicit in the source) or INFERRED (resolved by graphify), so you can tell what was read directly from what was infer
- Not a vector index. No embeddings, no vector store: a real graph you traverse. Ask a question, trace the path between two things, or explain one concept.
- Quickstart: build your first graph
- CLI reference: every command and flag
- Ask better graph questions: querying patterns
- Configuration: environment variables and tuning
- Supported inputs: languages and file types
- Team workflows and PR review
- Troubleshooting and How it works
- Hook platforms (Claude Code, Gemini CLI): a hook fires automatically before search-style tool calls (and, on Claude Code, before reading source files one by one via the Read/Glob t
- Instruction-file platforms (Codex, OpenCode, Cursor, etc.): persistent instruction files (AGENTS.md, .cursor/rules/, etc.) provide the same query-first guidance.
- batch-size: 100 communities per labeling call by default, sized for a ~16k-token context (~150 tokens/community). Use --batch-size 40 for an 8k window. Context overflow is not spli
- missing-only: label --missing-only keeps existing labels and names only unnamed / Community N entries. Use label (full relabel) to refresh names after the community set changes.
- .graphifylabels.json.sig: records the community membership signature; labels survive a re-cluster only while it matches.
- export html: 5,000-node default; above it graphify renders an aggregated community view. Use --node-limit N. GRAPHIFYVIZNODELIMIT / .graphifyrc viznodelimit=N apply to cluster-only
- Leiden fallback: without the leiden extra, clustering silently uses networkx Louvain. Switching later reshuffles every community, so plan a full relabel.
- Claude API prompt caching: GRAPHIFYCLAUDEPROMPTCACHE controls system-prompt caching for --backend claude. Unset or blank keeps caching enabled; 1, true, yes, or on explicitly enabl
- Claude CLI model: GRAPHIFYCLAUDECLIMODEL overrides the model for the claude-cli backend (default: Opus). haiku or sonnet are usually enough for community naming; the semantic extra
- Code files: processed locally via tree-sitter. Nothing leaves your machine. A code-only corpus requires no API key: graphify extract runs fully offline. On a mixed repo, add --code

## README başlıkları (içerik haritası)

  - See it in action
  - What it does
  - When to reach for Graphify
  - Benchmarks: 0.497 recall@10, 0 LLM credits
  - Documentation
  - Prerequisites
  - Install
  - Make your assistant always use the graph
    - CLI skills or MCP instructions?
  - Connect your agent over MCP
  - What's in the report
  - What files it handles: ~40 languages
  - Common commands
  - Labeling and rendering limits
  - Ignoring files
  - Project configuration
  - Team setup
  - Using the graph directly
  - Environment variables
  - Privacy
  - Troubleshooting
  - Full command reference
  - Learn more
  - Graphify Cloud
  - Contributing
  - Translations
  - Building on graphify
  - Community and links

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/Graphify-Labs__graphify/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Graphify-Labs/graphify`
