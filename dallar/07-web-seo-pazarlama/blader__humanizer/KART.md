# blader/humanizer

> Agent skill that removes signs of AI-generated writing from text

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-19 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/blader/humanizer |
| Dal | [07-web-seo-pazarlama](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `a32f24407364c74c812b43c15926d638bee1e072` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 73.592 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.3 MB |
| Son push | 2026-11-19 |
| Konular | agent-skills, ai-humanizer, ai-writing, chatgpt, claude, claude-code, codex, cursor, humanize-ai-text, humanizer, llm, prompt-engineering, writing-tools |
| Kopya | 15 dosya, 0.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Humanizer makes AI-written text sound like a person wrote it, without changing what it says. It is built on Wikipedia's Signs of AI writing, the guide Wikipedia editors use to catc

## Hangi işte kullanılır?

- [07.3 · SEO içeriği yazmak](../../07-web-seo-pazarlama/GOREVLER.md#k07-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```text
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

**Installation**

```bash
npx skills add blader/humanizer --global --agent codex
```

**Installation**

```bash
pi install git:github.com/blader/humanizer
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Not X but Y: "It's not just a feature, it's a shift."
- One-line closers: "Let that sink in."
- Sayings that sound deep: "At its core, what really matters is..."
- A staged run-up: "Here's the thing." "Honestly?" "The hard part is..."
- Arguing with no one: "I'm not saying X, but..."
- Wikipedia: Signs of AI writing is the source for the pattern list.
- WikiProject AI Cleanup maintains the page.
- El Attar, Dönmez, Maurer, and Falenska, "A Systematic Analysis of Linguistic Features in AI-Generated English Text Detection Across Domains and Models" (2026) is the source for the

## README başlıkları (içerik haritası)

- Humanizer
  - The five strongest tells
  - Installation
    - Claude Code
    - Codex
    - pi
    - Claude.ai and Claude Desktop
    - Other agents
  - Usage
    - Match your voice
  - How it works
  - The 26 patterns
    - A. Staging instead of stating
    - B. Rhythm by rule
    - C. Inflation and borrowed authority
    - D. Formatting by rule
    - E. Leftovers from the chat and the draft
    - F. Writing for the wrong reader
  - Full example
  - Sources
  - Version history

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/07-web-seo-pazarlama/blader__humanizer/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile blader/humanizer`
