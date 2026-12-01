# tashfeenahmed/freellmapi

> 10.1 billion tokens per month. 87 free LLM providers. 1,313 free model endpoints. All behind one /v1 endpoint, plus any custom OpenAI-compatible endpoint. Smart routing, automatic failover, encrypted keys. Personal experimentation only.

**Durum: Karantina** · Ücretsiz kotaları toplama: sağlayıcı şartları ve veri gizliliği · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/tashfeenahmed/freellmapi |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Ücretsiz kotaları toplama: sağlayıcı şartları ve veri gizliliği |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `0d64e07b829e5d33b5d4db037ad841844073d5b1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 58.375 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 32.5 MB |
| Son push | 2026-11-25 |
| Konular | — |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.1**, karar: **Önerilmez**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

10.1 billion tokens per month. 87 free LLM providers. 1,313 free model endpoints. One OpenAI-compatible endpoint.

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../05-llm-altyapi/GOREVLER.md#raf): Karantina: ücretsiz kotaları toplar; sağlayıcı şartları ve veri gizliliği riski. Ücretsiz API için 05.3

## Özellikler (README'den otomatik)

- Every OpenAI-style surface — /v1/chat/completions, /v1/responses (what Codex CLI needs), /v1/completions (editor ghost-text autocomplete), /v1/images/generations, /v1/videos/genera
- Anthropic Messages API — /v1/messages speaks Anthropic's wire format over the same router, so Claude Code and the official Anthropic SDKs run against your free pool. Details →
- Native Gemini + Ollama surfaces — Gemini CLI can use /v1beta (generateContent, streaming, token counting, models), while opt-in Ollama emulation serves NDJSON chat/generate, tags, 
- Fusion (multi-model synthesis) — request the virtual fusion model and the router fans your prompt out to a panel of diverse free models in parallel, then a judge model synthesizes 
- Image, video & speech generation — /v1/images/generations, /v1/videos/generations, and /v1/audio/speech route across the providers that serve media models; images and speech also a
- Tool calling & structured outputs — OpenAI-style tools round-trip across providers (plain-text tool calls are rescued into real toolcalls), plus responseformat, seed, logprobs, pen
- Smart routing, six strategies — live per-model speed/capability/reliability scores rank your chain; automatic fallover retries the next model on 429/5xx with cooldowns and key rota
- Unified models & profiles — the same model on several providers collapses into one entry with strict in-group failover; named fallback-chain profiles (a coding chain, a vision chai
- Per-key rate tracking — RPM/RPD/TPM/TPD counters per (platform, model, key) that learn providers' reported ceilings, so routing always stays under every cap.
- Self-updating model catalog — the router syncs a signed catalog from freellmapi.co twice a day: new models, quota changes, and provider quirk fixes land automatically. Free install
- Sticky sessions & context handoff — conversations stay on one model for 30 minutes; an optional compact handoff note keeps the thread coherent when a mid-chat switch does happen. D
- Prompt compression (opt-in) — a shared, fail-open request pipeline can deduplicate prompts, filter tool output, compact repeated JSON, and trim stale context before cache lookup an
- Encrypted keys, one token out — provider keys are AES-256-GCM encrypted in SQLite and decrypted in-memory per request; your apps only ever see a single unified freellmapi-… bearer 
- Admin dashboard & analytics — React UI to manage keys, reorder the chain, run a playground, and read p50/p95/TTFT analytics over 24h–90d windows; login-gated, dark/light themes, 60
- ChatGPT-ready MCP server & interactive docs — ChatGPT and other MCP clients can call FreeLLMAPI inference, list usable models, inspect provider health/usage/cache/routing metadata,
- Ops niceties — opt-in response cache, encrypted DB backups, periodic key health checks, bulk key import/export, declarative startup config. Install & deploy →
- Runs anywhere Node 20+ runs — Windows, macOS, Linux servers, or a small ARM SBC (Raspberry Pi included). ~40 MB RSS at idle behind PM2 / systemd / whatever supervisor you prefer.

## README başlıkları (içerik haritası)

- FreeLLMAPI
  - Why this exists
  - Supported providers
  - Compatible CLIs & coding agents
  - How it compares
  - Features
  - Quick start
  - Desktop app
  - Works with OpenAI-compatible clients
  - Languages
  - Premium (live catalog)
  - Using the API
  - Screenshots
    - Models
    - Keys
    - Playground
    - Analytics
  - How it works
  - FAQ
  - Limitations
  - Contributing
  - Disclaimer

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/tashfeenahmed__freellmapi/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile tashfeenahmed/freellmapi`

> **Uyarı:** Ücretsiz kotaları toplama: sağlayıcı şartları ve veri gizliliği. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
