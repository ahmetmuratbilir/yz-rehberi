# Stability-AI/generative-models

> Generative Models by Stability AI

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2025-12-16 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Stability-AI/generative-models |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e8cd657656fa5d61688191730d0e03242bf4ed44` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 27.345 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 86.6 MB |
| Son push | 2025-12-16 |
| Konular | — |
| Kopya | 127 dosya, 4.7 MB; 18 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

To run SV4D 2.0 on a single input video of 21 frames:

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation:**

```shell
git clone https://github.com/Stability-AI/generative-models.git
cd generative-models
```

**Installation:**

```shell
# install required packages from pypi
python3 -m venv .pt2
source .pt2/bin/activate
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip3 install -r requirements/pt2.txt
```

**3. Install sgm**

```shell
pip3 install .
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- We are releasing Stable Video 4D 2.0 (SV4D 2.0), an enhanced video-to-4D diffusion model for high-fidelity novel-view video synthesis and 4D asset generation. For research purposes
- SV4D 2.0 was trained to generate 48 frames (12 video frames x 4 camera views) at 576x576 resolution, given a 12-frame input video of the same size, ideally consisting of white-back
- Compared to our previous 4D model SV4D, SV4D 2.0 can generate videos with higher fidelity, sharper details during motion, and better spatio-temporal consistency. It also generalize
- To generate longer novel-view videos, we autoregressively generate 12 frames at a time and use the previous generation as conditioning views for the remaining frames.
- Please check our project page, arxiv paper and video summary for more details.
- python scripts/sampling/simplevideosample4d2.py --inputpath assets/sv4dvideos/camel.gif --outputfolder outputs (after downloading sv4d2.safetensors from HuggingFace into checkpoint
- Download SV4D 2.0 model (sv4d2.safetensors) from here to checkpoints/: huggingface-cli download stabilityai/sv4d2.0 sv4d2.safetensors --local-dir checkpoints
- Run inference: python scripts/sampling/simplevideosample4d2.py --inputpath
- inputpath : The input video can be
- numsteps : default is 50, can decrease to it to shorten sampling time.
- elevationsdeg : specified elevations (reletive to input view), default is 0.0 (same as input view).
- Background removal : For input videos with plain background, (optionally) use rembg to remove background and crop video frames by setting --removebg=True. To obtain higher quality 
- Low VRAM environment : To run on GPUs with low VRAM, try setting --encodingt=1 (of frames encoded at a time) and --decodingt=1 (of frames decoded at a time) or lower video resoluti
- We also train a 8-view model that generates 5 frames x 8 views at a time (same as SV4D).
- Download the model from huggingface: huggingface-cli download stabilityai/sv4d2.0 sv4d28views.safetensors --local-dir checkpoints
- Run inference: python scripts/sampling/simplevideosample4d2.py --modelpath checkpoints/sv4d28views.safetensors --inputpath assets/sv4dvideos/chest.gif --outputfolder outputs
- The 5x8 model takes 5 frames of input at a time. But the inference scripts for both model take 21-frame video as input by default (same as SV3D and SV4D), we run the model autoregr
- Install dependencies before running:
- We are releasing Stable Video 4D (SV4D), a video-to-4D diffusion model for novel-view video synthesis. For research purposes:
- SV4D was trained to generate 40 frames (5 video frames x 8 camera views) at 576x576 resolution, given 5 context frames (the input video), and 8 reference views (synthesised from th

## README başlıkları (içerik haritası)

- Generative Models by Stability AI
  - News
  - The codebase
    - General Philosophy
    - Changelog from the old ldm codebase
  - Installation:
      - 1. Clone the repo
      - 2. Setting up the virtualenv
      - 3. Install sgm
      - 4. Install sdata for training
  - Packaging
  - Inference
    - Invisible Watermark Detection
  - Training:
    - Building New Diffusion Models
      - Conditioner
      - Network
      - Loss
      - Sampler config
    - Dataset Handling

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Stability-AI__generative-models/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Stability-AI/generative-models`
