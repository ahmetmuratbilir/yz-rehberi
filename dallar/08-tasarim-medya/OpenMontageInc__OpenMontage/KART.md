# OpenMontageInc/OpenMontage

> World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent skill and production-knowledge files. Turn your AI coding assistant into a full video production studio.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-16 · lisans AGPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/OpenMontageInc/OpenMontage |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `2e003e65fa99a0f329478a2c1cdcf26bc481933a` (2026-11-26) |
| Lisans | AGPL-3.0 |
| Yıldız | 83.344 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 76.5 MB |
| Son push | 2026-11-16 |
| Konular | agent, agentic-ai, ai, claude, copilot, cursor, elevenlabs, ffmpeg, flux, image-generation, open-source, openai, python, remotion, stable-diffusion, text-to-speech, text-to-video, video-generation, video-production |
| Kopya | 2281 dosya, 29.0 MB; 4 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

English | Português (Brasil) | Español | 简体中文

## Hangi işte kullanılır?

- [08.4 · Kısa video üretmek](../../08-tasarim-medya/GOREVLER.md#k08-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install & Run**

```bash
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage
make setup
```

**Install & Run**

```text
"Make a 60-second animated explainer about how neural networks learn"
```

**Install & Run**

```text
"Make a 75-second documentary montage about city life in the rain. Use real footage only, no narration, elegiac tone, with music."
```

## Özellikler (README'den otomatik)

- 10+ production pipelines — explainers, talking heads, screen demos, cinematic trailers, animations, podcasts, localization, documentary montages, character animation, and more
- 100+ production tools — spanning video generation, image creation, text-to-speech, music, audio mixing, subtitles, enhancement, and analysis
- 60+ provider integrations — cloud APIs, local models, stock libraries, open archives, and production runtimes behind one scored selection layer
- 700+ agent skill and production-knowledge files — pipeline directors, creative techniques, quality checklists, and deep technology knowledge packs that teach the agent how to use e
- Reference-driven creation — paste a video you like and the agent turns it into a grounded, differentiated production plan instead of forcing you to invent the perfect prompt from s
- Real-footage documentary creation without paid video models — build actual edited videos from free/open motion footage and archival sources, not just Ken Burns over images
- Live web research built in — before writing a single word of script, the agent runs 15-25+ web searches across YouTube, Reddit, news sites, and academic sources to ground your vide
- Both free/local AND cloud providers — every capability supports open-source local alternatives alongside premium APIs. Use what you have.
- No vendor lock-in — swap providers freely. The scored selector ranks every provider across 7 dimensions (task fit, output quality, control, reliability, cost efficiency, latency, c
- Production-grade quality gates — delivery promise enforcement blocks slideshow-looking renders, pre-compose validation catches broken plans before wasting GPU time, and mandatory p
- Budget governance built in — cost estimation before execution, spend caps, per-action approval thresholds. No surprise bills.

## README başlıkları (içerik haritası)

- OpenMontage
  - Start From A Video You Already Love
  - Watch It Happen — The Backlot Living Storyboard
  - Quick Start
    - Prerequisites
    - Install & Run
    - If You're An OpenClaw Agent Reading This, Congratulations: You Probably Passed The Turing Test
    - Add API Keys (optional — more keys = more tools)
  - What You Get With Zero API Keys
  - Try These Prompts
    - Start from a reference video
    - Zero keys needed
    - Free real-footage documentary path
    - With an image/video provider configured (~$0.15–$1.50)
    - Full setup (~$1–$3)
  - Pipelines
  - Why OpenMontage?
  - How It Works
  - Architecture
    - Three-Layer Knowledge Architecture
  - Supported Providers
  - Style System
  - Platform Output Profiles
  - Production Governance
    - Quality Gates
    - Scored Provider Selection
    - Decision Audit Trail
    - Budget Controls
  - Agent Compatibility
  - Contributing
    - Adding a New Tool
    - Adding a New Pipeline
    - Join the Community
  - Contact
  - Testing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/OpenMontageInc__OpenMontage/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile OpenMontageInc/OpenMontage`
