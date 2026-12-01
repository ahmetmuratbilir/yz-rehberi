# AienTech/dossier

> A self-hosted job search and resume builder app that writes tailored resumes and cover letters from your profile.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-23 · lisans AGPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/AienTech/dossier |
| Dal | [07-web-seo-pazarlama](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `f0f70f51fcd717604348bc5181bff07d5e80cf80` (2026-11-26) |
| Lisans | AGPL-3.0 |
| Yıldız | 5.504 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 30.0 MB |
| Son push | 2026-11-23 |
| Konular | caprover, cover-letter, docker, job-application-tracker, job-search, llm, local-llm, nextjs, ollama, postgresql, resume, self-hosted, typescript |
| Kopya | 1256 dosya, 20.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Your job search, on your own server: one profile, a tailored resume and cover letter for every job, and every application tracked from draft to offer.

## Hangi işte kullanılır?

- [11.9 · Özgeçmiş (CV) ve iş başvurusu hazırlamak](../../11-gunluk-isler/GOREVLER.md#k11-9)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- Profile: basics, skills and languages, experience and volunteering, projects, education, certifications, publications and references, in the order you choose, with a strength meter
- Base resume: twelve themes and a theme builder, previewed live and printed to PDF on the server. Duplicate themes, or share them as files.
- Positions: search postings near your city, or anywhere you choose, on every portal you switch on at once: JSearch (LinkedIn, Indeed and more), Adzuna, FreeHire (company career page
- Startups: startups that are hiring, from YC startups' job posts and Hacker News' monthly “Who is hiring?” thread, kept to the ones that hire where you live or remotely from your co
- Job agent (optional): save up to three named searches and run the enabled ones once a day, in order. It skips what you've seen, scores the new postings against your profile and kee
- New application: paste a posting; Dossier pulls out the details and requirements, matches them against your profile, and writes a tailored resume and cover letter in the tone you p
- Never invents experience: drafts only use facts from your profile. What the posting asks for and your profile doesn't have is shown as a gap, not made up.
- Refine: ask for changes in a chat, edit or regenerate any part (every part of the cover letter too: sender, date, recipient, greeting and sign-off, written in the letter's language
- Send: an email to go with each application, to whoever the posting says to send it to, ready to copy or open in your mail app, with the resume and cover letter PDFs to attach. Edit
- MCP connector (optional): use Dossier from Claude, on claude.ai, in the Desktop and mobile apps or in Claude's command-line app, on your own Claude plan, or from another MCP app su
- Gmail and Calendar (optional): connect your Google account to send an application from your own address with its PDFs attached, see employers' replies next to each application, hav
- Track: a board and a table of every application, and a dashboard with your funnel (last 30 days, 90 days or all time), a week-by-week chart, what's worth a look next, upcoming inte
- Your data: export and import everything as one file, nightly backups, and Delete everything.

## README başlıkları (içerik haritası)

- Dossier
  - Demo
  - Features
  - Screenshots
  - Run it on your computer
  - Self-hosting
  - Documentation
  - Community
  - Known limitations
  - Performance and sizing
  - Security
  - Development

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/07-web-seo-pazarlama/AienTech__dossier/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile AienTech/dossier`
