# screenpipe/screenpipe

> YC (S26) | Screenpipe finds the work worth automating | Continuously record computer work locally, discover recurring workflows, and hand the result to any agent you already use.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/screenpipe/screenpipe |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `03973de402ba90c4d91aa0ab5b41bf7647980038` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 22.549 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 706.6 MB |
| Son push | 2026-11-26 |
| Konular | agents, agi, ai, ai-memory, audio-recording, computer-vision, hermes, hermes-agent, llm, local-ai, local-first, machine-learning, mcp, multimodal, openclaw, privacy, rewind, screen-recording, speech-to-text, ycombinator |
| Kopya | 264 dosya, 2.0 MB; 326 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Screenpipe finds the work worth automating Continuously record computer work locally, discover recurring workflows, and hand the result to any agent you already use.

## Hangi işte kullanılır?

- [04.1 · Tekrarlayan bir işi otomatikleştirmek](../../04-ajan-otomasyon/GOREVLER.md#k04-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**install**

```text
npx screenpipe record
```

**install**

```bash
npx screenpipe setup
# or
claude mcp add screenpipe -- npx -y screenpipe-mcp@latest
```

**install**

```bash
npx screenpipe setup
```

## Özellikler (README'den otomatik)

- meeting-summary: Summarizes the meeting that just ended and patches the note back onto the meeting record
- day-recap: Today's accomplishments, key moments, and unfinished work
- standup-update: What you did, what's next, and any blockers
- time-breakdown: Where your time went, by app, project, and category
- ai-prompt-journal: Captures every prompt you send to AI tools, saved to Obsidian or local markdown
- video-export: Create a video of your recent screen activity
- App & window filtering: allow-apps, deny-apps, deny-windows (glob patterns)
- Content type control: restrict to ocr, audio, input, or accessibility
- Time & day restrictions: e.g. time-range: 0900, days: Mon,Tue,Wed,Thu,Fri
- Endpoint gating: allow-raw-sql: false, allow-frames: false
- Works with Claude Desktop, Cursor, VS Code (Cline, Continue), and any MCP-compatible client
- AI assistants can search your screen history, get recent context, and access meeting transcriptions
- Zero configuration: claude mcp add screenpipe -- npx -y screenpipe-mcp@latest

## README başlıkları (içerik haritası)

- DOWNLOAD SCREENPIPE
- [ screenpipe | YC S26 ]
  - what is this?
  - workflow discovery
  - off-platform automation
  - install
  - specs
  - Repository guide
    - Documentation for humans and agents
  - Contributing
  - Translations
  - About screenpipe
  - Who screenpipe is for
  - Platform support
  - Core features
    - Event-driven screen capture
    - Audio transcription
    - AI-powered search
    - Timeline view
    - Plugin system (Pipes)
      - Pipe data permissions
    - MCP server (Model Context Protocol)
    - Developer API
  - Privacy and security
  - How screenpipe compares to alternatives
  - Pricing
  - Integrations
  - Teams & enterprise
    - Compliance and security review
  - Technical architecture
  - API examples
  - Building from source
  - Frequently asked questions
  - Company

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/screenpipe__screenpipe/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile screenpipe/screenpipe`
