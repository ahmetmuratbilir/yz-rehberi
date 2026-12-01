# karpathy/minbpe

> Minimal, clean code for the Byte Pair Encoding (BPE) algorithm commonly used in LLM tokenization.

**Durum: Eskimiş** · yaklaşık 29 aydır güncellenmiyor · son güncelleme 2024-07-01 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/karpathy/minbpe |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `1acefe89412b20245db5a22d2a02001e547dc602` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 11.085 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.2 MB |
| Son push | 2024-07-01 |
| Konular | — |
| Kopya | 16 dosya, 0.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Minimal, clean code for the (byte-level) Byte Pair Encoding (BPE) algorithm commonly used in LLM tokenization. The BPE algorithm is "byte-level" because it runs on UTF-8 encoded st

## Hangi işte kullanılır?

- [02.3 · Türkçe metnin token maliyetini ölçmek](../../02-bilim-temelleri/GOREVLER.md#k02-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**quick start**

```python
from minbpe import BasicTokenizer
tokenizer = BasicTokenizer()
text = "aaabdaaabac"
tokenizer.train(text, 256 + 3) # 256 are the byte tokens, then do 3 merges
print(tokenizer.encode(text))
# [258, 100, 258, 97, 99]
print(tokenizer.decode([258, 100, 258, 97, 99]))
# aaabdaaabac
tokenizer.save("toy")
# writes two files: toy.model (for loading) and toy.vocab (for viewing)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- minbpe/base.py: Implements the Tokenizer class, which is the base class. It contains the train, encode, and decode stubs, save/load functionality, and there are also a few common u
- minbpe/basic.py: Implements the BasicTokenizer, the simplest implementation of the BPE algorithm that runs directly on text.
- minbpe/regex.py: Implements the RegexTokenizer that further splits the input text by a regex pattern, which is a preprocessing stage that splits up the input text by categories (th
- minbpe/gpt4.py: Implements the GPT4Tokenizer. This class is a light wrapper around the RegexTokenizer (2, above) that exactly reproduces the tokenization of GPT-4 in the tiktoken l
- gnp/minbpe-rs: A Rust implementation of minbpe providing (near) one-to-one correspondence with the Python version
- write a more optimized Python version that could run over large files and big vocabs
- write an even more optimized C or Rust version (think through)
- rename GPT4Tokenizer to GPTTokenizer and support GPT-2/GPT-3/GPT-3.5 as well?
- write a LlamaTokenizer similar to GPT4Tokenizer (i.e. attempt sentencepiece equivalent)

## README başlıkları (içerik haritası)

- minbpe
  - quick start
  - inference: GPT-4 comparison
  - training
  - tests
  - community extensions
  - exercise
  - lecture
  - todos

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/karpathy__minbpe/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile karpathy/minbpe`
