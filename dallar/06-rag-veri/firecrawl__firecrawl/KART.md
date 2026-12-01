# firecrawl/firecrawl

> Knowledge infrastructure to make your agents smarter. Search, scrape and access 550+ data providers through one API.

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.1) · son güncelleme 2026-11-26 · lisans AGPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/firecrawl/firecrawl |
| Dal | [06-rag-veri](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `68291b7a8c27d60b848a58f26e271be808912735` (2026-11-26) |
| Lisans | AGPL-3.0 |
| Yıldız | 210.044 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 190.5 MB |
| Son push | 2026-11-26 |
| Konular | ai, ai-agents, ai-crawler, ai-scraping, ai-search, crawler, data-extraction, html-to-markdown, llm, markdown, scraper, scraping, web-crawler, web-data, web-data-extraction, web-scraper, web-scraping, web-search, webscraping |
| Kopya | 1491 dosya, 13.7 MB; 2 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.1**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

src="https://raw.githubusercontent.com/firecrawl/firecrawl/main/img/firecrawllogo.png"

## Hangi işte kullanılır?

- [06.2 · Web'den veri toplamak](../../06-rag-veri/GOREVLER.md#k06-2)
- [07.6 · Rakip analizi](../../07-web-seo-pazarlama/GOREVLER.md#k07-6)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Firecrawl Local. Run Firecrawl on your own machine as one binary that turns websites into clean markdown, plugs into your AI agent as an MCP server and serves the Firecrawl API on 
- Firecrawl Cloud. Use the hosted service at firecrawl.dev for everything Local does at scale with nothing to run, plus search and the 550+ data providers in Firecrawl Alexandria for
- Self-hosting. Deploy the full Firecrawl server from apps/api with its own queues, workers and databases on your own infrastructure.
- Works on the real web. Covers 96% of the web, including JS-heavy pages and dynamic apps (see benchmarks).
- Fast. P95 latency of 3.4s across millions of pages, built for real-time AI agents and dynamic apps.
- LLM-ready output. Clean markdown, structured JSON, screenshots and more, so your AI agents spend fewer tokens.
- Firecrawl Skills Catalog, installed with npx skills add firecrawl/skills
- Firecrawl CLI
- Firecrawl MCP
- Documentation
- API Reference

## README başlıkları (içerik haritası)

- 🔥 Firecrawl
  - Firecrawl Local
    - Add it to your AI agent
    - Run the Firecrawl API on localhost
  - What runs where
  - Firecrawl Cloud
    - Search
    - Scrape
    - Interact
    - Agent
    - Crawl
    - Map
    - Batch Scrape
    - Alexandria
    - Connect your AI agent
    - SDKs
      - Python
      - Node.js
      - More languages
    - Integrations
    - Resources
  - Self-hosting
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/firecrawl__firecrawl/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile firecrawl/firecrawl`
