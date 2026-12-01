# linshenkx/prompt-optimizer

> An AI prompt optimizer for writing better prompts and getting better AI results.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/linshenkx/prompt-optimizer |
| Dal | [09-prompt-baglam](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `070054087ae881ee099d2b294f0e8828cfb408ae` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 42.501 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 53.6 MB |
| Son push | 2026-11-25 |
| Konular | ai-prompts, ai-tools, llm, prompt, prompt-engineering, prompt-optimization, prompt-optimizer, prompt-testing, prompt-toolkit, prompt-tuning |
| Kopya | 292 dosya, 2.0 MB; 487 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Website | Online Optimizer | Prompt Garden | Docs | Quick Start | Chrome Extension | 💖 Support

## Hangi işte kullanılır?

- [09.2 · Prompt'u ölçerek iyileştirmek](../../09-prompt-baglam/GOREVLER.md#k09-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**7. MCP Server Usage Instructions**

```bash
# MCP Server Configuration
MCP_DEFAULT_MODEL_PROVIDER=openai  # Options: openai, gemini, anthropic, deepseek, grok, siliconflow, zhipu, dashscope, openrouter, modelscope, custom
MCP_LOG_LEVEL=info                 # Log level
```

**7. MCP Server Usage Instructions**

```bash
docker run -d -p 8081:80 \
  -e VITE_OPENAI_API_KEY=your-openai-key \
  -e MCP_DEFAULT_MODEL_PROVIDER=openai \
  --name prompt-optimizer \
  linshen/prompt-optimizer
```

## Özellikler (README'den otomatik)

- 🎯 Intelligent Optimization: One-click prompt optimization with multi-round iterative improvements to enhance AI response accuracy
- 📝 Multiple Optimization Modes: System prompts, user prompts, variable templates, and multi-message context
- ⚖️ Arena Comparisons: Compare models or parameter settings side by side on the same task
- 🔄 Analysis and Compare Evaluation: Supports analysis, single-result evaluation, and multi-result compare evaluation to help determine whether a prompt has truly improved
- 🤖 Multi-model Integration: Support for mainstream AI models including OpenAI, Gemini, DeepSeek, Grok, Zhipu AI, SiliconFlow, MiniMax, etc.
- 🖼️ Image Generation: Support for Text-to-Image (T2I), Image-to-Image (I2I), and Multi-Image generation with models like Gemini, Seedream, Grok
- 🌱 Prompt Sources: Start from manual writing, templates, local imports, or Prompt Garden import codes
- ⭐ Smart Favorites: Resource-aware prompt assets with version history, reproducible examples, media support, source binding, and workspace application
- 📊 Advanced Testing Mode: Context variable management, multi-turn conversation testing, Function Calling support
- 🔒 Secure Architecture: App data is stored locally by default; model requests go to your configured service
- 📱 Multi-platform Support: Available as web application, desktop application, Chrome extension, and Docker deployment
- 🔐 Access Control: Password protection feature for secure deployment
- 🧩 MCP Protocol Support: Supports Model Context Protocol (MCP), enabling integration with MCP-compatible AI applications like Claude Desktop
- 🖼️ Text-to-Image (T2I): Generate images from text prompts
- 🎨 Image-to-Image (I2I): Transform and optimize images based on local files
- 🖼️ Multi-Image Generation: Use multiple input images to constrain subject relationships, sequential semantics, and final generation goals
- 🔌 Multi-model Support: Integrated with mainstream image generation models like Gemini, Seedream, Grok
- ⚙️ Model Parameters: Support model-specific parameter configuration (size, style, etc.)
- 📥 Preview & Download: Real-time preview of generated results with download support
- 🔄 Style Transfer: Learn style, composition, and color from reference images
- 🌱 Optional Prompt Sources: Bring prompts from manual writing, templates, local files, or Prompt Garden
- 📥 Import & Collect: Import prompts with metadata, media, examples, and source binding when available
- ⭐ Resource-aware Assets: Save stable prompts as reusable favorites with version history
- 🔗 Source Binding: Track prompt origins and maintain reproducible examples without requiring a specific source
- 📦 Complete Backup: Export and import favorites with all referenced resources
- 📊 Context Variable Management: Custom variables, batch replacement, variable preview
- 💬 Multi-turn Conversation Testing: Simulate real conversation scenarios to test prompt performance in multi-turn interactions
- 🛠️ Function Calling Support: Function Calling integration with support for OpenAI and Gemini tool calling
- 🔍 Analysis and Evaluation Pipeline: Supports analysis, evaluation, compare evaluation, and evaluation-driven smart rewrite in text modes
- Open Model Manager from the top bar.

## README başlıkları (içerik haritası)

- Prompt Optimizer 🚀
  - 📖 Project Introduction
    - 🎥 Feature Demonstration
  - ✨ Core Features
  - 🚀 Advanced Features
    - Image Generation Mode
    - Prompt Sources & Smart Favorites
    - Advanced Testing Mode
  - Quick Start
    - 1. Use Online Version (Recommended)
    - 2. Web Deployment
      - Vercel Deployment
      - Cloudflare Deployment
    - 3. Download Desktop Application
    - 4. Install Chrome Extension
    - 5. Docker Deployment
    - 6. Docker Compose Deployment
    - 7. MCP Server Usage Instructions
      - Environment Variable Configuration
      - Using MCP in Docker Environment
      - Available Tools
  - ⚙️ API Key Configuration
    - Method 1: Via Interface (Recommended)
    - Method 2: Via Environment Variables
  - Local Development
  - 🗺️ Roadmap
  - 📖 Related Documentation
  - FAQ
    - API Connection Issues
      - Q1: Why can't I connect to the model service after configuring the API key?
      - Q2: How to solve Ollama connection issues?
      - Q3: How to solve CORS issues with commercial APIs (such as Nvidia's DS API, ByteDance's Volcano API)?
      - Q4: I have correctly configured CORS policies for my local model (like Ollama), why can't I still connect using the online version?
    - macOS Desktop Application Issues
      - Q5: macOS shows "damaged" or "unverified developer" when opening the app?
  - 🤝 Contributing
  - 👥 Contact Us

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/09-prompt-baglam/linshenkx__prompt-optimizer/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile linshenkx/prompt-optimizer`
