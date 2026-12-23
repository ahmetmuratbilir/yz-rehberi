# rtk-ai/rtk

> CLI proxy that reduces LLM token consumption by 60-90% on common dev commands. Single Rust binary, zero dependencies

**Durum: Dikkatli** · ölçümde kusur: rtk log bilgi kaybediyor; yalnızca git ve pytest komutlarında kullan (sentetik ölçüm 2026-12-16) · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

**Ölçüm (sentetik, 2026-12-16):** git status/log/diff ve pytest çıktısında %25–78 kısalma, bilgi kaybı yok; rtk log aynı türden 3 hata satırını birleştirip 3 hata kodundan 2'sini kaybetti (2 koşuda da)

**Bilinen tuzaklar (ölçümde bulundu):**
- `rtk log` hata ayıklamada kullanılmaz: kodu farklı hata satırlarını tek satıra indirir
- Windows'ta rg yoksa `rtk grep` çıktıyı hiç kısaltmaz
- `rtk init` Claude ayarlarına kanca yazar; ayrı onay ister

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/rtk-ai/rtk |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | 3 · Sıkıştırma |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `97e68d5358aa5d91d1540ea64df58c9688bcf83d` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 87.848 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 19.8 MB |
| Son push | 2026-11-25 |
| Konular | agentic-coding, ai-coding, anthropic, claude-code, cli, command-line-tool, cost-reduction, developer-tools, llm, open-source, productivity, rust, token-optimization |
| Kopya | 1000 dosya, 13.2 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.0**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

The cost reduction engine for AI coding agents.

## Hangi işte kullanılır?

- [03.5 · Claude Code'da token harcamasını düşürmek](../../03-yz-ile-yazilim/GOREVLER.md#k03-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install & forget**

```bash
brew install rtk
```

**Install & forget**

```bash
winget install rtk-ai.rtk
```

**Install & forget**

```bash
curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Never blocks. If a filter fails, you get the raw output, and the command's exit code is passed through unchanged.
- Never worse. RTK never prints more than the command did.
- Nothing hidden. Output that is cut says where the full version is, and rtk bypass runs any command unfiltered, still tracked in rtk gain:
- Compress everything the agent reads, not just shell output: grep results, web pages, lockfiles, any output RTK has no filter for (Claude Code).
- Hand big file reads to a cheaper model you choose. The file never enters your agent's context (Claude Code, with your API key).
- Clean the API traffic your agent re-sends every turn, with the prompt cache kept intact (through the optional proxy, below).
- Make the agent write less: terse prose, with code, paths, commands and errors kept in full (every agent).
- Gateway. Every AI call goes through one place, whichever provider each team uses.
- Cost control. Spend by team, person and model. Waste found and removed. Budgets that warn, then stop.
- Shield. Secrets and personal data masked before any model sees them.
- Policies. Risky commands stopped before they run.
- Team catalog. Skills, MCP servers and pipelines, assigned per team and project.
- Audit log. Who did what, and whether it was allowed.
- Patrick Szymkowiak — Founder
- Florian Bruniaux — Core contributor
- Adrien Eppling — Core contributor
- Nicolas Le Cam — Core contributor
- Takayuki Maeda — Core contributor

## README başlıkları (içerik haritası)

  - Install & forget
  - Measure it: rtk gain
  - Out of the box: the bash compressor
  - Want to go further? Pipelines.
    - RTK Proxy (optional)
  - Agents across the whole company? Know what they cost, what they touch, and who ran what.
  - Works in your agent
  - Documentation
  - Community
    - Core team
    - Contributing
    - Disclaimer

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/rtk-ai__rtk/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile rtk-ai/rtk`
