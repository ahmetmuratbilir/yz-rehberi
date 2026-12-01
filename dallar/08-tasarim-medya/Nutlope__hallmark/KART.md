# Nutlope/hallmark

> Anti-AI-slop design skill for Claude Code, Cursor, and Codex.

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.4) · son güncelleme 2026-11-11 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Nutlope/hallmark |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 61.101 (26 Kasım 2026) |
| Dil | CSS |
| Upstream boyutu | 228.0 MB |
| Son push | 2026-11-11 |
| Konular | — |
| Kopya | 107 dosya, 0.7 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.4**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

A design skill for Claude Code, Codex, Cursor and OpenCode that refuses to look AI-generated.

## Hangi işte kullanılır?

- [08.1 · Arayüz ya da landing page tasarlamak](../../08-tasarim-medya/GOREVLER.md#k08-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```text
npx skills add nutlope/hallmark -g
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Fifty themes. Each is a material (paper, type, colour, surfaces, its own components and texture) with a picture of a finished page, and the build lays out its own page in it.
- Built from the job. A booking page books, a shop sells, a newsletter subscribes: the action sits where the category puts it, and the page ends on it.
- Custom. Ask for a custom page and Hallmark designs from your prompt alone, under the same rules and checks.
- Your real product. Point it at a URL, a dev server or an app and it captures the screenshots itself.
- Real photographs. 755 openly licensed photos, picked per subject and credited on the page.
- Redesign and audit. /hallmark redesign rebuilds a page and keeps its content and wiring; /hallmark audit only reports.
- Pre-flight reads the project (fonts, palette, framework, a locked design.md) and asks once for the material: photos, screenshots, real numbers. Nothing is invented.
- scripts/theme.mjs deal offers three themes that fit the prompt and clear the log; draw deals the page's anatomy from its job.
- The hero is built alone, rendered and reviewed cold before the rest of the page exists.
- scripts/sloplint.mjs --render checks the page at eight widths, then a subagent reviews it with fresh eyes.
- One harness only: npx skills add nutlope/hallmark -g --agent claude-code (or codex, opencode, cursor, github-copilot).
- As a Claude Code plugin: /plugin marketplace add nutlope/hallmark, then /plugin install hallmark@hallmark (invoked as /hallmark:hallmark).
- From a clone: node skills/hallmark/scripts/install.mjs validates every theme and reference before it copies; install-hook.mjs adds an edit-time Floor check to Claude Code.
- Lint any page: node skills/hallmark/scripts/sloplint.mjs --render.
- If it does not fire on its own, name it: use hallmark to build ....

## README başlıkları (içerik haritası)

- Hallmark
  - New in v2
  - Themes
  - Custom
  - How a build runs
  - Redesign
  - Install
  - Inspired by

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Nutlope__hallmark/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Nutlope/hallmark`
