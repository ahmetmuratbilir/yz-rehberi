# Leonxlnx/taste-skill

> Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.9) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Leonxlnx/taste-skill |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `d1a2bb41d927083ac7118f60cfc9cdf711810ea0` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 121.567 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 104.4 MB |
| Son push | 2026-11-25 |
| Konular | agent-skills, ai-agents, anti-slop, claude-code, codex, cursor, design-system, frontend, landing-page, ui-design, web-design |
| Kopya | 31 dosya, 0.5 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.9**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

SerpApi · SerpApi is the world's leading provider of search data, pioneering APIs that turn search engine results into structured, developer-ready information.

## Hangi işte kullanılır?

- [08.1 · Arayüz ya da landing page tasarlamak](../../08-tasarim-medya/GOREVLER.md#k08-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```

**Install**

```text
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

**Install**

```bash
codex plugin marketplace add Leonxlnx/taste-skill
codex plugin add taste-skill@taste-skill
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Deal tokens and layout. scripts/start.mjs deals a palette made for the trade and a Google Fonts pairing for the page kind (library/palettes.json, library/type.json), and assets/lay
- Start from one system. assets/starter.html, assets/system.css and assets/layout/layout.css enforce one section per screen at desktop (1440x900), equal left and right content edges,
- Show real product UI and real photographs. Software and tech pages populate lit feature cards (assets/ui/cards.css) with rewritten HTML UI fragments (assets/ui/) and node-and-line 
- Keep effects for tech and gaming pages. Shader grounds (scripts/effects.mjs), scroll scenes (assets/scenes/) and procedural 3D prints (assets/objects/) are dealt only on software, 
- Check in a real browser over HTTP. scripts/consistency.mjs, assets/layout/check.mjs, scripts/perf.mjs and scripts/shoot.mjs render the built page in headless Chrome across 1440, 10

## README başlıkları (içerik haritası)

  - Install
  - How 2.5 works
  - The tools
  - Moved skills
  - Common Questions
  - Support the project
    - Open Source Supporters

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Leonxlnx__taste-skill/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Leonxlnx/taste-skill`
