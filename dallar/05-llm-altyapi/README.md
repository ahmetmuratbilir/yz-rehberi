# 05 · LLM altyapısı

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Bu dalda dört soruyu cevaplarsın:
- Modeli nerede çalıştıracağım: API mi, kendi bilgisayarım mı?
- İnce ayar gerekiyor mu?
- Hangi isteği hangi modele göndereceğim?
- Maliyeti ve hataları nasıl izleyeceğim?

## Karar 1: API mi, yerel mi?

| Durum | Seçim |
|---|---|
| En yüksek kalite lazım, veri hassas değil | Sağlayıcı API'si (Claude, GPT, Gemini). Maliyeti azaltmak için [rehber/verimli-kullanim.md](../../rehber/verimli-kullanim.md): önbellek, toplu istek, kısa çıktı |
| Veri makineden çıkmamalı ya da internet yok | Yerel model |
| Çok sayıda kolay istek var | Küçük ya da yerel model + gerekirse yönlendirme |

## Karar 2: yerel model nasıl çalıştırılır?

| İhtiyaç | Önerilen (★) | Alternatifler |
|---|---|---|
| En kolay kurulum, tek komut | ollama/ollama | mozilla-ai/llamafile (model + çalıştırıcı tek dosya) |
| Motorun kendisi, en geniş donanım desteği | ggml-org/llama.cpp (GGUF biçimi) | openvinotoolkit/openvino (Intel), lyogavin/airllm (az bellekle büyük model, yavaş) |
| OpenAI uyumlu yerel sunucu | mudler/LocalAI | bentoml/OpenLLM, jina-ai/serve |
| Sohbet arayüzü | open-webui/open-webui | Mintplex-Labs/anything-llm (belgeyle sohbet dahil) |
| Python'dan model kullanmak | huggingface/transformers | mistralai/mistral-inference (yalnızca Mistral) |
| Mobil ve uç cihaz | RunanywhereAI/runanywhere-sdks | — |

## Karar 3: ince ayar gerekiyor mu?

