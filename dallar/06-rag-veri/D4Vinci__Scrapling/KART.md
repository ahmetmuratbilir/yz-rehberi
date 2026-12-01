# D4Vinci/Scrapling

> 🕷️ The BEST Web Scraping framework that handles everything from a single request to a full-scale crawl! Don't be shy, join here: https://discord.gg/EMgGbDceNQ and follow here for daily tips and tricks: https://x.com/Scrapling_dev

**Durum: Karantina** · Bot korumasını atlatma özellikleri: site şartları ve hukuki risk · son güncelleme 2026-11-26 · lisans BSD-3-Clause · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/D4Vinci/Scrapling |
| Dal | [06-rag-veri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Bot korumasını atlatma özellikleri: site şartları ve hukuki risk |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `938867232230fb7b164fa97211497c204fa2e167` (2026-11-26) |
| Lisans | BSD-3-Clause |
| Yıldız | 105.792 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 15.7 MB |
| Son push | 2026-11-26 |
| Konular | ai, ai-scraping, automation, crawler, crawling, crawling-python, data, data-extraction, mcp, mcp-server, playwright, python, scraping, selectors, stealth, web-scraper, web-scraping, web-scraping-python, webscraping, xpath |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.7**, karar: **Dikkatli**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

Effortless Web Scraping for the Modern Web

## Hangi işte kullanılır?

- [06.2 · Web'den veri toplamak](../../06-rag-veri/GOREVLER.md#k06-2)

## Özellikler (README'den otomatik)

- Fetch & interact: Fast HTTP requests, stealth browsers, JavaScript rendering, Cloudflare Turnstile/Interstitial handling, persistent sessions, and background API capture.
- Parse & extract: CSS, XPath, text and regex search, adaptive element tracking, similar-element matching, and clean Markdown output.
- Crawl & export: Concurrent spiders, proxy rotation, retries, AutoThrottle, pause/resume, streaming, ready-made templates, and JSON/JSONL/CSV/XML exports.
- Scrape with AI or from your terminal: An MCP server for AI agents to browse and extract data, an Agent Skill, CLI commands, and an interactive shell.
- 🕷️ Scrapy-like Spider API: Define spiders with starturls, async parse callbacks, and Request/Response objects.
- ⚡ Concurrent Crawling: Configurable concurrency limits, per-domain throttling, and download delays.
- 🔄 Multi-Session Support: Unified interface for HTTP requests, and stealthy headless browsers in a single spider - route requests to different sessions by ID.
- 💾 Pause & Resume: Save pending requests and seen URLs with crawldir. Press Ctrl+C to stop gracefully and restart with the same directory.
- 📡 Streaming Mode: Stream scraped items as they arrive via async for item in spider.stream() with real-time stats - ideal for UI, pipelines, and long-running crawls.
- 🛡️ Blocked Request Detection: Automatic detection and retry of blocked requests with customizable logic.
- 🚦 AutoThrottle: Stop guessing delays. The spider tunes the delay of each domain on its own from how fast the website responds, then doubles it (or waits what Retry-After asks) when
- 🤖 Robots.txt Compliance: Optional robotstxtobey flag that respects Disallow, Crawl-delay, and Request-rate directives with per-domain caching.
- 🧪 Development Mode: Cache responses to disk on the first run and replay them on subsequent runs - iterate on your parse() logic without re-hitting the target servers.
- 🧩 Ready-made Spider Templates: Skip the boilerplate with CrawlSpider for rule-based link following, SitemapSpider for sitemap/robots.txt-driven crawls, XMLFeedSpider/CSVFeedSpider 
- 🔗 Link Extraction: A standalone LinkExtractor primitive with allow/deny patterns, domain filters, CSS/XPath scoping, extension filtering, and canonicalization - use it inside the t
- 📦 Built-in Export: Export results through hooks and your own pipeline or the built-in JSON/JSONL/CSV/XML exporters with result.items.tojson(), tojsonl(), tocsv(), and toxml().
- HTTP Requests: Fast and stealthy HTTP requests with the Fetcher class. Can impersonate browsers' TLS fingerprint, headers, and use HTTP/3.
- Dynamic Loading: Fetch dynamic websites with full browser automation through the StealthyFetcher class supporting Playwright's Chromium and Google's Chrome.
- Anti-bot Bypass: Advanced stealth capabilities with StealthyFetcher and fingerprint spoofing. Can easily bypass all types of Cloudflare's Turnstile/Interstitial with automation.
- Session Management: Persistent session support with FetcherSession and StealthySession classes for cookie and state management across requests.
- Proxy Rotation: Built-in ProxyRotator with cyclic or custom rotation strategies across all session types, plus per-request proxy overrides.
- Domain & Ad Blocking: Block requests to specific domains (and their subdomains) or enable built-in ad blocking (~3,500 known ad/tracker domains) in browser-based fetchers.
- DNS Leak Prevention: Optional DNS-over-HTTPS support to route DNS queries through Cloudflare's DoH, preventing DNS leaks when using proxies.
- Remote Browsers: Instead of launching a browser locally, connect to one that's already running through CDP with cdpurl, whether it's on the same machine, another host, or a managed
- Background API Capture: Enable recordrequests=True on a browser session, then search its saved responses with session.network.search(limit=None). Read API data and HTTP errors acro
- Async Support: Complete async support across all fetchers and dedicated async session classes.
- 🔄 Smart Element Tracking: Relocate elements after website changes using intelligent similarity algorithms.
- 🎯 Smart Flexible Selection: CSS selectors, XPath selectors, filter-based search, text search, regex search, and more.
- 🔍 Find Similar Elements: Automatically locate elements similar to found elements.
- 🤖 MCP Server: Let AI chatbots and agents (Claude/Cursor/etc) scrape through Scrapling with HTTP requests, browser actions, screenshots, saved login state, and background API respon

## README başlıkları (içerik haritası)

  - What you can do with Scrapling
  - Key Features
    - Spiders - A Full Crawling Framework
    - Advanced Websites Fetching with Session Support
    - Parsing and Data Extraction
    - AI Features
    - High-Performance & battle-tested Architecture
    - Developer/Web Scraper Friendly Experience
  - Getting Started
    - Basic Usage
    - Spiders
    - Advanced Parsing & Navigation
    - Async Session Management Examples
  - CLI & Interactive Shell
  - Performance Benchmarks
    - Text Extraction Speed Test (5000 nested elements)
    - Element Similarity & Text Search Performance
  - Installation
    - Optional Dependencies
    - Docker
  - Contributing
  - Disclaimer

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/D4Vinci__Scrapling/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile D4Vinci/Scrapling`

> **Uyarı:** Bot korumasını atlatma özellikleri: site şartları ve hukuki risk. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
