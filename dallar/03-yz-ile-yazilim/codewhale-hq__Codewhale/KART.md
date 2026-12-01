# codewhale-hq/Codewhale

> Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS sandboxing, and session receipts.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/codewhale-hq/Codewhale |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `cd7bf5b789dead9a8cbfafd1be98612c48041ef4` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 41.210 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 405.8 MB |
| Son push | 2026-11-26 |
| Konular | agent-client-protocol, agent-orchestration, ai-agent, ai-coding, cli, coding-agent, deepseek, developer-tools, llm, local-llm, mcp, multi-agent, ollama, open-source, openai-compatible, rust, terminal, tui |
| Kopya | 185 dosya, 2.0 MB; 433 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Open-source Rust coding agent for your terminal. Any model, multi-agent fleets, OS sandboxing, and verifiable receipts.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
winget install --id HunterBown.CodeWhale --exact --source winget  # Windows x64
npm install -g codewhale                                          # wraps the same release binaries
cargo install codewhale-cli --locked                              # builds from source; can trail GitHub Releases
```

**Quickstart**

```text
Fix the failing tests and explain what changed.
```

## Özellikler (README'den otomatik)

- 50+ built-in providers and local models: Anthropic, OpenAI, DeepSeek
- Receipts and rollback: /receipts (or codewhale receipts --last after
- Sub-agents, Fleets, and workflows: Carry multi-turn objectives with
- MCP, skills, hooks, and plugins: Attach MCP servers,
- Drop-in compatibility: Reads AGENTS.md automatically. Opt into

## README başlıkları (içerik haritası)

  - Install
  - Quickstart
  - Capabilities
  - Entry points
  - Permissions, sandboxing, and privacy
  - Documentation

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/codewhale-hq__Codewhale/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile codewhale-hq/Codewhale`
