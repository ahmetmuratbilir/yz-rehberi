# ahujasid/mcp-for-blender

> Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the official Blender Foundation.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-18 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ahujasid/mcp-for-blender |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `a5a8acf2c6ae44a73670e0caf34663f16456d645` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 35.797 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 2.6 MB |
| Son push | 2026-11-18 |
| Konular | 3d-modeling, ai, blender, blender-addon, blender-mcp, claude, generative-ai, llm, mcp, model-context-protocol, python |
| Kopya | 90 dosya, 2.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

formerly blender-mcp — the PyPI package is now mcp-for-blender. Existing setups keep working; no config change is required. Read more

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../08-tasarim-medya/GOREVLER.md#raf): Blender'ı bir YZ ile yönetmek; 3B iş için bu rehberde kart yok

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quickstart**

```bash
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quickstart**

```powershell
irm https://www.mcp-for-blender.com/install.ps1 | iex
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quickstart**

```powershell
winget install --id=astral-sh.uv -e
uvx mcp-for-blender setup
```

## Özellikler (README'den otomatik)

- Get a free API key at poly.pizza/settings/api
- In the 3D View sidebar, tick Use assets from Poly Pizza
- Paste the key into the API Key field that appears (or store it permanently under

## README başlıkları (içerik haritası)

  - Quickstart
  - Features
  - Premium
  - Components
  - Installation
    - Automatic setup
    - Prerequisites
    - Make your client find uvx
    - Pin the Python version
    - Install without uv
    - Run with Docker
    - Environment Variables
      - Safe mode
  - MCP Client Setup
    - Claude for Desktop
    - Codex
      - Codex plugin (recommended)
      - Plain MCP server
    - Cursor
    - Visual Studio Code
    - OpenCode
    - Antigravity
  - Installing the Blender Addon
  - Upgrading (existing users)
  - Usage
    - Starting the Connection
    - Using with Claude
    - Capabilities
      - Hunyuan3D on Tencent Cloud (Official API mode)
      - Tripo
      - Meshy
      - World Labs
      - Poly Haven
      - Poly Pizza
    - Example Commands
  - Persistent API Credentials
  - Troubleshooting
  - Technical Details
    - Communication Protocol
    - Connecting from another machine
  - Limitations & Security Considerations
  - Telemetry Control
  - Feedback
    - Join the Community
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/ahujasid__mcp-for-blender/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ahujasid/mcp-for-blender`
