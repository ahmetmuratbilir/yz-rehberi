# huggingface/peft

> 🤗 PEFT: State-of-the-art Parameter-Efficient Fine-Tuning.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/huggingface/peft |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `f8d11b1e9e59e106f9cd1edad5fea0d47f0674cf` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 21.920 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 33.7 MB |
| Son push | 2026-11-25 |
| Konular | adapter, diffusion, fine-tuning, llm, lora, parameter-efficient-learning, peft, python, pytorch, transformers |
| Kopya | 1054 dosya, 16.8 MB; 4 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

State-of-the-art Parameter-Efficient Fine-Tuning (PEFT) methods

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quickstart**

```bash
pip install peft
```

**Quickstart**

```python
import torch
from transformers import AutoModelForCausalLM
from peft import LoraConfig, TaskType, get_peft_model

device = torch.accelerator.current_accelerator().type if hasattr(torch, "accelerator") else "cuda"
model_id = "Qwen/Qwen2.5-3B-Instruct"
model = AutoModelForCausalLM.from_pretrained(model_id, device_map=device)
peft_config = LoraConfig(
    r=16,
    lora_alpha=32,
    task_type=TaskType.CAUSAL_LM,
    # target_modules=["q_proj", "v_proj", ...]  # optionally indicate target modules
# ... (kısaltıldı; tamamı README'de)
```

**Quickstart**

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

device = torch.accelerator.current_accelerator().type if hasattr(torch, "accelerator") else "cuda"
model_id = "Qwen/Qwen2.5-3B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, device_map=device)
model = PeftModel.from_pretrained(model, "qwen2.5-3b-lora")

inputs = tokenizer("Preheat the oven to 350 degrees and place the cookie dough", return_tensors="pt")
outputs = model.generate(**inputs.to(device), max_new_tokens=50)
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- Learn how to finetune meta-llama/Llama-2-7b-hf with QLoRA and the TRL library on a 16GB GPU in the Finetune LLMs on your own consumer hardware using tools from PyTorch and Hugging 
- Learn how to finetune a openai/whisper-large-v2 model for multilingual automatic speech recognition with LoRA and 8-bit quantization in this notebook (see this notebook instead for

## README başlıkları (içerik haritası)

- 🤗 PEFT
  - Quickstart
  - Why you should use PEFT
    - High performance on consumer hardware
    - Quantization
    - Save compute and storage
  - PEFT integrations
    - Diffusers
    - Transformers
    - Accelerate
    - TRL
  - Model support
  - Contribute
  - Citing 🤗 PEFT

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/huggingface__peft/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile huggingface/peft`
