# pbakaus/impeccable

> The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships.

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.1) · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/pbakaus/impeccable |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `9e460a87ef338ee9d12c7beed8fedc597a5af5f7` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 116.898 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 911.4 MB |
| Son push | 2026-11-26 |
| Konular | agent-skills, ai, anti-slop, design, slop |
| Kopya | 125 dosya, 2.0 MB; 1236 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.1**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, and catch AI slop before it ships.

## Hangi işte kullanılır?

- [08.1 · Arayüz ya da landing page tasarlamak](../../08-tasarim-medya/GOREVLER.md#k08-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
npx impeccable install
```

**Installation**

```bash
git submodule add https://github.com/pbakaus/impeccable vendor/impeccable
npx impeccable link --source=vendor/impeccable --providers=claude,cursor
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Words for what you want. "Make it pop" leaves your agent to guess. /impeccable bolder the pricing cards loads a playbook written for that one move and points it at one target.
- A reviewer. critique scores the design against usability heuristics and ranks what to fix first. audit checks accessibility, performance, theming, and responsive behavior, with fin
- A slop detector. 62 deterministic rules flag the tells above, plus quality problems like cramped padding and skipped headings. No LLM, no API key.
- A manual copy skips the design hook and subagents. Run npx impeccable install to get them; it writes each tool's hook pointing at the right skill path.
- OpenCode also needs .opencode/commands/impeccable.md copied into your project's .opencode/commands/ to provide /impeccable.
- Hermes asks you to trust project-local skills once: run hermes skills trust from the project root. Global installs need no trust step.
- Cursor and Gemini CLI may need Agent Skills enabled in settings. See the Cursor and Gemini CLI skills docs.
- Restart Trae after copying.
- impeccable install and update manage a DeepSeek Harness global copy only when DSHHOME is inside your home directory.
- Muse is user-scope only: copy workspace/custom-skills/impeccable into ~/workspace/custom-skills/. Consumer Muse exposes no native lifecycle hooks or subagent files for installers t
- Issues for bugs, questions, and ideas. Outside contributions start with an issue; see DEVELOP.md.
- Changelog for what shipped.
- Follow @pbakaus for release notes and new rules.

## README başlıkları (içerik haritası)

- Impeccable
  - Why
  - How it works
    - 24 commands
    - Live mode
  - Three ways to run the detector
  - Installation
  - Project files and git
  - Good to know
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/pbakaus__impeccable/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile pbakaus/impeccable`
