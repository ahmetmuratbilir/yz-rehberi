# garrytan/gstack

> Use Garry Tan's exact Claude Code setup: 23 opinionated tools that serve as CEO, Designer, Eng Manager, Release Manager, Doc Engineer, and QA

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.9) · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/garrytan/gstack |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `e6dd567349e85506127c2f4cf69a0392923c032c` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 142.669 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 279.6 MB |
| Son push | 2026-11-26 |
| Konular | — |
| Kopya | 72 dosya, 2.0 MB; 416 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.9**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

gstack turns Claude Code (and other coding agents) into a virtual engineering team: a CEO who rethinks the product, an eng manager who locks architecture, a designer who catches AI

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Founders and CEOs — especially technical ones who still want to ship
- First-time Claude Code users — structured roles instead of a blank prompt
- Tech leads and staff engineers — rigorous review, QA, and release automation on every PR
- A whole team's judgment for one builder. Product, design, engineering, QA, security and release reviews, each from a specialist role.
- A second look before you merge. /review reads your diff for the kinds of bugs tests tend to miss, like race conditions, N+1 queries and broken trust boundaries.
- The evidence on every PR. /gstack-ship puts the tests it ran, the review and their results on the pull request, so you can see what was checked before you merge.
- Free, open and portable. MIT-licensed, and it runs on Claude Code and the other major coding agents.
- Install gstack (two pastes, about 30 seconds of setup; see below).
- Run /office-hours and describe what you're building. It pushes back on your framing and writes a design doc the other skills read.
- Run /review on any branch with changes. It reads the diff for bugs that tests tend to miss, fixes the obvious ones and asks you about the rest.
- Run /qa on your staging URL, or on an isolated local API, CLI, job or webhook. It opens a real browser, reproduces bugs and fixes them.

## README başlıkları (içerik haritası)

- gstack
  - What gstack is for
  - Quick start
  - Install — about 30 seconds
    - Step 1: Install on your machine
    - Step 2: Team mode — auto-update for shared repos (recommended)
    - Other AI Agents
  - See it work
  - The sprint
    - Which review should I use?
    - Power tools
  - GBrain — persistent knowledge for your coding agent
  - gstack on Capy
  - Platform notes
  - Docs
  - Privacy & Telemetry
  - Troubleshooting

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/garrytan__gstack/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile garrytan/gstack`
