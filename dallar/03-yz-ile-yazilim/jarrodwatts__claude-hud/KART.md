# jarrodwatts/claude-hud

> A Claude Code plugin that shows what's happening - context usage, active tools, running agents, and todo progress

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.6) · son güncelleme 2026-11-23 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/jarrodwatts/claude-hud |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | A · Global (her oturumda) |
| Katman | 0 · Anayasa ve ölçüm |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `5fc08cbb610a7439993e40124637cbe193d60ea3` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 29.302 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 3.8 MB |
| Son push | 2026-11-23 |
| Konular | anthropic, claude, claude-code, cli, plugin, statusline, typescript |
| Kopya | 165 dosya, 1.2 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.6**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

A Claude Code plugin that shows what's happening: context usage, rate limits, active tools, running agents, and todo progress, always visible below your input.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1)
- [03.5 · Claude Code'da token harcamasını düşürmek](../../03-yz-ile-yazilim/GOREVLER.md#k03-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```text
/plugin marketplace add jarrodwatts/claude-hud
/plugin install claude-hud
/reload-plugins
/hud
```

**Install**

```bash
claude plugin marketplace add jarrodwatts/claude-hud
claude plugin install claude-hud@claude-hud
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Line 1: model, a provider label when one is detected (Bedrock, Vertex, MiniMax), project path, and git branch.
- Line 2: context used (green, then yellow, then red as it fills) and your subscriber rate limits.
- Claude Code v2.1.260 or later
- Node.js 22.18 or later (Bun can start the HUD, which then runs on Node)

## README başlıkları (içerik haritası)

- Claude HUD
  - Install
  - What You See
  - Change It, Fix It, Report It
  - Security
  - Requirements
  - Development

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/jarrodwatts__claude-hud/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile jarrodwatts/claude-hud`
