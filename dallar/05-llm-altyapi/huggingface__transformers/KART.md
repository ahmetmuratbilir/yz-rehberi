# huggingface/transformers

> 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, for both inference and training. 

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/huggingface/transformers |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `f3b0be813bab0c3373a548106d9bce0c1a76efc7` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 169.333 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 566.0 MB |
| Son push | 2026-11-25 |
| Konular | audio, deep-learning, deepseek, gemma, glm, hacktoberfest, llm, machine-learning, model-hub, natural-language-processing, nlp, pretrained-models, python, pytorch, pytorch-transformers, qwen, speech-recognition, transformer, vlm |
| Kopya | 211 dosya, 2.0 MB; 859 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

State-of-the-art pretrained models for inference and training

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Pipeline: Preprocess the input, run the model, and postprocess the output for a task with one class.
- Text generation: Generate text with LLMs and VLMs, and control the decoding strategy and streaming.
- Chat with models: Start a chat in your terminal with transformers chat, or pass a chat history to a pipeline.
- Serve CLI: Start a local server compatible with the OpenAI SDK with transformers serve.
- Continuous batching: Raise throughput by adding new requests to the batch as other requests finish.
- Inference engines: Use a Transformers model as the backend for vLLM or SGLang.
- Trainer: Run the training loop with support for mixed precision and torch.compile.
- PEFT: Train a small adapter instead of all of a model's weights.
- FSDP: Shard a model's parameters across GPUs to train models that don't fit on one.
- Tensor parallelism: Split each weight matrix across GPUs so every GPU computes part of each layer.
- Expert parallelism: Place the experts of a mixture-of-experts model on different GPUs and route tokens to them.
- Quantization: Store weights in fewer bits so a model needs less memory.
- Kernels: Load precompiled operations for your hardware from the Hub.
- Attention backends: Switch between attention implementations without changing the model.
- Modular Transformers: Add a model by inheriting from existing models. A converter generates the standalone file.
- Model structure rules: Follow the conventions a checker enforces on every modeling, modular, and configuration file.
- Writing model tests: Write a small amount of model-specific test code, and the test mixins generate more than 100 tests from it.

## README başlıkları (içerik haritası)

  - Try a model
  - Set up your coding agent
  - Run inference
  - Serve models
  - Train models
  - Use less memory and run faster
  - Add or change a model

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/huggingface__transformers/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile huggingface/transformers`
