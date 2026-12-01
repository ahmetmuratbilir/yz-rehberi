# haotian-liu/LLaVA

> [NeurIPS'23 Oral] Visual Instruction Tuning (LLaVA) built towards GPT-4V level capabilities and beyond.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-08-12 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/haotian-liu/LLaVA |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `c121f0432da27facab705978f83c4ada465e46fd` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 25.091 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 13.7 MB |
| Son push | 2024-08-12 |
| Konular | chatbot, chatgpt, foundation-models, gpt-4, instruction-tuning, llama, llama-2, llama2, llava, multi-modality, multimodal, vision-language-model, visual-language-learning |
| Kopya | 175 dosya, 19.4 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Visual instruction tuning towards large language and vision models with GPT-4 level capabilities.

## Hangi işte kullanılır?

- [08.7 · Görseli anlamak: görsel arama, etiketleme, görsel soru-cevap](../../08-tasarim-medya/GOREVLER.md#k08-7)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
git clone https://github.com/haotian-liu/LLaVA.git
cd LLaVA
```

**Install**

```shell
conda create -n llava python=3.10 -y
conda activate llava
pip install --upgrade pip  # enable PEP 660 support
pip install -e .
```

**Install**

```text
pip install -e ".[train]"
pip install flash-attn --no-build-isolation
```

## Özellikler (README'den otomatik)

- mmprojectortype mlp2xgelu: the two-layer MLP vision-language connector.
- visiontower openai/clip-vit-large-patch14-336: CLIP ViT-L/14 336px.
- If you are using V100 which is not supported by FlashAttention, you can use the memory-efficient attention implemented in xFormers. Install xformers and replace llava/train/trainme

## README başlıkları (içerik haritası)

- 🌋 LLaVA: Large Language and Vision Assistant
  - Release
  - Install
    - Upgrade to latest code base
    - Quick Start With HuggingFace
  - LLaVA Weights
  - Demo
    - Gradio Web UI
      - Launch a controller
      - Launch a gradio web server.
      - Launch a SGLang worker
      - Launch a model worker
      - Launch a model worker (Multiple GPUs, when GPU VRAM <= 24GB)
      - Launch a model worker (4-bit, 8-bit inference, quantized)
      - Launch a model worker (LoRA weights, unmerged)
    - CLI Inference
  - Train
    - Hyperparameters
    - Download Vicuna checkpoints (automatically)
    - Pretrain (feature alignment)
    - Visual Instruction Tuning
  - Evaluation
    - GPT-assisted Evaluation
  - Related Projects

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/haotian-liu__LLaVA/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile haotian-liu/LLaVA`
