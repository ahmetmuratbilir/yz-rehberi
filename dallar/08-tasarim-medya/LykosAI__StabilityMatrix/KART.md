# LykosAI/StabilityMatrix

> Multi-Platform Package Manager for Stable Diffusion

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans AGPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/LykosAI/StabilityMatrix |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `3e85ca63da1825952c4a8a3087e2e240bc7db580` (2026-11-26) |
| Lisans | AGPL-3.0 |
| Yıldız | 9.080 (26 Kasım 2026) |
| Dil | C# |
| Upstream boyutu | 146.0 MB |
| Son push | 2026-11-24 |
| Konular | ai, automatic1111, avalonia, comfyui, dotnet, python, sd-webui, stable-diffusion, text2image |
| Kopya | 2013 dosya, 17.0 MB; 14 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

[release]: https://github.com/LykosAI/StabilityMatrix/releases/latest [download-win-x64]: https://github.com/LykosAI/StabilityMatrix/releases/latest/download/StabilityMatrix-win-x64.zip [download-linux-appimage-x64]: https://github.com/LykosAI/StabilityMatrix/releases/latest/download/StabilityMatrix-linux-x64.zip

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- Launch arguments editor with predefined or custom options for each Package install
- Configurable Environment Variables

## README başlıkları (içerik haritası)

- Stability Matrix
    - 🖱️ One click install and update for Stable Diffusion Web UI Packages
    - ✨ Inference - A Reimagined Interface for Stable Diffusion, Built-In to Stability Matrix
    - 🚀 Launcher with syntax highlighted terminal emulator, routed GUI input prompts
    - 🗃️ Checkpoint Manager, configured to be shared by all Package installs
    - ☁️ Model Browser to import from [CivitAI][civitai] and [HuggingFace][huggingface]
    - Shared model directory for all your packages
  - Localization
  - Disclaimers

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/LykosAI__StabilityMatrix/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile LykosAI/StabilityMatrix`
