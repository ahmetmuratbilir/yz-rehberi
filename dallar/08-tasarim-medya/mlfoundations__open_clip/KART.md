# mlfoundations/open_clip

> An open source implementation of CLIP.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-21 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mlfoundations/open_clip |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `57e8d6395cea4a01c75a0921c37989ef89e3aa6c` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 14.288 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 16.9 MB |
| Son push | 2026-11-21 |
| Konular | computer-vision, contrastive-loss, deep-learning, language-model, multi-modal-learning, pretrained-models, pytorch, zero-shot-classification |
| Kopya | 411 dosya, 15.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

[Paper] [Citations] [[Clip Colab]](https://colab.research.google.com/github/mlfoundations/openclip/blob/main/docs/Interactingwithopen

## Hangi işte kullanılır?

- [08.7 · Görseli anlamak: görsel arama, etiketleme, görsel soru-cevap](../../08-tasarim-medya/GOREVLER.md#k08-7)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Usage**

```text
pip install open_clip_torch
```

**Usage**

```python
import torch
from PIL import Image
import open_clip

model, _, preprocess = open_clip.create_model_and_transforms('ViT-B-32', pretrained='laion2b_s34b_b79k')
model.eval()  # model in train mode by default, impacts some models with BatchNorm or stochastic depth active
tokenizer = open_clip.get_tokenizer('ViT-B-32')

image = preprocess(Image.open("docs/CLIP.png")).unsqueeze(0)
text = tokenizer(["a diagram", "a dog", "a cat"])

with torch.no_grad(), torch.autocast("cuda"):
# ... (kısaltıldı; tamamı README'de)
```

**Usage**

```python
>>> import open_clip
>>> open_clip.list_pretrained()
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- CLAP 2 (NaFlex CLAP): new pretrained audio-text models that take variable-length audio
- NaFlex CLIP: variable-resolution/aspect image towers (timm naflexvit) with token-budget batching (--use-naflex, naflex configs)
- NaFlex GenLIP / GenLAP: generative image/audio captioning with prefix-LM attention (naflexgenlip, naflexgenlap training configs, no pretrained weights yet)
- Modern text towers: RoPE, SwiGLU/ReLU², and RMSNorm options (moderntext- configs), per-batch variable-length text, and Hugging Face ModernBERT towers
- MaMMUT and CoCa v2: MaMMUT (mammut, mammut2) with the released LAION weights, and corrected CoCa configs (coca2)
- Training stack: TrainingTask wrappers, dict-based batches, FSDP2 (--fsdp), torch.compile strategies, and length bucketing
- Safer checkpoint loading: PyTorch 2.6+ is required, all checkpoint loads use weightsonly=True, and OpenAI weights now load from the Hugging Face Hub instead of JIT archives
- Generate testing data
- Run regression tests

## README başlıkları (içerik haritası)

- OpenCLIP
  - What's new in 4.x
  - Approach
  - Usage
    - Pretrained models
    - Loading models
    - Audio-text models (CLAP 2)
  - Fine-tuning on classification tasks
  - Data
    - Conceptual Captions
    - YFCC and other datasets
  - Training CLIP
    - Install
      - Development
      - Testing
    - Sample single-process running code:
    - torch.compile
    - Multi-GPU and Beyond
      - Epochs
      - Patch Dropout
      - Multiple data sources
      - Single-Node
      - Multi-Node
      - SLURM
    - Resuming from a checkpoint:
    - Training CoCa:
    - Generating text with CoCa
    - Fine Tuning CoCa
    - Training with pre-trained language models as text encoder:
    - Loss Curves
    - Logging
  - Evaluation / Zero-Shot
    - Evaluating local checkpoint:
    - Evaluating hosted pretrained checkpoint on ImageNet zero-shot prediction:
    - Evaluating CLAP audio models on zero-shot audio classification:
    - Model distillation
    - Gradient accumulation
    - Int8 Support
    - Support for remote loading/training
    - Pushing Models to Hugging Face Hub
  - The Team
  - Citing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/mlfoundations__open_clip/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mlfoundations/open_clip`
