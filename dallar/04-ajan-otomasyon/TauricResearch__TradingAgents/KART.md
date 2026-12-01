# TauricResearch/TradingAgents

> TradingAgents: Towards Agentic Finance Research

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/TauricResearch/TradingAgents |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `121265d18d467ac717f7af99cb0d669c15d2e73c` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 123.775 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 11.2 MB |
| Son push | 2026-11-25 |
| Konular | agent, finance, llm, multiagent, trading |
| Kopya | 234 dosya, 7.6 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Or with npm: npm i -g @tauric/tradingagents

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../04-ajan-otomasyon/GOREVLER.md#raf): finans araştırması ajanı; yatırım kararı K boyundadır ve bu rehberde kartı yok

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick start**

```bash
curl -fsSL https://tauric.ai/tradingagents/install.sh | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quick start**

```bash
tradingagents
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Sign up at Tauric Research.
- Create your Tauric API key.
- Install: the installer, npm, release files and updates.
- Usage: the terminal, one-off questions, sessions, agents and skills, sources, sync and limits.
- Models: providers, keys, reasoning and OpenAI-compatible servers.
- Configuration: files and environment variables.

## README başlıkları (içerik haritası)

- TradingAgents: Towards Agentic Finance Research
  - Quick start
  - Models
  - Usage
  - Architecture
  - Agents and skills
  - Documentation

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/TauricResearch__TradingAgents/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile TauricResearch/TradingAgents`
