# unslothai/unsloth

> Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/unslothai/unsloth |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `b2910f1a97764374e0a7ad6efa5336063cf066d3` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 80.253 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 750.3 MB |
| Son push | 2026-11-26 |
| Konular | agent, ai, chatgpt, deepseek, fine-tuning, gemma, image-generation, llama, llm, llms, openai, python, qwen, reinforcement-learning, self-hosted, stable-diffusion, text-to-speech, tts, ui, unsloth |
| Kopya | 25 dosya, 0.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Unsloth is the first desktop app to run and train models.

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**⚡ Get started**

```bash
curl -fsSL https://unsloth.ai/install.sh | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**⚡ Get started**

```powershell
irm https://unsloth.ai/install.ps1 | iex
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**⚡ Get started**

```bash
brew install --cask unsloth
```

## Özellikler (README'den otomatik)

- Run and train LLMs, MLX, GGUF, diffusion, decision, embedding, audio models: Qwen3.8, GLM-5.3-Flash, Kimi K3, Qwen-Image-2.1, MiniMax-H3, DeepSeek-V4, Gemma 4.
- Agents & Tools: Use local models with Claude Code, Codex, and MCP, including tool calling and code execution.
- Browser & Computer use: Have local LLMs edit your desktop, Edit files & sites, fill out forms, read PDFs
- Sandboxing: Limit file access for commands your model runs.
- Search & RAG: Use private and unlimited web search, deep research, auto-compaction (rolling context window) and RAG.
- Image and video: Run and train image and video diffusion or multimodal models
- Remote & LAN: Access your local models from any device on LAN or remotely through secure Cloudflare HTTPS.
- API: Serve models through an OpenAI compatible API. Connect your ChatGPT/Codex subscription, Claude and cloud providers
- Fine-tuning: Train LLMs, diffusion, decision, TTS, and embedding models 2× faster with 70% less VRAM with no accuracy loss
- Complete support: Supports reinforcement learning, LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8.
- Export & Deploy: Export or Deploy models including GGUF, NVFP4, FP8 and more formats.
- Datasets: Build datasets from PDFs, CSVs, DOCX files, and more with Data Recipes.

## README başlıkları (içerik haritası)

  - ⚡ Get started
      - macOS, Linux, WSL:
      - Windows:
      - Docker:
      - Homebrew:
      - Winget (Windows):
      - Community:
  - ⭐ Features
    - Run & Build with AI
    - Train & Deploy
  - 🚀 Unsloth Start
  - 📥 Install
    - Unsloth Desktop (recommended)
    - Unsloth Studio (web UI)
      - macOS, Linux, WSL:
      - Windows:
      - Homebrew:
      - Docker
      - Launch
      - HTTP Secure Deployment
      - Remote HTTPS & LAN Access
      - Password management & headless starts
      - Developer, Nightly, Uninstall
    - Unsloth Core (code-based)
      - Linux, WSL:
      - Windows:
      - AMD, Intel, DGX Spark, Blackwell:
  - 📒 Free Notebooks
  - 📥 Advanced Installation
      - Developer / Nightly / Experimental installs: macOS, Linux, WSL:
      - Developer / Nightly / Experimental installs: Windows PowerShell:
      - Advanced launch options
      - Vulkan, custom llama.cpp backends:
      - audio.cpp audio engine:
      - Uninstall
      - Deleting model files
  - 💚 Community and Links
    - Thank You to

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/unslothai__unsloth/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile unslothai/unsloth`
