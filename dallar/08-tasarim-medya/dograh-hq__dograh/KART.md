# dograh-hq/dograh

> Open source voice AI platform. Self-hosted alternative to Vapi and Retell. On Prem, BYOK across  Speech to Speech or LLM/STT/TTS, with a visual workflow builder, MCP native and telephony support.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-16 · lisans BSD-2-Clause · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/dograh-hq/dograh |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `b5e30bd65d75ce6487ca40f5af60a284fe585146` (2026-11-26) |
| Lisans | BSD-2-Clause |
| Yıldız | 6.271 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 44.0 MB |
| Son push | 2026-11-16 |
| Konular | ai-calling, asterisk-ari, conversational-ai, inbound-calls, local-llm, no-code, on-prem-voice-agent-platform, open-source, open-source-voice-ai, outbound-calls, pipecat, python, self-hosted, speech-to-speech, speech-to-text, telephony, text-to-speech, vapi-alternative, voice-agents, voice-ai-platform |
| Kopya | 183 dosya, 0.7 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

The open-source, self-hostable alternative to Vapi & Retell — build production voice agents with a visual workflow builder, test them in minutes, and let AI coding assistants help 

## Hangi işte kullanılır?

- [08.6 · Metni sese çevirmek ya da sesli asistan kurmak](../../08-tasarim-medya/GOREVLER.md#k08-6) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**🚀 Get Started**

```bash
curl -o docker-compose.yaml https://raw.githubusercontent.com/dograh-hq/dograh/main/docker-compose.yaml && curl -o start_docker.sh https://raw.githubusercontent.com/dograh-hq/dograh/main/scripts/start_docker.sh && chmod +x start_docker.sh && ./start_docker.sh
```

## Özellikler (README'den otomatik)

- Visual workflow builder with start nodes, agent nodes, global instructions, tools, transitions, and end-call outcomes
- Test Agent panel with Test Audio for browser voice testing and Test Chat for fast prompt iteration
- QA node, knowledge bases, webhooks, embeds, and tool calling for production workflows
- Built-in telephony integrations including Twilio, Vonage, Telnyx, Plivo, Vobiz, Cloudonix, and Asterisk ARI
- Human handoff with call transfer on supported telephony providers
- Bring your own LLM, TTS, STT, and telephony providers; store artifacts in bundled MinIO or AWS/S3-compatible storage
- One-command Docker setup for self-hosting
- Python backend and modular provider architecture for customization
- Python and Node SDKs for programmatic agent creation and outbound calls

## README başlıkları (içerik haritası)

- Dograh AI
  - 🎥 Featured
  - ⚖️ Dograh vs Vapi vs Retell
  - 🚀 Get Started
    - 🎙️ Your First Voice Bot
  - Build Agents with MCP
  - Features
    - Voice Agent Builder
    - Voice & Telephony
    - Developer Experience
  - Deployment Options
    - Local Development
    - Self-Hosted Deployment
    - Cloud Version
  - 📚Documentation
  - 📦 SDKs
  - 🤝Community & Support
  - 🙌 Contributing
    - Getting Started
  - 🏢 About

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/dograh-hq__dograh/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile dograh-hq/dograh`
