# google-research/bert

> TensorFlow code and pre-trained models for BERT

**Durum: Eskimiş** · sahibi repoyu arşivlemiş, güncellenmiyor · son güncelleme 2024-07-23 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/google-research/bert |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `eedf5716ce1268e56f0a50264a88cafad334ac61` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 40.019 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.3 MB |
| Son push | 2024-07-23 · upstream arşivlenmiş, güncellenmiyor |
| Konular | google, natural-language-processing, natural-language-understanding, nlp, tensorflow |
| Kopya | 21 dosya, 0.3 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

\\\\\ New March 11th, 2020: Smaller BERT Models \\\\\

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- batch sizes: 8, 16, 32, 64, 128
- learning rates: 3e-4, 1e-4, 5e-5, 3e-5
- BERT-Large, Uncased (Whole Word Masking):
- BERT-Large, Cased (Whole Word Masking):
- BERT-Base, Multilingual Cased:
- BERT-Base, Multilingual
- BERT-Base, Chinese:
- TensorFlow code for the BERT model architecture (which is mostly a standard
- Pre-trained checkpoints for both the lowercase and cased version of
- TensorFlow code for push-button replication of the most important
- BERT-Large, Uncased (Whole Word Masking):
- BERT-Large, Cased (Whole Word Masking):
- BERT-Base, Uncased:
- BERT-Large, Uncased:
- BERT-Base, Cased:
- BERT-Large, Cased:
- BERT-Base, Multilingual Cased (New, recommended):
- BERT-Base, Multilingual Uncased (Orig, not recommended)
- BERT-Base, Chinese:
- A TensorFlow checkpoint (bertmodel.ckpt) containing the pre-trained

## README başlıkları (içerik haritası)

- BERT
  - Introduction
  - What is BERT?
  - What has been released in this repository?
  - Pre-trained models
  - Fine-tuning with BERT
    - Fine-tuning with Cloud TPUs
    - Sentence (and sentence-pair) classification tasks
      - Prediction from classifier
    - SQuAD 1.1
    - SQuAD 2.0
    - Out-of-memory issues
  - Using BERT to extract fixed feature vectors (like ELMo)
  - Tokenization
  - Pre-training with BERT
    - Pre-training tips and caveats
    - Pre-training data
    - Learning a new WordPiece vocabulary
  - Using BERT in Colab
  - FAQ
      - Is this code compatible with Cloud TPUs? What about GPUs?
      - I am getting out-of-memory errors, what is wrong?
      - Is there a PyTorch version available?
      - Is there a Chainer version available?
      - Will models in other languages be released?
      - Will models larger than BERT-Large be released?
  - Disclaimer
  - Contact information

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/google-research__bert/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile google-research/bert`
