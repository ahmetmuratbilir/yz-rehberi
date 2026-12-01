# unclecode/crawl4ai

> Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free API key, 1,000 credits a month, no card. Fully open source: this repo is the Apache-2.0 crawler that powers it, and you can self-host it.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-23 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/unclecode/crawl4ai |
| Dal | [06-rag-veri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `4e4bab5d44a7557eb403f137ec589833368a3e38` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 87.909 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 148.8 MB |
| Son push | 2026-11-23 |
| Konular | ai, ai-agents, crawl4ai-cloud, crawler, data-extraction, llm, markdown, mcp, open-source, playwright, python, rag, scraper, web-crawler, web-crawling, web-scraping |
| Kopya | 1004 dosya, 18.9 MB; 3 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Crawl4AI Cloud is a hosted web scraping, extraction, and search API for AI agents and data pipelines. Turn pages into clean Markdown for RAG, extract structured JSON, or search the

## Hangi işte kullanılır?

- [06.2 · Web'den veri toplamak](../../06-rag-veri/GOREVLER.md#k06-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Cloud quickstart**

```bash
curl -s https://api.crawl4ai.com/scrape \
  -H "Authorization: Bearer $CRAWL4AI_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://news.ycombinator.com"}' | jq -r .markdown
```

**Cloud quickstart**

```python
import json
import os
from urllib.request import Request, urlopen

request = Request(
    "https://api.crawl4ai.com/scrape",
    data=json.dumps({"url": "https://news.ycombinator.com"}).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {os.environ['CRAWL4AI_KEY']}",
        "Content-Type": "application/json",
    },
    method="POST",
# ... (kısaltıldı; tamamı README'de)
```

**Cloud quickstart**

```bash
claude mcp add --transport http crawl4ai https://api.crawl4ai.com/mcp \
  --header "Authorization: Bearer $CRAWL4AI_KEY"
```

## Özellikler (README'den otomatik)

- 🧹 Clean Markdown: headings, lists, tables and code blocks, in a structure an LLM reads well.
- 🎯 Fit Markdown: filters remove menus, footers and boilerplate: PruningContentFilterLXML, BM25ContentFilter (for a query) and LLMContentFilter.
- 🔗 Citations: page links become a numbered reference list.
- 🛠️ Your own strategy: plug in a custom Markdown generator.
- 🔎 CSS and XPath schemas: fast extraction with no LLM (JsonCssExtractionStrategy, JsonXPathExtractionStrategy, RegexExtractionStrategy).
- 🪄 Schema generator: describe what you want once; generateschema writes a reusable schema.
- 🤖 LLM extraction: any LLM provider, open-source or hosted, into a typed JSON schema (LLMExtractionStrategy).
- 🧱 Chunking: topic, regex and sentence chunking for long pages.
- 🌌 Cosine similarity: find the chunks that match a query (CosineStrategy).
- 🖥️ Your own browser: persistent profiles with saved logins, cookies and settings.
- 🔄 Remote browsers: connect over the Chrome DevTools Protocol (CDP).
- 🔒 Sessions: keep a browser state across multi-step crawls.
- 🧩 Proxies: with authentication and rotation.
- 🕶️ Stealth mode: enablestealth, and an undetected-browser adapter for sites that detect automation.
- ⚙️ Full control: headers, cookies, user agents, viewport.
- 🌍 Chromium, Firefox and WebKit.
- 🕸️ Deep crawl: BFS, DFS and best-first strategies, with crash recovery (resumestate) for long crawls.
- 🧠 Adaptive crawling: AdaptiveCrawler stops when it has learned enough to answer your query.
- 🌱 URL discovery: AsyncUrlSeeder (sitemaps, Common Crawl) and DomainMapper; prefetch=True finds URLs 5 to 10 times faster.
- 🚀 Dynamic pages: run JavaScript, wait for elements, scroll the full page (scanfullpage) for infinite scroll and lazy images.
- 📸 Screenshots and PDFs of any page.
- 🖼️ Media and links: images, audio, video, srcset, internal and external links, iframes, metadata.
- 📂 Raw HTML and local files: raw: and file://.
- 🛠️ Hooks at every step of a crawl.
- 💾 Caching to skip repeated fetches.
- ⚡ Many URLs at once: arunmany with a memory-adaptive dispatcher.
- 🔐 Secure by default: every endpoint needs your CRAWL4AIAPITOKEN.
- 🧰 REST API: /md, /html, /crawl, /crawl/stream, /screenshot, /pdf, /executejs.
- 🤖 MCP: connect Claude Code and other agents to your own server.
- 📊 Monitoring dashboard and playground, a browser pool with pre-warmed pages.

## README başlıkları (içerik haritası)

- Crawl4AI
  - Cloud quickstart
  - Run Crawl4AI yourself
    - Which one?
  - ✨ Features
  - 🛠️ Installation
  - 🔬 Advanced usage examples
  - 📖 Documentation
  - 🤝 Contributing
    - Attribution Requirements
  - 🗾 Mission
  - 💖 Support Crawl4AI
    - 🤝 Strategic Partners
  - 📧 Contact

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/unclecode__crawl4ai/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile unclecode/crawl4ai`
