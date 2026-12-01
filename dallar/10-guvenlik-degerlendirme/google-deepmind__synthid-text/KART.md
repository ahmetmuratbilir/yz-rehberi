# google-deepmind/synthid-text

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-18 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/google-deepmind/synthid-text |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `6452fbb837d0ad4281ccddb94b0af75d219b1a14` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 1.259 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 2.5 MB |
| Son push | 2026-11-18 |
| Konular | — |
| Kopya | 26 dosya, 8.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository provides a reference implementation of the SynthID Text watermarking and detection capabilities for the [research paper][nature-paper] published in Nature. It is not intended for production use. The core library

## Hangi işte kullanılır?

- [10.6 · YZ ile üretilen içeriği işaretlemek ya da tespit etmek](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-6)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation and usage**

```shell
# Create and activate the virtual environment
python3 -m venv ~/.venvs/synthid
source ~/.venvs/synthid/bin/activate

# Download and install SynthID Text and Jupyter
git clone https://github.com/google-deepmind/synthid-text.git
cd synthid-text
pip install '.[notebook-local]'

# Start the Jupyter server
python -m notebook
```

**Installation and usage**

```shell
# Create and activate the virtual environment
python3 -m venv ~/.venvs/synthid
source ~/.venvs/synthid/bin/activate

# Download and install SynthID Text with test dependencies from source
git clone https://github.com/google-deepmind/synthid-text.git
cd synthid-text
pip install '.[test]'

# Run the test suite
pytest .
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Extends the [Gemma3ForCausalLM][transformers-gemma3] and
- Detects the watermark. This can be done either with the [Frequentist
- Gemma 3 270M IT: Any GPU will work, such as a T4.
- GPT-2: Any runtime will work, though a High-RAM CPU or any GPU will be

## README başlıkları (içerik haritası)

- SynthID Text
  - Installation and usage
    - Local notebook use
    - Running the tests
  - How it works
    - Defining a watermark configuration
    - Applying a watermark
    - Detecting a watermark
  - Human Data
  - Dual-Key Speculative Decoding
  - Citing this work

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/google-deepmind__synthid-text/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile google-deepmind/synthid-text`
