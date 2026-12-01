# mvanhorn/last30days-skill

> AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthesizes a grounded summary

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.9) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mvanhorn/last30days-skill |
| Dal | [06-rag-veri](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ed7ec6752b766ea3eb62239b374900764e9b5453` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 75.110 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 57.9 MB |
| Son push | 2026-11-25 |
| Konular | agent-skills, artificial-intelligence, automation, bot, command-line, data-science, dsh, dsh-plugin, golang, instagram, llms, nlp, osint, polymarket, python3, reddit, terminal, tiktok, twitter, youtube |
| Kopya | 891 dosya, 15.9 MB; 8 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.9**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

English | Français | Deutsch | Español | Português (Brasil) | 日本語 | 简体中文 | العربية | فارسی | Türkçe

## Hangi işte kullanılır?

- [06.4 · Bir konuyu kaynaklı derin araştırmak](../../06-rag-veri/GOREVLER.md#k06-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```text
/plugin marketplace add mvanhorn/last30days-skill
```

**Install**

```text
npx skills add mvanhorn/last30days-skill -g -a claude-code
```

**Install**

```bash
grok plugin install mvanhorn/last30days-skill
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Patent Secret Signals: a company run reads that month's US patent filings, with no key, and flags only the ones that are out of character or describe something unannounced.
- Jobs Page Secret Signals: it reads the company's own careers page and flags the roles that give away what's coming, including new teams nobody has covered yet.
- Quote lines: the best Reddit, X, YouTube, TikTok, and Instagram comments sit on their own line under the story they back up, translated when needed, and a line said in a video can 
- Polymarket odds line: one line under the story it bears on, with how much the odds moved.
- Yahoo Finance line: a listed company's share price over the last 30 days next to the S&P 500, plus its biggest single-day move.
- Knows who you mean: "Apple" resolves to the company, its site, and its ticker on its own.
- Reddit as you: with your OK, Reddit searches as your own logged-in account.
- Digg covers every topic now, not just AI and tech.
- Download last30days.skill from the latest release
- Go to claude.ai > Customize > Skills
- Click the + button in the Skills panel > click on Create skill > Upload a skill and browse/drop the file in
- Go to the latest release and download the .mcpb for your platform:
- macOS Apple Silicon: last30days-pp-mcp-darwin-arm64.mcpb
- macOS Intel: last30days-pp-mcp-darwin-amd64.mcpb
- Linux x8664: last30days-pp-mcp-linux-amd64.mcpb
- Open Claude Desktop, go to Settings > Extensions, and drag the file in.
- When prompted, paste API keys for the sources you want to enable. Every field is optional — the engine degrades to web-only mode if you skip them all. Keys are stored in your OS ke
- Restart Claude Desktop. Ask Claude to "research Peter Steinberger" or any topic and it will call the research tool.
- You type a topic. Person, company, product, technology, "X vs Y." Anything.
- The agent resolves who matters. Finds X handles (including founders), GitHub repos, subreddits, TikTok hashtags, YouTube channels. For "Kanye West" it knows r/hiphopheads, @kanyewe

## README başlıkları (içerik haritası)

- /last30days
  - Why this exists
  - Sources, scored by the people
  - What people actually use it for
  - What's new
  - Install
    - Claude Code (recommended)
    - Quick Try-Link
    - Grok (xAI Build CLI)
    - Codex, Cursor, Copilot, Gemini CLI, and other Agent Skills hosts
    - DeepSeek Harness
    - claude.ai (web)
    - Claude Desktop
    - OpenClaw
    - Manual (developer)
  - Bring your own keys
    - macOS Keychain (optional)
  - Configuration
  - Showcase: community research feeds
  - How it works
  - What people are saying
  - Open source
  - Data handling

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/mvanhorn__last30days-skill/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mvanhorn/last30days-skill`
