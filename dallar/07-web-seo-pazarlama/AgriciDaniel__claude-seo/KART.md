# AgriciDaniel/claude-seo

> Universal SEO skill for Claude Code. 26 sub-skills + 19 sub-agents covering technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness (Lighthouse Agentic Browsing, WebMCP, llms.txt), backlinks, local SEO, e-commerce, international SEO, Google APIs, and PDF/Excel reporting. 9 optional extensions for live SEO data.

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.7) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/AgriciDaniel/claude-seo |
| Dal | [07-web-seo-pazarlama](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `c067311b497eff49110b73d4be33bdd3d7e6b40d` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 32.426 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 9.7 MB |
| Son push | 2026-11-25 |
| Konular | ai, ai-seo, claude-code, claude-code-skill, marketing-automation, open-source, seo |
| Kopya | 607 dosya, 8.3 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.7**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

Free, open-source SEO audits inside Claude Code. Rank higher in Google and get cited by AI search.

## Hangi işte kullanılır?

- [07.1 · Anahtar kelime analizi](../../07-web-seo-pazarlama/GOREVLER.md#k07-1)
- [07.2 · Teknik SEO denetimi](../../07-web-seo-pazarlama/GOREVLER.md#k07-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@agricidaniel-claude-seo
/seo setup
```

**Install**

```bash
git clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
bash claude-seo/install.sh
```

**Install**

```bash
curl -fsSL https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/install.sh > install.sh
cat install.sh        # review before running
bash install.sh
rm install.sh
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Technical SEO. Crawlability, indexing, sitemaps, robots.txt, redirects, page speed and Core Web Vitals.
- Content quality. E-E-A-T (experience, expertise, authority and trust), thin pages and topic coverage.
- Structured data. Finds, validates and writes Schema.org markup for rich results.
- AI search (GEO). How likely Google AI Overviews, AI Mode, ChatGPT, Perplexity and Gemini are to cite your pages.
- Local and e-commerce SEO. Google Business Profile, reviews, map pack, product pages and international sites.
- SEO agencies that want weekly audits for every client instead of quarterly ones, with change monitoring to catch problems in between.
- In-house SEO teams at SaaS, publishing and e-commerce companies that want a second pair of eyes before every review, AI search included.
- Freelance SEO consultants who want to run an audit on the first call and show a real score and the top fixes before writing a proposal.
- It learns your site. Claude SEO detects the type of business (SaaS, local, e-commerce, publisher or agency) and adjusts its checks.
- The team fans out. Up to 17 specialist agents audit the site in parallel: technical, content, schema, speed, AI search and more.
- You get a plan, not a pile of warnings. Findings are scored and sorted into a prioritized action plan. Each recommendation says what it is based on, what it depends on and how you 
- Banana: AI images for SEO, from social previews to blog heroes (Claude Banana)
- SE Ranking: your share of voice in ChatGPT, Gemini, Perplexity and Google AI answers
- Profound: tracks when AI models cite your site
- Bing Webmaster: Bing data plus instant IndexNow submission
- Unlighthouse: Lighthouse scores for every page of your site
- Shopify Crawler Access: a complete, sitemap-driven crawl of a Shopify store you

## README başlıkları (içerik haritası)

- Claude SEO
  - See it in action
  - Real results
  - Meet the team
  - Commands
  - Pricing
  - How an audit works
  - Install
  - FAQ
  - Extensions
  - More from the same family
  - Author

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/07-web-seo-pazarlama/AgriciDaniel__claude-seo/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile AgriciDaniel/claude-seo`
