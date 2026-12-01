# headroomlabs-ai/headroom

> Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agents, 60-95% fewer tokens for JSON, same answers. Library, proxy, MCP server.

**Durum: Önerilir** · 7 ölçütlü testte önerildi (4.1) · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/headroomlabs-ai/headroom |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | 3 · Sıkıştırma |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `98ba445ddd7e1cfd021f443eb96e3b8550a17443` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 80.868 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 106.5 MB |
| Son push | 2026-11-25 |
| Konular | agent, ai, anthropic, claude-code, compression, context-engineering, context-window, cursor, fastapi, langchain, llm, mcp, openai, prompt-engineering, proxy, python, rag, token-optimization, tokens, typescript |
| Kopya | 167 dosya, 1.6 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.1**, karar: **Önerilir**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

AI agents / LLMs: read /llms.txt here, or fetch

## Hangi işte kullanılır?

- [03.5 · Claude Code'da token harcamasını düşürmek](../../03-yz-ile-yazilim/GOREVLER.md#k03-5) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Get started (60 seconds)**

```bash
# 1 — Install
uv tool install --python 3.13 "headroom-ai[all]"  # CLI in a self-contained env
pip install "headroom-ai[all]"                    # Python — ships the `headroom` CLI
npm install headroom-ai                           # TypeScript SDK only — no CLI

# 2 — Pick a mode
headroom deploy                         # turnkey local deployment + agent config
headroom wrap claude                    # wrap a coding agent
headroom proxy --port 8787              # drop-in proxy, zero code changes
# or: from headroom import compress     # inline library

# 3 — Check it and watch the savings
# ... (kısaltıldı; tamamı README'de)
```

**Get started (60 seconds)**

```python
from headroom import compress
from openai import OpenAI

messages = [{"role": "user", "content": "Analyze these results"}]
result = compress(messages, model="gpt-4o")

client = OpenAI()
response = client.chat.completions.create(model="gpt-4o", messages=result.messages)
print(f"Saved {result.tokens_saved} tokens ({result.compression_ratio:.0%})")
```

**Install**

```bash
uv tool install --python 3.13 "headroom-ai[all]"  # CLI, isolated app env
pip install "headroom-ai[all]"                    # CLI/proxy feature set
npm install headroom-ai                           # TypeScript SDK (library only)
docker pull ghcr.io/headroomlabs-ai/headroom:latest
```

## Özellikler (README'den otomatik)

- Library — compress(messages) in Python or TypeScript, inline in any app.
- Proxy — headroom proxy --port 8787, zero code changes, any language.
- Agent wrap — headroom wrap claude|codex|grok|copilot|cursor|aider|opencode|cline|continue|goose|openhands|openclaw|vibe|omp|droid|zcode in one command; undo with headroom unwrap .
- MCP server — headroomcompress, headroomretrieve, headroomstats for any MCP client.
- Cross-agent memory — one shared store across Claude, Codex, Gemini and Grok, with automatic dedup.
- headroom learn — mines failed sessions and writes corrections to CLAUDE.local.md (default, gitignored), CLAUDE.md, AGENTS.md, GEMINI.md or GROK.md.
- Output token reduction — trims what the model writes back, not only what you send. See below.
- Reversible (CCR) — originals are cached locally and retrieved on demand.

## README başlıkları (içerik haritası)

  - Start here
  - What it does
  - How it works
  - Get started (60 seconds)
    - Reduce input tokens in your own app
  - Proof: measured token savings
  - Output token reduction
  - Agent compatibility
  - When to use · when to skip
  - Install
  - headroom learn
  - Telemetry
  - Headroom for teams
  - Documentation
  - Compared to
  - Contributing
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/headroomlabs-ai__headroom/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile headroomlabs-ai/headroom`
