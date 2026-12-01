# freestylefly/awesome-gpt-image-2

> Prompt as Code | GPT Image 2 / 2.5 提示词与案例库，530+ 个案例、20+ 套工业级模板与可复用 Skills，新增 2.5 同提示词对比专区，附完整提示词与生成记录，持续更新。

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-23 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/freestylefly/awesome-gpt-image-2 |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Derleme liste |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `0999cbfa1f860086db384602ee5ee5485671cb58` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 36.136 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 232.3 MB |
| Son push | 2026-11-23 |
| Konular | agents, ai-image-generation, chatgpt, dsh-plugin, gpt-image-2, image-prompts, prompt-as-code, prompt-engineering, skills, workflow-automation |
| Kopya | 13 dosya, 1.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Explore the 2.5 spotlight: learn about Sunburst and Flare, then explore a shared-prompt comparison with a draggable divider, side-by-side view, image enlargement, and generation se

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Install for Agent Skills**

```bash
npx skills add freestylefly/awesome-gpt-image-2 --skill gpt-image-2-style-library --agent claude-code codex --global --yes --copy
```

**Quick Install for Agent Skills**

```bash
npx skills add freestylefly/awesome-gpt-image-2 --global --all --copy
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Sunburst: image generation and precise editing.
- Flare: fast, high-quality everyday image generation.
- 4 real recreations: #532 lemon campaign, #527 Rio diorama, #523 Manhattan watercolor, and #510 Bichon Shop icon. Each preserves its original gallery image and uses the full gallery
- 🧱 Atomic schema: split subjects, lighting, materials, layout, and visual details into composable parts
- ⚙️ Workflow friendly: designed for agents, scripts, and automation systems
- 🧬 Structured control: improve controllability for layout, copy, and information hierarchy
- Full case gallery
- Gallery Part 1: cases 1-165
- Gallery Part 2: cases 166-550
- Industrial prompt templates and pitfalls guide
- Agent skill: GPT-Image2 Style Library
- Full disclaimer
- Apply supabase/migrations/202605090001usercredits.sql to the Supabase project.
- Apply supabase/migrations/202605090002authpolicylints.sql to add the shared setupdatedat trigger helper and the select-own RLS policies for profiles, credit transactions, and gener
- Apply supabase/migrations/20260509061039fixgenerationusageambiguouscolumns.sql to replace reservegenerationusage with the version that qualifies its column references.
- Apply supabase/migrations/20260509090000membershipbilling.sql to add membership plans, credit packs, Stripe order records, and credit adjustment RPCs.
- Apply supabase/migrations/20260509091500membershipplanindex.sql to index usermemberships.planid.
- Apply supabase/migrations/20260512090000googleaccountcenter.sql to add account usage summaries and forced credit charging for super admins.
- Apply supabase/migrations/20260512143000pricingadminmetrics.sql to update the $5 / 300 credits catalog and add admin dashboard metrics.
- Apply supabase/migrations/20260513095141adminmetricscharts.sql to index the profiles.createdat and usermemberships.createdat timestamps the admin metrics charts group by.

## README başlıkları (içerik haritası)

    - Prompt as Code | GPT-Image2 Industrial Prompt Engine & Template Library, 500+ Reverse-Engineered Cases, 20+ Industrial Templates
  - GPT Image 2.5 Spotlight
  - 🌐 Visual Website
  - Community 交流群
  - ⚡️ Project Vision
  - 📖 Quick Links
  - 🗂️ Category Overview
    - 🖼️ Case Album
      - 🖼️ Full Gallery
      - ⭐ Latest Additions
    - 🧩 Prompt Template Categories
  - 🤖 Agent Skill
    - Quick Install for Agent Skills
    - Claude Code Plugin Marketplace
    - npm CLI
  - 🔐 Website Auth & Generation
  - 🖼️ Featured Cases
    - Case 1: Infographic Visualization
    - Case 2: Social Media Interface Screenshot
    - Case 6: Illustration Art
    - Case 17: Interaction Design Diagram
    - Case 166: Twelve Gold Saints Card Set
    - Case 310: Snack Brand Technical Breakdown
    - Canghe Original Tests
    - Latest Community Additions
  - 🧩 Template Entry
  - 🚀 How To Use This Repository
  - 📄 Notes & Disclaimer
  - Disclaimer

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/freestylefly__awesome-gpt-image-2/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile freestylefly/awesome-gpt-image-2`
