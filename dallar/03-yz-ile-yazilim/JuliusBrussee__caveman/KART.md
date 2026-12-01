# JuliusBrussee/caveman

> why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller tool output, every original recoverable.

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan* (4.0) · son güncelleme 2026-11-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/JuliusBrussee/caveman |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 3 · Sıkıştırma |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `47c61be2d10a354f0c5cbe2b90959d24c06b16c6` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 122.867 (26 Kasım 2026) |
| Dil | Go |
| Upstream boyutu | 22.7 MB |
| Son push | 2026-11-24 |
| Konular | ai, anthropic, caveman, claude, claude-code, llm, meme, prompt-engineering, skill, tokens |
| Kopya | 1885 dosya, 22.7 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.0**, karar: **Seçici kullan***. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

21% less than Codex per solved task on Terminal-Bench 4. Same model on both sides.

## Hangi işte kullanılır?

- [03.5 · Claude Code'da token harcamasını düşürmek](../../03-yz-ile-yazilim/GOREVLER.md#k03-5) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
npx @caveman-ai/cli@latest
```

## Özellikler (README'den otomatik)

- The skill runs on your machine and sends nothing. One exception: /caveman-compress sends the file you compress to your configured model provider.
- The CLI sends usage stats by default: commands run, token counts, caveman-blocks commands and usage counts, a random install ID, OS, and IP. Never your prompts, code, file paths, o
- Auto, only once you sign in and pick it: each ask sends Caveman Cloud your latest ask (with whatever your agent attaches to it, such as CLAUDE.md, memory or @-mentioned files), the
- Where requests go: from your machine to your provider, or to another provider you added with caveman providers add, on your own key. Only a request routed to a Caveman Cloud model 

## README başlıkları (içerik haritası)

  - New: Caveman Code. Free.
    - 21% cheaper
    - Level
- why many token when few do trick
    - 33.2% fewer
    - 0.46×
    - 397 → 76
    - 1.4 to 2.4× cheaper
  - Install
  - Six rocks, one install
  - Proof
  - Say less: the caveman voice
  - Read less: 33.2% fewer input tokens
  - Auto: 0.46x the cost of Opus at xhigh (interim)
  - Blocks: code mode, script written once
  - Smaller rocks
  - Commands
  - Caveman Cloud
  - In the wild
  - Privacy

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/JuliusBrussee__caveman/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile JuliusBrussee/caveman`
