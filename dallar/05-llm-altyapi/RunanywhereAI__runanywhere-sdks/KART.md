# RunanywhereAI/runanywhere-sdks

> Production ready toolkit to run AI locally

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-10 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/RunanywhereAI/runanywhere-sdks |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `87865ea825d131498cf255b129ae81f26449e637` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 10.354 (26 Kasım 2026) |
| Dil | C++ |
| Upstream boyutu | 319.8 MB |
| Son push | 2026-11-10 |
| Konular | android, apple-intelligence, cpp, diffusion-models, edge, flutter, inference, ios, kotlin, llamacpp, llm, multimodal, ollama, on-device-ai, react-native, swift, vlm, voice-ai, web, websdk |
| Kopya | 137 dosya, 1.3 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

LLMs, vision, speech, voice agents, RAG, embeddings, and image generation, running locally on

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick start**

```bash
pip install runanywhere
```

**Quick start**

```python
import runanywhere as ra
from runanywhere import LlmOptions

ra.initialize()
# downloads on first use
print(ra.llm.generate("Explain on-device AI in one sentence.",
                      LlmOptions(model="qwen2.5-0.5b")).text)
```

**Quick start**

```bash
curl -fsSL https://raw.githubusercontent.com/RunanywhereAI/wally/main/install.sh | sh
wally run qwen3 "Explain on-device AI in one sentence."
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

## Özellikler (README'den otomatik)

- LLM chat: Llama, Qwen, Gemma, Phi, LFM, SmolLM, DeepSeek, and more, with token streaming, multi-turn history, and LoRA adapters
- Structured output: schema-validated JSON; constrained decoding where the engine supports it (generateStructured + enforcement mode)
- Tool calling: local function tools with stable call IDs and an agent loop (parallel calls when the engine/capability reports support)
- Vision (VLM): image understanding, live camera description, and photo Q&A
- Computer-use action parser (CUA): parse Fara1.5-style action strings into viewport-scaled coordinates — not a full autonomous agent framework
- Speech-to-Text: Whisper and Moonshine transcription, batch and live frame streams
- Text-to-Speech: neural voices from Piper, Kokoro, Kitten, MeloTTS, and Magpie
- Voice agents: VAD, STT, LLM, and TTS in one pipeline with SpeechHandle-scoped playback (wake-word detection is not implemented)
- Embeddings: L2-normalized vectors for search and retrieval
- RAG: local document ingestion and retrieval-augmented answers, with streaming
- Image generation: Stable Diffusion on Core ML, plus inpainting on the Hexagon NPU (platform/backend gated)
- Discovery: Bonjour / NSD service type runanywhere-connect.tcp
- Transport: framed TCP on the LAN; commons owns protocol version, role policy, session accounting, and generation validation (idl/connect.proto, racconnect)
- Lifecycle: the host app selects and loads the model, starts hosting, and supplies generation; stopping the host disconnects clients
- Threat model: trusted LAN only — no TLS, pairing PIN, or mutual auth in this release. Do not expose Connect across untrusted networks. Future work may add TLS/pairing, Windows host
- Electron note: RunAnywhereMain.connect() is local MessagePort / utility-process IPC inside one Electron app. It is unrelated to LAN Connect

## README başlıkları (içerik haritası)

- RunAnywhere
  - What you can build
  - See it in action
  - Quick start
  - SDKs
  - Features
    - Connect (trusted LAN)
  - Inference engines
  - Hexagon NPU acceleration (QHexRT)
  - OpenAI-compatible server
  - RunAnywhere Console
  - Models
    - Hexagon NPU (QHexRT)
    - Cross-platform
  - Example apps
  - Repository layout
  - Requirements
  - Contributing
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/RunanywhereAI__runanywhere-sdks/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile RunanywhereAI/runanywhere-sdks`
