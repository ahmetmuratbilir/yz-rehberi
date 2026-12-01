# artidoro/qlora

> QLoRA: Efficient Finetuning of Quantized LLMs

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-06-10 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/artidoro/qlora |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `7f4e95a68dc076bea9b3a413d2b512eca6d004e5` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 11.073 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 30.5 MB |
| Son push | 2024-06-10 |
| Konular | — |
| Kopya | 3 dosya, 0.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repo supports the paper "QLoRA: Efficient Finetuning of Quantized LLMs", an effort to democratize access to LLM research.

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
pip install -U -r requirements.txt
```

**Getting Started**

```bash
python qlora.py --model_name_or_path <path_or_name>
```

**Getting Started**

```bash
python qlora.py –learning_rate 0.0001 --model_name_or_path <path_or_name>
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 7/19/2023 - Added LLaMA 2 example script and updated version requirements
- 7/18/2023 - Fixed non-frozen embeddings when adding new tokens
- Access the live demo here. Note this is the 33B model, the 65B model demo will come later.
- Or host your own Guanaco gradio demo directly in Colab with this notebook. Works with free GPUs for 7B and 13B models.
- Alternatively, can you distinguish ChatGPT from Guanaco? Give it a try!
- Inference notebook
- Finetuning notebook
- Loading in 4 bits is activated through loadin4bit
- The datatype used for the linear layer computations with bnb4bitcomputedtype
- Nested quantization is activated through bnb4bitusedoublequant
- The datatype used for qunatization is specified with bnb4bitquanttype. Note that there are two supported quantization datatypes fp4 (four bit float) and nf4 (normal four bit float)
- Training with an alpaca format dataset:
- Training with a self-instruct format dataset:
- 4-bit inference is slow. Currently, our 4-bit inference implementation is not yet integrated with the 4-bit matrix multiplication
- Resuming a LoRA training run with the Trainer currently not supported by HF.
- Currently, using bnb4bitcomputetype='fp16' can lead to instabilities. For 7B LLaMA, only 80% of finetuning runs complete without error. We have solutions, but they are not integrat
- Make sure that tokenizer.bostokenid = 1 to avoid generation issues.
- If you get an this issue ("illegal memory access") then you should use a newer HF LLaMA conversion or downgrade your PyTorch version.
- Problems with adding new tokens outlined in #214. Embeddings need to be updated and stored/reloaded if you are adding new tokens.

## README başlıkları (içerik haritası)

- QLoRA: Efficient Finetuning of Quantized LLMs
  - Updates
  - Overview
  - Demo
  - Installation
  - Getting Started
    - Tutorials and Demonstrations
    - Quantization
    - Paged Optimizer
    - Guanaco Finetuning
    - Using Local Datasets
    - Multi GPU
  - Sample Outputs
  - Evaluation
  - Known Issues and Limitations

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/artidoro__qlora/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile artidoro/qlora`
