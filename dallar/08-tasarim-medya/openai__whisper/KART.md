# openai/whisper

> Robust Speech Recognition via Large-Scale Weak Supervision

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-08-31 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

**Ölçüm (sentetik, 2026-12-16):** ölçülmedi (torch ~1 GB, disk yetmedi). Aynı ağırlıkların CTranslate2 sürümü faster-whisper small, 10 sentetik Türkçe seste kelime hatası %8,6–16,6 ile kart 08.3'ün geçici şampiyonu

**Bilinen tuzaklar (ölçümde bulundu):**
- Sayılar yanlış yazılabilir (619 → 'altı 119'); kart 08.3'ün Kontrol satırını mutlaka uygula

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/openai/whisper |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `86098128c0b4f24f0e2aa2994de830614b474227` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 113.538 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 12.5 MB |
| Son push | 2026-08-31 |
| Konular | — |
| Kopya | 45 dosya, 9.9 MB |

## Değerlendirmemiz

7 ölçütlü testte sınanmadı; ölçüm sonucu yukarıda. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

[Blog] [Paper] [Model card] [Colab example]

## Hangi işte kullanılır?

- [08.3 · Ses kaydını metne çevirmek](../../08-tasarim-medya/GOREVLER.md#k08-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Setup**

```bash
# on Ubuntu or Debian
sudo apt update && sudo apt install ffmpeg

# on Arch Linux
sudo pacman -S ffmpeg

# on MacOS using Homebrew (https://brew.sh/)
brew install ffmpeg

# on Windows using Chocolatey (https://chocolatey.org/)
choco install ffmpeg

# ... (kısaltıldı; tamamı README'de)
```

**Setup**

```bash
pip install setuptools-rust
```

**Command-line usage**

```bash
whisper audio.flac audio.mp3 audio.wav --model turbo
```

## README başlıkları (içerik haritası)

- Whisper
  - Approach
  - Setup
  - Available models and languages
  - Command-line usage
  - Python usage
  - More examples

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/openai__whisper/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile openai/whisper`
