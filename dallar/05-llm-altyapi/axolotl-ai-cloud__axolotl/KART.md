# axolotl-ai-cloud/axolotl

> Go ahead and axolotl questions

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/axolotl-ai-cloud/axolotl |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `de8549a4406327ab5311f7187a8afaa232645487` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 12.751 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 74.2 MB |
| Son push | 2026-11-25 |
| Konular | fine-tuning, llm |
| Kopya | 2422 dosya, 19.8 MB; .gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

A Free and Open Source LLM Fine-tuning Framework

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
# install uv if you don't already have it installed (restart shell after)
curl -LsSf https://astral.sh/uv/install.sh | sh

# change depending on system
export UV_TORCH_BACKEND=cu130

# create a new virtual environment
uv venv --python 3.12
source .venv/bin/activate

uv pip install torch==2.14.0 torchvision
uv pip install axolotl[deepspeed]
# ... (kısaltıldı; tamamı README'de)
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Installation**

```bash
docker run --gpus '"all"' --ipc=host --rm -it axolotlai/axolotl:main-latest
```

## Özellikler (README'den otomatik)

- Multiple Model Support: Train various models like GPT-OSS, LLaMA, Mistral, Mixtral, Pythia, and many more models available on the Hugging Face Hub.
- Multimodal Training: Fine-tune vision-language models (VLMs) including LLaMA-Vision, Qwen2-VL, Pixtral, LLaVA, SmolVLM2, GLM-4.6V, InternVL 3.5, Gemma 3n, PaddleOCR-VL, Muse Glimme
- Training Methods: Full fine-tuning, LoRA, QLoRA, GPTQ, QAT (int8/int4/FP8/NVFP4/MXFP4), FP8 mixed-precision training, NVFP4/MXFP4 MoE LoRA, Preference Tuning (DPO, IPO, KTO, ORPO),
- Easy Configuration: Re-use a single YAML configuration file across the full fine-tuning pipeline: dataset preprocessing, training, evaluation, quantization, and inference.
- Performance Optimizations: Multipacking, Flash Attention 2/3/4, Xformers, Flex Attention, SageAttention, Liger Kernel, Cut Cross Entropy, ScatterMoE, Sequence Parallelism (SP), LoR
- Flexible Dataset Handling: Load from local, HuggingFace, and cloud (S3, Azure, GCP, OCI) datasets.
- Cloud Ready: We ship Docker images and also PyPI packages for use on cloud platforms and local hardware.

## README başlıkları (içerik haritası)

  - 🎉 Latest Updates
  - ✨ Overview
  - 🚀 Quick Start - LLM Fine-tuning in Minutes
    - Google Colab
    - Installation
      - Using Docker
      - Cloud Providers
    - Your First Fine-tune
  - 📚 Documentation
  - AI Agent Support
  - 🤝 Getting Help
  - 🌟 Contributing
  - 📈 Telemetry
  - 📝 Citing Axolotl

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/axolotl-ai-cloud__axolotl/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile axolotl-ai-cloud/axolotl`
