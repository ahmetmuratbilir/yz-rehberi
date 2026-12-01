# confident-ai/deepeval

> The LLM Evaluation Framework

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/confident-ai/deepeval |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | 4 · Kalite ve test |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `9dfc47449310b5cc65e3bf478c9442deea647053` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 19.667 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 273.6 MB |
| Son push | 2026-11-26 |
| Konular | evaluation-framework, evaluation-metrics, llm-evaluation, llm-evaluation-framework, llm-evaluation-metrics, python |
| Kopya | 172 dosya, 2.0 MB; 471 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

DeepEval is a simple-to-use, open-source LLM evaluation framework, for evaluating large-language model systems. It is similar to Pytest but specialized for unit testing LLM apps. D

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```text
pip install -U deepeval
```

## Özellikler (README'den otomatik)

- 📐 Large variety of ready-to-use LLM eval metrics (all with explanations) powered by ANY LLM of your choice, statistical methods, or NLP models that run locally on your machine cove
- Custom, All-Purpose Metrics:
- JevEval — a custom metric scored by Jev, a System One model that answers your questions with calibrated probabilities instead of generated text
- G-Eval — a research-backed LLM-as-a-judge metric for evaluating on any custom criteria with human-like accuracy
- DAG — DeepEval's graph-based deterministic LLM-as-a-judge metric builder
- Task Completion — evaluate whether an AI agent accomplished its goal
- Tool Correctness — check if the right tools were called with the right arguments
- Goal Accuracy — measure how accurately the agent achieved the intended goal
- Step Efficiency — evaluate whether the agent took unnecessary steps
- Plan Adherence — check if the agent followed the expected plan
- Plan Quality — evaluate the quality of the agent's plan
- Tool Use — measure quality of tool usage
- Argument Correctness — validate tool call arguments
- Agent Responsiveness — check whether the voice agent answered when it was spoken to
- Turn-Taking Naturalness — measure response latency and interruptions across the call
- Voice Naturalness — evaluate how natural the voice agent sounds
- Transcription Accuracy — check whether the voice agent's speech-to-text heard the caller correctly
- Audio Glitch — detect audio artifacts in the voice agent's speech
- Knowledge Retention — evaluate whether the chatbot retains factual information throughout a conversation
- Conversation Completeness — measure whether the chatbot satisfies user needs throughout a conversation
- Turn Relevancy — evaluate whether the chatbot generates consistently relevant responses throughout a conversation
- Turn Faithfulness — check if the chatbot's responses are factually grounded in retrieval context across turns
- Role Adherence — evaluate whether the chatbot adheres to its assigned role throughout a conversation
- Answer Relevancy — measure how relevant the output is to the input
- Faithfulness — evaluate whether the RAG pipeline's output factually aligns with the retrieval context
- Contextual Recall — measure how well the RAG pipeline's retrieval context aligns with the expected output
- Contextual Precision — evaluate whether relevant nodes in the RAG pipeline's retrieval context are ranked higher
- Contextual Relevancy — measure the overall relevance of the RAG pipeline's retrieval context to the input
- RAGAS — average of answer relevancy, faithfulness, contextual precision, and contextual recall
- MCP Task Completion — evaluate how effectively an MCP-based agent accomplishes a task

## README başlıkları (içerik haritası)

- The LLM Evaluation Framework
- 🔥 Metrics and Features
- 🔌 Integrations
  - Frameworks
  - Voice Agent Connectors
  - ☁️ Platform + Ecosystem
- 🤖 Vibe-Coder QuickStart
- 🚀 Human QuickStart
  - Installation
  - Create an account (highly recommended)
  - Write your first test case
  - Evals With Full Traceability
  - Evaluate Without Pytest Integration
  - Using Standalone Metrics
  - A Note on Env Variables (.env / .env.local)
- DeepEval With Confident AI
- Contributing
- Roadmap
- Authors

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/confident-ai__deepeval/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile confident-ai/deepeval`
