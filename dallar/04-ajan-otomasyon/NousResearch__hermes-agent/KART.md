# NousResearch/hermes-agent

> The agent that grows with you

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/NousResearch/hermes-agent |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `6e447b2c2f01c12c4a6544e2e92c5de4944743f1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 266.129 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1517.3 MB |
| Son push | 2026-11-26 |
| Konular | ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, codex, hermes, hermes-agent, llm, nous-research, openai |
| Kopya | 219 dosya, 2.0 MB; 1283 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

The self-improving AI agent built by Nous Research. It's the only agent with a built-in learning loop — it creates skills from experience, improves them during use, nudges itself t

## Hangi işte kullanılır?

- [04.3 · Araç kullanan bir ajan kurmak](../../04-ajan-otomasyon/GOREVLER.md#k04-3) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Install**

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quick Install**

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

**Quick Install**

```bash
source ~/.bashrc    # reload shell (or: source ~/.zshrc)
hermes              # start chatting!
```

## Özellikler (README'den otomatik)

- 300+ models — pick any of them with /model
- Tool Gateway — web search, image generation (FAL), text-to-speech (OpenAI), cloud browser (Browser Use), all routed through your sub. No extra accounts.

## README başlıkları (içerik haritası)

- Hermes Agent ☤
  - Quick Install
    - Linux, macOS, WSL2
    - Windows (native, PowerShell)
    - Troubleshooting
      - Windows Defender or antivirus flags uv.exe as malware
  - Getting Started
  - Skip the API-key collection — Nous Portal
  - CLI vs Messaging Quick Reference
  - Documentation
  - Migrating from OpenClaw or another agent
  - Contributing
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/NousResearch__hermes-agent/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile NousResearch/hermes-agent`
