# zubair-trabzada/geo-seo-claude

> GEO-first SEO skill for Claude Code. Comprehensive AI search optimization for any website — citability scoring, AI crawler analysis, brand authority, schema markup, platform-specific optimization, and PDF reports.  If you want learn how to sell this to real businesses, check out the skool community

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.7) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/zubair-trabzada/geo-seo-claude |
| Dal | [07-web-seo-pazarlama](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 11.859 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.4 MB |
| Son push | 2026-11-25 |
| Konular | — |
| Kopya | 71 dosya, 0.6 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.7**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

GEO-first, SEO-supported. Optimize websites for AI-powered search engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) while maintaining traditional SEO foundations.

## Hangi işte kullanılır?

- [07.5 · YZ cevap motorlarında görünürlük (GEO)](../../07-web-seo-pazarlama/GOREVLER.md#k07-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**One-Command Install (macOS/Linux)**

```bash
curl -fsSL https://raw.githubusercontent.com/zubair-trabzada/geo-seo-claude/main/install.sh | bash
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Manual Install**

```bash
git clone https://github.com/zubair-trabzada/geo-seo-claude.git
cd geo-seo-claude
./install.sh
```

**Uninstall**

```bash
./uninstall.sh
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Python 3.10+ (on Debian/Ubuntu also python3-venv)
- Claude Code CLI
- Optional: uv — if present, the installer uses it for a faster dependency install
- Optional: Playwright (for screenshots)
- Discovery — Fetches homepage, detects business type, crawls sitemap
- Parallel Analysis — Launches 5 subagents simultaneously:
- AI Visibility (citability, crawlers, llms.txt, brand mentions)
- Platform Analysis (ChatGPT, Perplexity, Google AIO readiness)
- Technical SEO (Core Web Vitals, SSR, security, mobile)
- Content Quality (E-E-A-T, readability, freshness)
- Schema Markup (detection, validation, generation)
- Synthesis — Aggregates scores, generates composite GEO Score (0-100)
- Report — Outputs prioritized action plan with quick wins
- GEO Agencies — Run client audits and generate deliverables
- Marketing Teams — Monitor and improve AI search visibility
- Content Creators — Optimize content for AI citations
- Local Businesses — Get found by AI assistants
- SaaS Companies — Improve entity recognition across AI platforms
- E-commerce — Optimize product pages for AI shopping recommendations
- Video walkthroughs — Step-by-step setup, running audits, reading results

## README başlıkları (içerik haritası)

  - Why GEO Matters (2026)
  - Quick Start
    - One-Command Install (macOS/Linux)
    - Manual Install
    - Windows (Git Bash)
    - Requirements
    - Isolated install
  - Commands
  - Architecture
  - Data Storage
  - How It Works
    - Full Audit Flow
    - Scoring Methodology
  - Key Features
    - Citability Scoring
    - AI Crawler Analysis
    - Brand Mention Scanning
    - Platform-Specific Optimization
    - llms.txt Generation
    - Client-Ready Reports
  - Use Cases
  - Uninstall
  - Want to Turn This Into a Business?
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/07-web-seo-pazarlama/zubair-trabzada__geo-seo-claude/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile zubair-trabzada/geo-seo-claude`
