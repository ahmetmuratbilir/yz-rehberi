# google/sentencepiece

> Unsupervised text tokenizer for Neural Network-based text generation.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/google/sentencepiece |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ad3ce69d00cbd4ee344668993219564fb47705bb` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 12.182 (26 Kasım 2026) |
| Dil | C++ |
| Upstream boyutu | 47.6 MB |
| Son push | 2026-11-25 |
| Konular | natural-language-processing, neural-machine-translation, word-segmentation |
| Kopya | 203 dosya, 8.4 MB; 9 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

SentencePiece is a fast, lightweight, and unsupervised text tokenizer and detokenizer designed for neural network-based text generation systems (such as Large Language Models) wher

## Hangi işte kullanılır?

- [02.3 · Türkçe metnin token maliyetini ölçmek](../../02-bilim-temelleri/GOREVLER.md#k02-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start (Python)**

```bash
pip install sentencepiece
```

**Quick Start (Python)**

```python
import sentencepiece as spm

# 1. Train a model directly from a raw text file.
# (No pre-tokenization or language-specific preprocessing required!)
spm.SentencePieceTrainer.train(
    input='data/botchan.txt', 
    model_prefix='m', 
    vocab_size=1000
)

# 2. Load the trained model.
sp = spm.SentencePieceProcessor(model_file='m.model')
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- Performance: Written in highly optimized C++. Segmentation speed is around 50,000 sentences per second, with a memory footprint of only ~6MB.
- Self-Contained: The generated .model file contains the entire normalization rules, vocabulary mapping, and segmentation model. You are guaranteed to get the exact same tokenization

## README başlıkları (içerik haritası)

- SentencePiece
  - Quick Start (Python)
    - Basic Example
  - Why SentencePiece?
    - 1. Reversible & Lossless Tokenization (Whitespace as a Basic Symbol)
    - 2. Purely Data-Driven & Language-Independent
    - 3. Subword Regularization & BPE-Dropout
    - 4. Fast, Lightweight, and Self-Contained
  - Performance Benchmark (SentencePiece vs. Hugging Face Fast)
    - Benchmark Setup
    - 1. Unigram Model: T5-base (32k vocab)
    - 2. BPE Model: Gemma 3 (256k vocab)
    - Why performance does not scale linearly:
  - SentencePiece Lite (Zero-Dependency C++20 Runtime)
  - Documentation & Resources

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/google__sentencepiece/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile google/sentencepiece`
