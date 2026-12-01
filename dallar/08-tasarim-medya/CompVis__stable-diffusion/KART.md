# CompVis/stable-diffusion

> A latent text-to-image diffusion model

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-06-18 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/CompVis/stable-diffusion |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `21f890f9da3cfbeaba8e2ac3c425ee9e998d5229` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 73.610 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 42.7 MB |
| Son push | 2024-06-18 |
| Konular | — |
| Kopya | 127 dosya, 17.6 MB; 9 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Stable Diffusion was made possible thanks to a collaboration with Stability AI and Runway and builds upon our previous work:

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- sd-v1-1.ckpt: 237k steps at resolution 256x256 on laion2B-en.
- sd-v1-2.ckpt: Resumed from sd-v1-1.ckpt.
- sd-v1-3.ckpt: Resumed from sd-v1-2.ckpt. 195k steps at resolution 512x512 on "laion-aesthetics v2 5+" and 10\% dropping of the text-conditioning to improve classifier-free guidance
- sd-v1-4.ckpt: Resumed from sd-v1-2.ckpt. 225k steps at resolution 512x512 on "laion-aesthetics v2 5+" and 10\% dropping of the text-conditioning to improve classifier-free guidance
- a Safety Checker Module,
- an invisible watermarking
- Our codebase for the diffusion models builds heavily on OpenAI's ADM codebase
- The implementation of the transformer encoder is from x-transformers by lucidrains.

## README başlıkları (içerik haritası)

- Stable Diffusion
  - Requirements
  - Stable Diffusion v1
    - Weights
    - Text-to-Image with Stable Diffusion
      - Reference Sampling Script
      - Diffusers Integration
    - Image Modification with Stable Diffusion
  - Comments
  - BibTeX

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/CompVis__stable-diffusion/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile CompVis/stable-diffusion`
