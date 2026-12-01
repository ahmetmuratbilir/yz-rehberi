# DietrichGebert/ponytail

> Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.7) · son güncelleme 2026-11-22 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/DietrichGebert/ponytail |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 198.736 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 12.8 MB |
| Son push | 2026-11-22 |
| Konular | agent-skills, ai-agents, claude, claude-code, claude-code-plugin, cursor-rules, developer-tools, llm, prompt-engineering, yagni |
| Kopya | 219 dosya, 11.7 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.7**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

He says nothing. He writes one line. It works.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```text
/plugin marketplace add DietrichGebert/ponytail
```

**Install**

```text
/plugin install ponytail@ponytail
```

**Install**

```bash
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

## README başlıkları (içerik haritası)

- Ponytail
  - Already built with Ponytail
  - Numbers
  - Before / after
  - The review, rebuilt
  - The audit, rebuilt
  - New in 5.3: the band
  - How it works
  - The prompt
  - Install
  - Commands
  - FAQ

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/DietrichGebert__ponytail/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile DietrichGebert/ponytail`
