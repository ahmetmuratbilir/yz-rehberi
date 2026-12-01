# Kiln-AI/Kiln

> Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, dataset management, MCP, and more.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Kiln-AI/Kiln |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `b3384e6831a821fcf79a93b80b07e9d33d027846` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 5.297 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 71.2 MB |
| Son push | 2026-11-25 |
| Konular | ai, chain-of-thought, collaboration, dataset-generation, evals, evaluation, evaluation-framework, fine-tuning, machine-learning, macos, mcp, ml, ollama, openai, prompt, prompt-engineering, python, rlhf, synthetic-data, windows |
| Kopya | 209 dosya, 2.0 MB; 560 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

A free app and open-source library to build better AI products.

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- 🖥️ Intuitive app - Easy-to-use apps for Mac, Windows, and Linux. One-click install.
- 📊 Eval Builder - Auto-generate evals (judge + synthetic eval dataset), and align to your preference in ~10 minutes.
- 💬 AI Assistant - Your AI data-science partner. Kiln Assistant proposes improvements, optimizes prompts, runs experiments, creates evals, and more.
- 🤝 Git-native collaboration - The app syncs to Git automatically — even for teammates who don't know what Git is.
- 🔍 RAG - Drag-and-drop docs (PDF, image, video, audio) to create a RAG. Auto-generated RAG evals from your own documents.
- 🤖 Subagents - Compose multi-agent hierarchies. Each runs in its own focused context window.
- 🪄 Synthetic Data Generation - Generate data for evals or fine-tuning in minutes.
- 🎛️ Fine-Tuning - Zero-code fine-tuning across 60+ models (Qwen, Llama, GPT, Gemini, …) on Fireworks, Together, and Vertex. Serverless deployment included.
- 🐍 Open Python library - Agents built in the app can be deployed to production. MIT open-source.
- 🧰 …and more - Tools & MCP, Skills, structured outputs, reasoning models, model library (190+ tested).
- One dataset, every technique. Define a task once. Eval it, optimize the prompt, fine-tune a model, generate synthetic data, add RAG — all against the same dataset, with results tha
- Track every axis. Move fast. Don't regress. Keeping agents running well is hard — a prompt change quietly regresses behavior three steps downstream; a model upgrade improves five t
- GUI for the whole team, library for engineers. Kiln's desktop app lets PMs rate outputs, SMEs add training examples, and QA flag regressions — without a terminal. Engineers ship th
- Local-first. Most AI platforms are SaaS-only. Kiln runs entirely on your machine. Bring your own API keys, or go fully offline with Ollama. Your data never leaves your control. Tea
- 190+ models tested across every provider. Skip the guesswork — we've tested every model's capabilities across all major providers. OpenAI, Anthropic, Gemini, Bedrock, Ollama, OpenR

## README başlıkları (içerik haritası)

  - What is Kiln?
  - Highlights
    - Iterate, optimize, and collaborate
    - Build & ship agents
  - App Quickstart
  - Demo
  - Why Kiln?
  - Open-source Python Library
  - Docs
  - Community
  - Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/Kiln-AI__Kiln/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Kiln-AI/Kiln`
