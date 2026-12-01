# Acly/krita-ai-diffusion

> Streamlined interface for generating images with AI in Krita. Inpaint and outpaint with optional text prompt, no tweaking required.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-21 · lisans GPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Acly/krita-ai-diffusion |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e6ac09e163507e7cc4c522f57177ae621968b105` (2026-11-26) |
| Lisans | GPL-3.0 |
| Yıldız | 10.953 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 32.8 MB |
| Son push | 2026-11-21 |
| Konular | generative-ai, krita-plugin, stable-diffusion |
| Kopya | 616 dosya, 14.5 MB; 9 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları); .gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

✨Features | ⭳ Download | 🛠️Installation | 🎞️ Video | 🖼️Gallery | 📖User Guide | 💬Discussion | 🗣️Discord

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- Inpainting: Use selections for generative fill, expand, to add or remove objects
- Live Painting: Let AI interpret your canvas in real time for immediate feedback. Watch Video
- Upscaling: Upscale and enrich images to 4k, 8k and beyond without running out of memory.
- Diffusion Models: Flux 2, Z-Image, Stable Diffusion 1.5, XL, Illustrious
- Edit Models: Make modifications to images via text instructions
- ControlNet: Scribble, Line art, Canny edge, Pose, Depth, Normals, Segmentation, +more
- IP-Adapter: Reference images, Style and composition transfer, Face swap
- Regions: Assign individual text descriptions to image areas defined by layers.
- Job Queue: Queue and cancel generation jobs while working on your image.
- History: Preview results and browse previous generations and prompts at any time.
- Strong Defaults: Versatile default style presets allow for a streamlined UI.
- Customization: Create your own presets - custom checkpoints, LoRA, samplers and more.

## README başlıkları (içerik haritası)

- Generative AI for Krita
  - Features
  - Getting Started
    - Operating System
      - Hardware support
    - Installation
    - Optional: Custom ComfyUI Server
    - Optional: Object selection tools (Segmentation)
  - Contributing
  - Gallery
  - Technology

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Acly__krita-ai-diffusion/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Acly/krita-ai-diffusion`
