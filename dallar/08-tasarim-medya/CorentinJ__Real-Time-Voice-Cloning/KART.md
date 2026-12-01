# CorentinJ/Real-Time-Voice-Cloning

> Clone a voice in 5 seconds to generate arbitrary speech in real-time

**Durum: Karantina** · Ses klonlama: deepfake ve rıza riski · son güncelleme 2026-03-09 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/CorentinJ/Real-Time-Voice-Cloning |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Ses klonlama: deepfake ve rıza riski |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `890f3a03187195b9829db2079b75c2ba2ab0405c` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 60.253 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 361.1 MB |
| Son push | 2026-03-09 |
| Konular | deep-learning, python, pytorch, tensorflow, tts, voice-cloning |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository is an implementation of Transfer Learning from Speaker Verification to Multispeaker Text-To-Speech Synthesis (SV2TTS) with a vocoder that works in real-time. This was my master's thesis.

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../08-tasarim-medya/GOREVLER.md#raf): Karantina: ses klonlama; rıza ve sahte ses riski. Seslendirme için 08.6

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Check out paperswithcode for other repositories and recent research in the field of speech synthesis.
- Check out Chatterbox for a similar project up to date with the 2025 SOTA in voice cloning
- Install ffmpeg. This is necessary for reading audio files. Check if it's installed by running in a command line
- Install uv for python package management
- Run one of the following commands

## README başlıkları (içerik haritası)

- Real-Time Voice Cloning
    - Papers implemented
  - Heads up
  - Running the toolbox
    - (Optional) Download Pretrained Models
    - (Optional) Download Datasets

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/CorentinJ__Real-Time-Voice-Cloning/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile CorentinJ/Real-Time-Voice-Cloning`

> **Uyarı:** Ses klonlama: deepfake ve rıza riski. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
