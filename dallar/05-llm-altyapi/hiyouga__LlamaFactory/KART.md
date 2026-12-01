# hiyouga/LlamaFactory

> Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024)

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/hiyouga/LlamaFactory |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `aef9c06ff4e24839a282e70e1c8cac211a609814` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 76.284 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 14.1 MB |
| Son push | 2026-11-25 |
| Konular | agent, ai, deepseek, fine-tuning, gemma, gpt, instruction-tuning, large-language-models, llama, llama3, llm, lora, moe, nlp, peft, qlora, quantization, qwen, rlhf, transformers |
| Kopya | 653 dosya, 13.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Follow us and give us a star ⭐: https://github.com/Prism-Shadow/penguin-harness

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install from Source**

```bash
git clone --depth 1 https://github.com/hiyouga/LlamaFactory.git
cd LlamaFactory
pip install -e .
pip install -r requirements/metrics.txt
```

**Install from Docker Image**

```bash
docker run -it --rm --gpus=all --ipc=host hiyouga/llamafactory:latest
```

**Install from Docker Image**

```bash
uv run llamafactory-cli webui
```

## Özellikler (README'den otomatik)

- Various models: LLaMA, LLaVA, Mistral, Mixtral-MoE, Qwen3, Qwen3-VL, DeepSeek, Gemma, GLM, Phi, etc.
- Integrated methods: (Continuous) pre-training, (multimodal) supervised fine-tuning, reward modeling, PPO, DPO, KTO, ORPO, etc.
- Scalable resources: 16-bit full-tuning, freeze-tuning, LoRA and 2/3/4/5/6/8-bit QLoRA via AQLM/AWQ/GPTQ/LLM.int8/HQQ/EETQ.
- Advanced algorithms: GaLore, BAdam, APOLLO, Adam-mini, Muon, OFT, DoRA, LongLoRA, LLaMA Pro, Mixture-of-Depths, LoRA+, LoftQ and PiSSA.
- Practical tricks: FlashAttention-2, Unsloth, Liger Kernel, KTransformers, RoPE scaling, NEFTune and rsLoRA.
- Wide tasks: Multi-turn dialogue, tool using, image understanding, visual grounding, video recognition, audio understanding, etc.
- Experiment monitors: LlamaBoard, TensorBoard, Wandb, MLflow, SwanLab, etc.
- Faster inference: OpenAI-style API, Gradio UI and CLI with vLLM worker or SGLang worker.

## README başlıkları (içerik haritası)

    - Used by Amazon, NVIDIA, Aliyun, etc.
    - Check our new open-source project —🐧 PenguinHarness: Local-first multi-agent app development platform - create, fine-tune, deploy AI apps automatically!
    - Supporters ❤️
    - Easily fine-tune 100+ large language models with zero-code CLI and Web UI
  - Features
    - Day-N Support for Fine-Tuning Cutting-Edge Models
  - Blogs
  - Changelog
  - Supported Models
  - Supported Training Approaches
  - Provided Datasets
  - Requirement
    - Hardware Requirement
  - Getting Started
    - Installation
      - Install from Source
      - Install from Docker Image
      - Install PyTorch
      - Install BitsAndBytes
      - Install Flash Attention-2
      - Install BitsAndBytes
    - Data Preparation
    - Quickstart
    - Fine-Tuning with LLaMA Board GUI (powered by Gradio)
    - Build Docker
    - Deploy with OpenAI-style API and vLLM
    - Download from ModelScope Hub
    - Download from Modelers Hub
    - Use W&B Logger
    - Use SwanLab Logger
  - Projects using LlamaFactory

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/hiyouga__LlamaFactory/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile hiyouga/LlamaFactory`
