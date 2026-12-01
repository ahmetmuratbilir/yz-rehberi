# oumi-ai/oumi

> Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM!

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/oumi-ai/oumi |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `01e11ac19fd13bcde746cedca577f9ab06a49680` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 9.442 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 105.9 MB |
| Son push | 2026-11-26 |
| Konular | agentic-ai, dpo, fine-tuning, gemma, gpt-oss, grpo, inference, llama, llm, llm-as-a-judge, llm-evaluation, llms, lora, pytorch, qwen, reinforcement-learning, sft, synthetic-data, tool-calling, vlm |
| Kopya | 1573 dosya, 11.4 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Oumi is a fully open-source platform that streamlines the entire lifecycle of foundation models - from data preparation and training to evaluation and deployment. Whether you're de

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
# Basic installation
uv pip install oumi

# With GPU support
uv pip install 'oumi[gpu]'

# Latest development version
uv pip install git+https://github.com/oumi-ai/oumi.git
```

**Installation**

```bash
# Pull the latest image
docker pull ghcr.io/oumi-ai/oumi:latest

# Run oumi commands
docker run --gpus all -it ghcr.io/oumi-ai/oumi:latest oumi --help

# Train with a mounted config
docker run --gpus all -v $(pwd):/workspace -it ghcr.io/oumi-ai/oumi:latest \
    oumi train --config /workspace/my_config.yaml
```

**Installation**

```bash
curl -LsSf https://oumi.ai/install.sh | bash
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

## Özellikler (README'den otomatik)

- 🔧 Zero Boilerplate: Get started in minutes with ready-to-use recipes for popular models and workflows. No need to write training loops or data pipelines.
- 🏢 Enterprise-Grade: Built and validated by teams training models at scale
- 🎯 Research Ready: Perfect for ML research with easily reproducible experiments, and flexible interfaces for customizing each component.
- 🌐 Broad Model Support: Works with most popular model architectures - from tiny models to the largest ones, text-only to multimodal.
- 🚀 SOTA Performance: Native support for distributed training techniques (FSDP, DeepSpeed, DDP) and optimized inference engines (vLLM, SGLang).
- 🤝 Community First: 100% open source with an active community. No vendor lock-in, no strings attached.

## README başlıkları (içerik haritası)

    - Everything you need to build state-of-the-art foundation models, end-to-end
  - 🔥 News
  - 🔎 About
  - 🚀 Getting Started
  - 🔧 Usage
    - Installation
    - Oumi CLI
    - Running Jobs Remotely
  - 💻 Why use Oumi?
  - 📚 Examples & Recipes
    - Qwen Family
    - 💎 Gemma Family
    - 🐋 DeepSeek R1 Family
    - 🦙 Llama Family
    - 🦅 Falcon family
    - 🧠 gpt-oss Family
    - 🧩 GLM Family
    - 🦉 OLMo 3 Family
    - 🎨 Vision Models
    - 🔍 Even more options
      - Instruct Models
      - Vision-Language Models
      - Base Models
      - Reasoning Models
      - Code Models
      - Math Models
  - 📖 Documentation
  - 🤝 Join the Community

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/oumi-ai__oumi/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile oumi-ai/oumi`
