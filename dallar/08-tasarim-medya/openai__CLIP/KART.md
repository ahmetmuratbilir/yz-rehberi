# openai/CLIP

> CLIP (Contrastive Language-Image Pretraining),  Predict the most relevant text snippet given an image

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-03-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/openai/CLIP |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `d05afc436d78f1c48dc0dbf8e5980a9d471f35f6` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 34.660 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 8.9 MB |
| Son push | 2026-03-25 |
| Konular | deep-learning, machine-learning |
| Kopya | 22 dosya, 5.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

[Blog] [Paper] [Model Card] [[Colab]](https://colab.research.google.com/github/openai/clip/blo

## Hangi işte kullanılır?

- [08.7 · Görseli anlamak: görsel arama, etiketleme, görsel soru-cevap](../../08-tasarim-medya/GOREVLER.md#k08-7)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Usage**

```bash
$ conda install --yes -c pytorch pytorch=1.7.1 torchvision cudatoolkit=11.0
$ pip install ftfy regex tqdm
$ pip install git+https://github.com/openai/CLIP.git
```

**Usage**

```python
import torch
import clip
from PIL import Image

device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

image = preprocess(Image.open("CLIP.png")).unsqueeze(0).to(device)
text = clip.tokenize(["a diagram", "a dog", "a cat"]).to(device)

with torch.no_grad():
    image_features = model.encode_image(image)
# ... (kısaltıldı; tamamı README'de)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- OpenCLIP: includes larger and independently trained CLIP models up to ViT-G/14
- Hugging Face implementation of CLIP: for easier integration with the HF ecosystem

## README başlıkları (içerik haritası)

- CLIP
  - Approach
  - Usage
  - API
      - clip.availablemodels()
      - clip.load(name, device=..., jit=False)
      - clip.tokenize(text: Union[str, List[str]], contextlength=77)
      - model.encodeimage(image: Tensor)
      - model.encodetext(text: Tensor)
      - model(image: Tensor, text: Tensor)
  - More Examples
    - Zero-Shot Prediction
    - Linear-probe evaluation
  - See Also

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/openai__CLIP/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile openai/CLIP`
