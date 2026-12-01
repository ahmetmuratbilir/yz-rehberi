# comet-ml/opik

> Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/comet-ml/opik |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `cfdb0665b498bc958845cd5568394fd5ca7222b6` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 23.516 (26 Kasım 2026) |
| Dil | Java |
| Upstream boyutu | 868.7 MB |
| Son push | 2026-11-26 |
| Konular | evaluation, langchain, llama-index, llm, llm-evaluation, llm-observability, llmops, open-source, openai, playground, prompt-engineering |
| Kopya | 219 dosya, 2.0 MB; 526 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

English | 简体中文 | Español | Français | Deutsch | 日本語

## Hangi işte kullanılır?

- [05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek](../../05-llm-altyapi/GOREVLER.md#k05-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**⚡ Quick Start**

```bash
pip install opik
opik configure
```

**⚡ Quick Start**

```python
from opik import track

@track
def my_function(input: str) -> str:
    return input
```

**⚡ Quick Start**

```bash
uvx opik mcp configure
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- AI Agent Tracing & Observability: Deep tracing of LLM calls, conversation logging, and agent activity, with full trace trees for multi-step agents and tool calls.
- LLM Evaluation: Datasets, experiments, and LLM-as-a-judge metrics for hallucination detection, moderation, and RAG assessment.
- Prompt & Agent Optimization: The Opik Agent Optimizer SDK to improve prompts and agents.
- Production-Ready Monitoring: Scalable dashboards and online evaluation rules.
- Opik Guardrails: Features to help you implement safe and responsible AI practices.
- CI/CD Evaluation: A PyTest integration to test LLM pipelines on every commit.
- Development & Tracing:
- Track all LLM calls and traces with detailed context during development and in production (Quickstart).
- Extensive 3rd-party integrations for easy observability: Seamlessly integrate with a growing list of frameworks, supporting many of the largest and most popular ones natively (incl
- Annotate traces and spans with feedback scores via the Python SDK or the UI.
- Experiment with prompts and models in the Prompt Playground.
- Evaluation & Testing:
- Automate your LLM application evaluation with Datasets and Experiments.
- Leverage powerful LLM-as-a-judge metrics for complex tasks like hallucination detection, moderation, and RAG assessment (Answer Relevance, Context Precision).
- Integrate evaluations into your CI/CD pipeline with our PyTest integration.
- Production Monitoring & Optimization:
- Log high volumes of production traces: Opik is designed for scale (40M+ traces/day).
- Monitor feedback scores, trace counts, and token usage over time in the Opik Dashboard.
- Utilize Online Evaluation Rules with LLM-as-a-Judge metrics to identify production issues.
- Leverage Opik Agent Optimizer and Opik Guardrails to continuously improve and secure your LLM applications in production.

## README başlıkları (içerik haritası)

  - 🚀 What is Opik?
  - ⚡ Quick Start
    - Connect your coding agent
  - 📊 How Does Opik Compare?
  - ❓ Frequently Asked Questions
      - Is Opik open source?
      - Can I self-host Opik?
      - Does Opik support AI agent tracing?
      - Does Opik support LLM evaluation?
      - Is Opik tied to a specific agent framework?
  - 🛠️ Opik Server Installation
    - Option 1: Comet.com Cloud (Easiest & Recommended)
    - Option 2: Self-Host Opik for Full Control
      - Self-Hosting with Docker Compose (for Local Development & Testing)
      - Self-Hosting with Kubernetes & Helm (for Scalable Deployments)
  - 💻 Opik Client SDK
    - Python SDK Quick Start
    - 📝 Logging Traces with Integrations
    - 🧑‍⚖️ LLM as a Judge metrics
    - 🔍 Evaluating your LLM Applications
  - ⭐ Star Us on GitHub
  - 🤝 Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/comet-ml__opik/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile comet-ml/opik`