Önce prompt, few-shot ve RAG dene ([00 reçete 4.4](../../00-dusunce-sistemi/baglantilar.md#receteler)). Biçim, üslup ya da dar bir görev için hâlâ yetmiyorsa:

| Adım | Önerilen (★) | Alternatifler |
|---|---|---|
| Veri seti hazırlamak | ConardLi/easy-dataset | Kiln-AI/Kiln (değerlendirme ve sentetik veri dahil) |
| LoRA ya da QLoRA ile ince ayar | unslothai/unsloth (az VRAM, hızlı) | hiyouga/LlamaFactory (arayüzlü, çok model), axolotl-ai-cloud/axolotl (YAML), modelscope/ms-swift, oumi-ai/oumi, MakazhanAlpamys/Soup |
| Kütüphane düzeyi | huggingface/peft | — |
| Kod yazmadan | h2oai/h2o-llmstudio, ludwig-ai/ludwig | — |
| Alan modeli örneği | maziyarpanahi/openmed (tıp) | Tıbbi kullanım için klinik doğrulama şart |

## Karar 4: yönlendirme ve izleme

- **Yönlendirme:** lm-sys/RouteLLM. Kolay soruyu ucuz modele, zor soruyu güçlü modele gönderir. Kendi verinde kaliteyi mutlaka ölç.
- **LLMOps, yani her çağrının izi:** langfuse/langfuse (★). Alternatifler: comet-ml/opik, Arize-ai/phoenix, Helicone/helicone, mlflow/mlflow. **Yalnızca birini kur.**
- **Ücretsiz API'ler:** Kısa ve tarihli liste [ucretsiz-api.md](ucretsiz-api.md) dosyasında; uzun liste mnfst/awesome-free-llm-apis. tashfeenahmed/freellmapi karantinada; kota toplama sağlayıcı şartlarını ihlal edebilir.

## Kurallar

- **Model lisansını ayrıca oku.** Kod MIT olsa da ağırlıkların lisansı farklı olabilir ([lisanslar](../../00-dusunce-sistemi/guven-ve-risk.md)).
- **Nicemleme (quantization) kaliteyi düşürür.** 4 bitlik bir model senin görevinde yetiyor mu, test setiyle karşılaştır.
- **İnce ayardan sonra eğitimde kullanılmamış bir test setiyle ölç.** Eğitim kaybının düşmesi, görevde iyileşme demek değildir.

## Kaynaklar

- Hu, E. J. ve ark. (2022). LoRA. *ICLR*. · Dettmers, T. ve ark. (2023). QLoRA: Efficient Finetuning of Quantized LLMs. *NeurIPS*.
- Ong, I. ve ark. (2024). RouteLLM: Learning to Route LLMs with Preference Data. arXiv.
- Bornstein ve Radovanovic (2023). a16z LLM uygulama yığını, model ve LLMOps katmanları.

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [ollama/ollama](./ollama__ollama/KART.md) | Önerilir | arac | B | belge | MIT | 188.140 | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. |
| ★ | [huggingface/transformers](./huggingface__transformers/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 169.333 | 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, a |
| ★ | [ggml-org/llama.cpp](./ggml-org__llama.cpp/KART.md) | Önerilir | arac | B | belge | MIT | 136.285 | LLM inference in C/C++ |
| ★ | [unslothai/unsloth](./unslothai__unsloth/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 80.253 | Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, G |
| ★ | [langfuse/langfuse](./langfuse__langfuse/KART.md) | Önerilir | platform | B | belge | NOASSERTION | 37.851 | 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, bu |
| ★ | [lm-sys/RouteLLM](./lm-sys__RouteLLM/KART.md) | Eskimiş | kutuphane | B | tam | Apache-2.0 | 5.739 | A framework for serving and evaluating LLM routers - save LLM costs without compromising quality |
|  | [open-webui/open-webui](./open-webui__open-webui/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 159.572 | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |
|  | [hiyouga/LlamaFactory](./hiyouga__LlamaFactory/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 76.284 | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) |
|  | [Mintplex-Labs/anything-llm](./Mintplex-Labs__anything-llm/KART.md) | Kullanılabilir | platform | B | tam | MIT | 68.648 | Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful local-first agent  |
| ⚠ | [tashfeenahmed/freellmapi](./tashfeenahmed__freellmapi/KART.md) | Karantina | platform | C | submodul | MIT | 58.375 | 10.1 billion tokens per month. 87 free LLM providers. 1,313 free model endpoints. All behind one /v1 endpoint, |
|  | [mudler/LocalAI](./mudler__LocalAI/KART.md) | Kullanılabilir | platform | B | belge | MIT | 50.546 | LocalAI is the open-source AI engine. Run any model - LLMs, vision, voice, image, video - on any hardware. No  |
|  | [lyogavin/airllm](./lyogavin__airllm/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 43.428 | AirLLM 2.8T LLM inference with single 4GB GPU |
|  | [mlflow/mlflow](./mlflow__mlflow/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 28.971 | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to  |
|  | [mozilla-ai/llamafile](./mozilla-ai__llamafile/KART.md) | Kullanılabilir | arac | B | tam | NOASSERTION | 26.723 | Distribute and run LLMs with a single file. |
|  | [comet-ml/opik](./comet-ml__opik/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 23.516 | Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive trac |
|  | [huggingface/peft](./huggingface__peft/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 21.920 | 🤗 PEFT: State-of-the-art Parameter-Efficient Fine-Tuning. |
|  | [jina-ai/serve](./jina-ai__serve/KART.md) | Eskimiş | kutuphane | B | belge | Apache-2.0 | 21.851 | ☁️ Build multimodal AI applications with cloud-native stack |
|  | [modelscope/ms-swift](./modelscope__ms-swift/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 16.172 | Use PEFT or Full-parameter to CPT/SFT/DPO/GRPO 600+ LLMs (Qwen3.8, DeepSeek-V4, GLM-5.1, InternLM3, Llama4, .. |
|  | [ConardLi/easy-dataset](./ConardLi__easy-dataset/KART.md) | Kullanılabilir | platform | B | tam | NOASSERTION | 15.142 | A powerful tool for creating datasets for LLM fine-tuning 、RAG and Eval |
|  | [mnfst/awesome-free-llm-apis](./mnfst__awesome-free-llm-apis/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 14.196 | List of Permanent Free LLM API  (API Keys) |
|  | [axolotl-ai-cloud/axolotl](./axolotl-ai-cloud__axolotl/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.751 | Go ahead and axolotl questions |
|  | [openvinotoolkit/openvino](./openvinotoolkit__openvino/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 12.652 | OpenVINO™ is an open source toolkit for optimizing and deploying AI inference |
|  | [bentoml/OpenLLM](./bentoml__OpenLLM/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.618 | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud. |
|  | [Arize-ai/phoenix](./Arize-ai__phoenix/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 12.426 | AI Observability & Evaluation |
|  | [ludwig-ai/ludwig](./ludwig-ai__ludwig/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 11.792 | Low-code framework for building custom LLMs, neural networks, and other AI models |
|  | [mistralai/mistral-inference](./mistralai__mistral-inference/KART.md) | Eskimiş | kutuphane | B | tam | Apache-2.0 | 10.819 | Official inference library for Mistral models |
|  | [MakazhanAlpamys/Soup](./MakazhanAlpamys__Soup/KART.md) | Kullanılabilir | arac | B | belge | Apache-2.0 | 10.784 | Fine-tune LLMs from one YAML. Layer streaming trains an 8B model on a 4 GB laptop GPU. |
|  | [RunanywhereAI/runanywhere-sdks](./RunanywhereAI__runanywhere-sdks/KART.md) | Kullanılabilir | kutuphane | B | belge | NOASSERTION | 10.354 | Production ready toolkit to run AI locally |
|  | [oumi-ai/oumi](./oumi-ai__oumi/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 9.442 | Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! |
|  | [Helicone/helicone](./Helicone__helicone/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 6.293 | 🧊 Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓 |
|  | [maziyarpanahi/openmed](./maziyarpanahi__openmed/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 5.848 | Local-first healthcare AI: clinical NER and HIPAA PII de-identification on hardware you control. 2,200+ medica |
|  | [Kiln-AI/Kiln](./Kiln-AI__Kiln/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 5.297 | Build, Evaluate, and Optimize AI Systems. Includes evals, RAG, agents, fine-tuning, synthetic data generation, |
|  | [h2oai/h2o-llmstudio](./h2oai__h2o-llmstudio/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 5.200 | H2O LLM Studio - a framework and no-code GUI for fine-tuning LLMs. Documentation: https://docs.h2o.ai/h2o-llms |

<!-- REPOLAR:SON -->
