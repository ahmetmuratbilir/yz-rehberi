# lm-sys/RouteLLM

> A framework for serving and evaluating LLM routers - save LLM costs without compromising quality

**Durum: Eskimiş** · yaklaşık 28 aydır güncellenmiyor · son güncelleme 2024-08-10 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/lm-sys/RouteLLM |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `0b64fdafe049e596a3f5657c219329f24af24198` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 5.739 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 5.3 MB |
| Son push | 2024-08-10 |
| Konular | — |
| Kopya | 108 dosya, 16.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

RouteLLM is a framework for serving and evaluating LLM routers.

## Hangi işte kullanılır?

- [05.1 · Hangi modeli ya da servisi kullanacağına karar vermek](../../05-llm-altyapi/GOREVLER.md#k05-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```text
pip install "routellm[serve,eval]"
```

**Installation**

```text
git clone https://github.com/lm-sys/RouteLLM.git
cd RouteLLM
pip install -e .[serve,eval]
```

**Quickstart**

```python
import os
from routellm.controller import Controller

os.environ["OPENAI_API_KEY"] = "sk-XXXXXX"
# Replace with your model provider, we use Anyscale's Mixtral here.
os.environ["ANYSCALE_API_KEY"] = "esecret_XXXXXX"

client = Controller(
  routers=["mf"],
  strong_model="gpt-4-1106-preview",
  weak_model="anyscale/mistralai/Mixtral-8x7B-Instruct-v0.1",
)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Drop-in replacement for OpenAI's client (or launch an OpenAI-compatible server) to route simpler queries to cheaper models.
- Trained routers are provided out of the box, which we have shown to reduce costs by up to 85% while maintaining 95% GPT-4 performance on widely-used benchmarks like MT Bench.
- Benchmarks also demonstrate that these routers achieve the same performance as commercial offerings while being >40% cheaper.
- Easily extend the framework to include new routers and compare the performance of routers across multiple benchmarks.
- First, let's replace our OpenAI client by initializing the RouteLLM controller with the mf router. By default, RouteLLM will use the best-performing config:
- Each routing request has a cost threshold that controls the tradeoff between cost and quality. We should calibrate this based on the types of queries we receive to maximize routing
- Now, let's update the model field when we generate completions to specify the router and threshold to use:
- Local models with Ollama: see this guide
- Gemini - Google AI Studio
- Amazon Bedrock
- Anyscale Endpoints
- routers specifies the list of routers available to the server. For instance, here, the server is started with one available router: mf (see below for the list of routers).
- config specifies the path to the configuration file for the routers. If unspecified, the server will default to using our best-performing configuration (see Configuration for detai
- routers specifies the list of routers to evaluate, for instance, random and bert in this case.
- benchmark specifies the specific benchmark to evaluate the routers on. We currently support: mmlu, gsm8k, and mt-bench.
- mf: Uses a matrix factorization model trained on the preference data (recommended).
- swranking: Uses a weighted Elo calculation for routing, where each vote is weighted according to how similar it is to the user's prompt.
- bert: Uses a BERT classifier trained on the preference data.
- causalllm: Uses a LLM-based classifier tuned on the preference data.
- random: Randomly routes to either model.

## README başlıkları (içerik haritası)

- RouteLLM
  - Installation
  - Quickstart
    - Server & Demo
    - Model Support
  - Motivation
  - Server
    - Threshold Calibration
  - Evaluation
  - Routers
  - Configuration
  - Contribution
    - Adding a new router
    - Adding a new benchmark

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/lm-sys__RouteLLM/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile lm-sys/RouteLLM`
