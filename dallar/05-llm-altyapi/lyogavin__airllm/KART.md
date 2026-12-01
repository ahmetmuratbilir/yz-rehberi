# lyogavin/airllm

> AirLLM 2.8T LLM inference with single 4GB GPU

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/lyogavin/airllm |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e8a270d556858dad7d8e15f934506ac9fb39f5d3` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 43.428 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 17.3 MB |
| Son push | 2026-11-25 |
| Konular | chinese-llm, chinese-nlp, finetune, generative-ai, instruct-gpt, instruction-set, llama, llm, lora, open-models, open-source, open-source-models, qlora |
| Kopya | 108 dosya, 10.3 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

AirLLM dramatically reduces inference memory usage, letting 70B large language models run on a single 4GB GPU card — without quantization, distillation, or pruning. You can even ru

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**1. Install package**

```bash
pip install airllm
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Best AI Game Sprite Generator
- Best AI Facial Expression Editor
- Step 1. make sure you have bitsandbytes installed by pip install -U bitsandbytes
- Step 2. make sure airllm version later than 2.0.0: pip install -U airllm
- Step 3. when initialize the model, passing the argument compression ('4bit' or '8bit'):
- compression: supported options: 4bit, 8bit for 4-bit or 8-bit block-wise quantization, or by default None for no compression
- profilingmode: supported options: True to output time consumptions or by default False
- layershardssavingpath: optionally another path to save the split model
- hftoken: huggingface token can be provided here if downloading gated models like: meta-llama/Llama-2-7b-hf
- prefetching: prefetching to overlap the model loading and compute. By default, turned on. For now, only AirLLMLlama2 supports this.
- deleteoriginal: if you don't have too much disk space, you can set deleteoriginal to true to delete the original downloaded hugging face model, only keep the transformed one to sav
- make sure you installed mlx and torch
- you probably need to install python native see more here
- only Apple silicon is supported
- only Llama-style models (LlamaForCausalLM, MistralForCausalLM) run on macOS for now; other architectures raise an error before anything is downloaded
- Baichuan, InternLM, Mistral, etc:

## README başlıkları (içerik haritası)

  - AI Agents Recommendation:
  - Updates
  - Quickstart
    - 1. Install package
    - 2. Inference
  - Model Compression - 3x Inference Speed Up!
      - How to enable model compression speed up:
      - What are the differences between model compression and quantization?
  - Configurations
  - MacOS
  - Chat Models and Streaming Output
  - Example Python Notebook
      - example of other models (ChatGLM, QWen, Baichuan, Mistral, etc):
      - To request other model support: here
  - Supported Models
    - Tiny GPU, huge models
  - Training
    - 1. Prepare a dataset
    - 2. Run training
    - Python API
  - FAQ
    - 1. MetadataIncompleteBuffer
    - 2. ValueError: max() arg is an empty sequence
    - 3. 401 Client Error....Repo model ... is gated.
    - 4. ValueError: Asking to pad but the tokenizer does not have a padding token.
  - Citing AirLLM
  - Contribution

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/lyogavin__airllm/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile lyogavin/airllm`
