# upstash/context7

> Context7 Platform -- Up-to-date docs for AI agents

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.6) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/upstash/context7 |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `6335fd8458bb942205c24c8b89e8bc97b0950804` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 65.471 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 51.6 MB |
| Son push | 2026-11-25 |
| Konular | llm, mcp, mcp-server, vibe-coding |
| Kopya | 179 dosya, 0.9 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.6**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

LLMs rely on outdated or generic information about the libraries you use. You get:

## Hangi işte kullanılır?

- [03.4 · Kütüphanenin güncel belgesiyle kod yazmak](../../03-yz-ile-yazilim/GOREVLER.md#k03-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
npx ctx7 setup
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- ❌ Code examples are outdated and based on year-old training data
- ❌ Hallucinated APIs that don't even exist
- ❌ Generic answers for old package versions
- CLI + Skills — installs a skill that guides your agent to fetch docs using ctx7 CLI commands (no MCP required)
- MCP — registers a Context7 MCP server so your agent can call documentation tools natively
- Cursor: Cursor Settings > Rules
- Claude Code: CLAUDE.md
- Or the equivalent in your coding agent
- ctx7 library : Searches the Context7 index by library name and returns matching libraries with their IDs.
- ctx7 docs : Retrieves documentation for a library using a Context7-compatible library ID (e.g., /mongodb/docs, /vercel/next.js).
- resolve-library-id: Resolves a general library name into a Context7-compatible library ID.
- query (required): The user's question or task (used to rank results by relevance)
- libraryName (required): The name of the library to search for
- query-docs: Retrieves documentation for a library using a Context7-compatible library ID.
- libraryId (required): Exact Context7-compatible library ID (e.g., /mongodb/docs, /vercel/next.js)
- query (required): The question or task to get relevant documentation for
- language (optional): The programming language you write in, used to rank code examples in that language first
- CLI Reference - Full CLI documentation
- MCP Clients - Manual MCP installation for 30+ clients
- Adding Libraries - Submit your library to Context7

## README başlıkları (içerik haritası)

- Context7 - Up-to-date Docs for AI Agents
  - ❌ Without Context7
  - ✅ With Context7
  - Installation
  - Important Tips
    - Use Library Id
    - Specify a Version
    - Add a Rule
  - Available Tools
    - CLI Commands
    - MCP Tools
  - More Documentation
  - Packages
  - Disclaimer
  - 🤝 Connect with Us
  - 📺 Context7 In Media

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/upstash__context7/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile upstash/context7`
