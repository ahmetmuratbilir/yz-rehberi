# mudler/LocalAI

> LocalAI is the open-source AI engine. Run any model - LLMs, vision, voice, image, video - on any hardware. No GPU required.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mudler/LocalAI |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `0a40b3b4d297b0f94819713af9164c9f4384d698` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 50.546 (26 Kasım 2026) |
| Dil | Go |
| Upstream boyutu | 258.7 MB |
| Son push | 2026-11-26 |
| Konular | agents, ai, api, audio-generation, decentralized, distributed, image-generation, libp2p, llama, llm, mamba, mcp, musicgen, object-detection, rerank, stable-diffusion, text-generation, tts |
| Kopya | 166 dosya, 2.0 MB; 426 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

LocalAI runs open models for chat, images, speech and video on your own machines. The API speaks the OpenAI and Anthropic formats. Your team gets chats, files and documents on top,

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick start**

```bash
curl -sSL https://localai.io/install.sh | sh
local-ai
# open http://localhost:8080 and install a model from there
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quick start**

```bash
docker run -ti --name local-ai -p 8080:8080 localai/localai:latest
```

**Quick start**

```bash
# NVIDIA, CUDA 13
docker run -ti --name local-ai -p 8080:8080 --gpus all localai/localai:latest-gpu-nvidia-cuda-13

# NVIDIA, CUDA 12
docker run -ti --name local-ai -p 8080:8080 --gpus all localai/localai:latest-gpu-nvidia-cuda-12

# NVIDIA Jetson ARM64 (CUDA 12, for AGX Orin and similar)
docker run -ti --name local-ai -p 8080:8080 --gpus all localai/localai:latest-nvidia-l4t-arm64

# NVIDIA Jetson ARM64 (CUDA 13, for DGX Spark)
docker run -ti --name local-ai -p 8080:8080 --gpus all localai/localai:latest-nvidia-l4t-arm64-cuda-13

# ... (kısaltıldı; tamamı README'de)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Chats, agents, Projects and a team: chats and saved agents that use tools, MCP servers, files, Knowledge collections and skills. Projects group chats, files, notes and agents aroun
- Add-ons: an admin installs add-ons from a library: Office, Sandbox, Tables, chat apps, mail, calendar and more.
- Every kind of model, one API: text, vision, speech to text, text to speech, images, video, music and sound, embeddings and reranking, in the OpenAI and Anthropic formats (with Elev
- Your hardware: NVIDIA, AMD, Intel, Apple Silicon, Vulkan, NVIDIA Jetson or CPU only. The server, the models and your files stay on your own machines.
- November 2026: LocalAI 5.0: Projects, a desktop app for macOS and Linux, Office and Sandbox add-ons, a Files page, team sharing and Pages. Release post · Release notes
- October 2026: LocalAI 4.12.1: A security fix for the policy on URLs that users give. Redirect targets are now checked on every hop. Release notes
- October 2026: LocalAI 4.12.0: A redesigned web UI, streaming voice answers, decision routing with the /v1/decisions API, image upscaling in Studio and Qdrant stores. Release notes
- October 2026: LocalAI 4.11.0: Audio scenes with transcription, speaker labels, and sound detection. Also the Decisions API (/v1/systemone), model failover chains, signed OCI galler
- September 2026: LocalAI 4.10.0: A fleet operations dashboard, one credentials file for private model sources, and local-ai benchmark for measuring model latency and throughput. Rel
- August 2026: LocalAI 4.9.0: Deny-by-default authentication, opt-in chat context compression, unified model and backend management, and MiniMax-H3 video generation with audio. Relea
- Documentation and the Quickstart
- LLM fine-tuning guide, build from source and Kubernetes installation
- Integrations and community projects
- Examples, including the realtime voice assistant demo
- Contributing and security policy
- Ettore Di Giacinto: original author and project lead
- Richard Palethorpe: maintainer

## README başlıkları (içerik haritası)

  - Quick start
  - What you can do
  - Backends we build
  - Latest news
  - Resources
  - Team

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/mudler__LocalAI/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mudler/LocalAI`
