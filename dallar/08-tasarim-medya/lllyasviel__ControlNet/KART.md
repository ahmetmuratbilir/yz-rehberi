# lllyasviel/ControlNet

> Let us control diffusion models!

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-02-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/lllyasviel/ControlNet |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ed85cd1e25a5ed592f7d8178495b4483de0331bf` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 34.160 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 122.3 MB |
| Son push | 2024-02-25 |
| Konular | — |
| Kopya | 477 dosya, 19.7 MB; 32 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

ControlNet 1.1 is released. Those new models will be merged to this repo after we make sure that everything is good.

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README başlıkları (içerik haritası)

- News: A nightly version of ControlNet 1.1 is released!
- Below is ControlNet 1.0
    - FAQ
- Stable Diffusion + ControlNet
- Features & News
- Production-Ready Pretrained Models
  - ControlNet with Canny Edge
  - ControlNet with M-LSD Lines
  - ControlNet with HED Boundary
  - ControlNet with User Scribbles
    - Interactive Interface
  - ControlNet with Fake Scribbles
  - ControlNet with Human Pose
  - ControlNet with Semantic Segmentation
  - ControlNet with Depth
  - ControlNet with Normal Map
  - ControlNet with Anime Line Drawing
- Guess Mode / Non-Prompt Mode
- Combining Multiple ControlNets
- Use ControlNet in Any Community Model (SD1.X)
- Annotate Your Own Data
- Train with Your Own Data
- Related Resources

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/lllyasviel__ControlNet/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile lllyasviel/ControlNet`
