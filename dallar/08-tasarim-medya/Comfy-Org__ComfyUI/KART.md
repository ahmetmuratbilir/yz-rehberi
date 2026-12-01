# Comfy-Org/ComfyUI

> The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the world.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans GPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Comfy-Org/ComfyUI |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ef507153a6b96c22e0ba98ceec824682c61d70fb` (2026-11-26) |
| Lisans | GPL-3.0 |
| Yıldız | 148.619 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 106.8 MB |
| Son push | 2026-11-26 |
| Konular | ai, comfy, comfyui, python, pytorch, stable-diffusion |
| Kopya | 1360 dosya, 22.1 MB; 7 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

The most powerful and modular AI engine for content creation.

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Manual install**

```bash
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
python main.py
```

## Özellikler (README'den otomatik)

- A visual node graph for building and reusing image, video, audio, 3D, and text workflows without code.
- Broad native model support. This is a representative list; browse the workflow library for maintained, ready-to-run templates.
- Image generation: Stable Diffusion 1.5, SDXL, SD3.5, Flux.1, Flux.2, Qwen Image, Z-Image, Hunyuan Image 2.1, HiDream, Lumina Image 2.0, Chroma, Anima, LongCat Image, Ideogram 4, Kr
- Image editing: Flux Kontext, Flux.2 Klein, Qwen Image Edit, HiDream E1.1 and O1, OmniGen2, Boogu, JoyImage Edit, MageFlow Edit, LongCat Image Edit, Fibo 2.0, Flux 3 image klein.
- Video generation: Wan 2.1 and 2.2, LTX-Video 2 and 2.3, HunyuanVideo 1.5, Kandinsky 5 Video, CogVideoX, Cosmos Predict2, Bernini-R, SCAIL 2, and Mochi.
- Audio and video generation: MiniMax H3 and LTX-AV.
- Audio generation: ACE-Step 1.5, Stable Audio 3, MiniMax Music 3 and Yue 2.
- 3D and vision: Hunyuan3D 2.1, TripoSplat, SeedVR2, SUPIR, Depth Anything 3, MoGe, SAM 3 and 3.1, RT-DETRv4, and BiRefNet.
- Text generation: Gemma 3 and 4, Qwen3, Qwen3.5, and Qwen3-VL, including multimodal inputs.
- Efficient local execution with asynchronous queueing, partial graph re-execution, smart VRAM and RAM management, model offloading, and support for quantized models.
- Reusable subgraphs, workflow templates, App Mode, and a local API for integrating workflows into applications.
- Load complete checkpoints or separate diffusion models, VAEs, text encoders, LoRAs, ControlNets, adapters, and upscalers from supported model formats.
- Built-in tools for inpainting, outpainting, reference conditioning, masks and compositing, model merging, upscaling, frame interpolation, segmentation, depth estimation, and media 
- Save and load workflows as JSON. You can also drag any image, video, audio, or 3D file made with ComfyUI onto the canvas to get back the full workflow that made it, seeds included.
- Runs fully offline: core does not download anything unless you request it. Use --offline to disable the optional paid Comfy API nodes and force all built-in functionality to stay o
- Extend ComfyUI with custom nodes, installed and updated through ComfyUI-Manager.
- Configure additional model locations with extramodelpaths.yaml.
- Support for saving and loading high bit depth images and videos: 16 bit PNG images, 32 bit EXR, 10 bit AVIF are supported and more, including HDR.

## README başlıkları (içerik haritası)

- ComfyUI
  - Features
  - Products
  - Installing
    - Comfy Desktop is the recommended way to install ComfyUI
    - Manual install
  - Troubleshooting
  - Contributing
  - Community
  - References

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/Comfy-Org__ComfyUI/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Comfy-Org/ComfyUI`
