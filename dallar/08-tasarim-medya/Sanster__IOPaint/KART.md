# Sanster/IOPaint

> Image inpainting tool powered by SOTA AI Model. Remove any unwanted object, defect, people from your pictures or erase and replace(powered by stable diffusion) any thing on your pictures.

**Durum: Eskimiş** · sahibi repoyu arşivlemiş, güncellenmiyor · son güncelleme 2025-04-29 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Sanster/IOPaint |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `61a759fb3f332bacdce8b2813f4837495c9b86e0` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 23.282 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 23.5 MB |
| Son push | 2025-04-29 · upstream arşivlenmiş, güncellenmiyor |
| Konular | inpainting, lama, latent-diffusion, mat, pytorch, stable-diffusion, zits |
| Kopya | 332 dosya, 8.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

A free and open-source inpainting & outpainting tool powered by SOTA AI model.

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```bash
# In order to use GPU, install cuda version of pytorch first.
# pip3 install torch==2.1.2 torchvision==0.16.2 --index-url https://download.pytorch.org/whl/cu118
# AMD GPU users, please utilize the following command, only works on linux, as pytorch is not yet supported on Windows with ROCm.
# pip3 install torch==2.1.2 torchvision==0.16.2 --index-url https://download.pytorch.org/whl/rocm5.6

pip3 install iopaint
iopaint start --model=lama --device=cpu --port=8080
```

**Quick Start**

```bash
iopaint start --enable-interactive-seg --interactive-seg-device=cuda
```

**Quick Start**

```bash
iopaint run --model=lama --device=cpu \
--image=/path/to/image_folder \
--mask=/path/to/mask_folder \
--output=output_dir
```

## Özellikler (README'den otomatik)

- Completely free and open-source, fully self-hosted, support CPU & GPU & Apple Silicon
- Windows 1-Click Installer
- OptiClean: macOS & iOS App for object erase
- Supports various AI models to perform erase, inpainting or outpainting task.
- Erase models: These models can be used to remove unwanted object, defect, watermarks, people from image.
- Diffusion models: These models can be used to replace objects or perform outpainting. Some popular used models include:
- runwayml/stable-diffusion-inpainting
- diffusers/stable-diffusion-xl-1.0-inpainting-0.1
- andregn/RealisticVisionV3.0-inpainting
- Lykon/dreamshaper-8-inpainting
- Sanster/anything-4.0-inpainting
- BrushNet
- PowerPaintV2
- Sanster/AnyText
- Fantasy-Studio/Paint-by-Example
- Plugins:
- Segment Anything: Accurate and fast Interactive Object Segmentation
- RemoveBG: Remove image background or generate masks for foreground objects
- Anime Segmentation: Similar to RemoveBG, the model is specifically trained for anime images.
- RealESRGAN: Super Resolution
- GFPGAN: Face Restoration
- RestoreFormer: Face Restoration
- FileManager: Browse your pictures conveniently and save them directly to the output directory.

## README başlıkları (içerik haritası)

- IOPaint
  - Features
  - Quick Start
    - Start webui
    - Plugins
    - Batch processing
  - Development

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Sanster__IOPaint/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Sanster/IOPaint`
