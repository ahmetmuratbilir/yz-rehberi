# cloneofsimo/lora

> Using Low-rank adaptation to quickly fine-tune diffusion models.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-03-22 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/cloneofsimo/lora |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `d84074b3e3496f1cfa8a3f49b8b9972ef463b483` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 7.555 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 181.5 MB |
| Son push | 2024-03-22 |
| Konular | diffusion, dreambooth, fine-tuning, lora, stable-diffusion |
| Kopya | 44 dosya, 3.6 MB; 17 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Thanks to the generous work of Stability AI and Huggingface, so many people have enjoyed fine-tuning stable diffusion models to fit their needs and generate higher fidelity images.

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
pip install git+https://github.com/cloneofsimo/lora.git
```

**Getting Started**

```bash
export MODEL_NAME="runwayml/stable-diffusion-v1-5"
export INSTANCE_DIR="./data/data_disney"
export OUTPUT_DIR="./exps/output_dsn"

lora_pti \
  --pretrained_model_name_or_path=$MODEL_NAME  \
  --instance_data_dir=$INSTANCE_DIR \
  --output_dir=$OUTPUT_DIR \
  --train_text_encoder \
  --resolution=512 \
  --train_batch_size=1 \
  --gradient_accumulation_steps=4 \
# ... (kısaltıldı; tamamı README'de)
```

**Getting Started**

```python
from lora_diffusion import inject_trainable_lora, extract_lora_ups_down

...

unet = UNet2DConditionModel.from_pretrained(
    pretrained_model_name_or_path,
    subfolder="unet",
)
unet.requires_grad_(False)
unet_lora_params, train_names = inject_trainable_lora(unet)  # This will
# turn off all of the gradients of unet, except for the trainable LoRA params.
optimizer = optim.Adam(
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- Fine-tune Stable diffusion models twice as fast than dreambooth method, by Low-rank Adaptation
- Get insanely small end result (1MB ~ 6MB), easy to share and download.
- Compatible with diffusers
- Support for inpainting
- Sometimes even better performance than full fine-tuning (but left as future work for extensive comparisons)
- Merge checkpoints + Build recipes by merging LoRAs together
- Pipeline to fine-tune CLIP + Unet + token to gain better results.
- Out-of-the box multi-vector pivotal tuning inversion

## README başlıkları (içerik haritası)

- Low-rank Adaptation for Fast Text-to-Image Diffusion Fine-tuning
  - Main Features
- Web Demo
- UPDATES & Notes
    - 2023/02/06
    - 2023/02/01
    - 2023/01/29
    - 2023/01/09
    - 2022/12/22
    - 2022/12/10
- Lengthy Introduction
- Installation
- Getting Started
  - 1. Fine-tuning Stable diffusion with LoRA CLI
  - 2. Other Options
  - Loading, merging, and interpolating trained LORAs with CLIs.
    - Merging full model with LoRA
    - Mergigng Full model with LoRA and changing to original CKPT format
    - Merging LoRA with LoRA
    - Making Text2Img Inference with trained LoRA
    - Making Img2Img Inference with LoRA
    - Merging Lora with Lora, and making inference dynamically using monkeypatchaddlora.
- Tips and Discussions
  - Training tips in general
    - How long should you train?
    - What is a good learning rate for LoRA?
    - What happens to Text Encoder LoRA and Unet LoRA?
- References

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/cloneofsimo__lora/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile cloneofsimo/lora`
