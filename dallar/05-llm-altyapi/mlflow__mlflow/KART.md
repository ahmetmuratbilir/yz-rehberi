# mlflow/mlflow

> The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to debug, evaluate, monitor, and optimize production-quality AI applications while controlling costs and managing access to models and data.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mlflow/mlflow |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `8bb61ce4623948b95ffe8a1deb7d9902d216d11b` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 28.971 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1488.1 MB |
| Son push | 2026-11-26 |
| Konular | agentops, agents, ai, ai-governance, apache-spark, evaluation, langchain, llm-evaluation, llmops, machine-learning, ml, mlflow, mlops, model-management, observability, open-source, openai, prompt-engineering |
| Kopya | 245 dosya, 2.0 MB; 474 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

MLflow is the largest open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams of all sizes to debug, evaluate, monitor, and optimize production-quality AI applications while

## Hangi işte kullanılır?

- [05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek](../../05-llm-altyapi/GOREVLER.md#k05-5) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Get Started in 3 Simple Steps**

```bash
uvx mlflow server
```

**Get Started in 3 Simple Steps**

```python
import mlflow

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.openai.autolog()
```

**Get Started in 3 Simple Steps**

```python
from openai import OpenAI

client = OpenAI()
client.responses.create(
    model="gpt-5.4-mini",
    input="Hello!",
)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Experiment Tracking — Track models, parameters, metrics, and evaluation results across experiments
- Model Evaluation — Automated evaluation tools integrated with experiment tracking
- Model Registry — Collaboratively manage the full lifecycle of ML models
- Deployment — Deploy models to batch and real-time scoring on Docker, Kubernetes, Azure ML, AWS SageMaker, and more
- For help or questions about MLflow usage (e.g. "how do I do X?") visit the documentation.
- In the documentation, you can ask the question to our AI-powered chat bot. Click on the "Ask AI" button at the bottom right.
- Join the virtual events like office hours and meetups.
- To report a bug, file a documentation issue, or submit a feature request, please open a GitHub issue.
- For release announcements and other discussions, please subscribe to our mailing list (mlflow-users@googlegroups.com)
- Submit bug reports and feature requests
- Contribute for good-first-issues and help-wanted
- Writing about MLflow and sharing your experience
- Harutaka Kawamura
- Matthew Prahl
- Pat Sukprasert
- Yuki Watanabe

## README başlıkları (içerik haritası)

  - The Open Source AI Engineering Platform for Agents, LLMs & Models
  - Get Started in 3 Simple Steps
  - LLMs & Agents
  - Model Training
  - Integrations
    - OpenTelemetry
    - Agent Frameworks (Python)
    - Agent Frameworks (TypeScript)
    - Agent Frameworks (Java)
    - Model Providers
    - Gateways
    - Tools & No-Code
  - Hosting MLflow
  - 💭 Support
  - 🤝 Contributing
  - 👥 Core Members

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/mlflow__mlflow/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mlflow/mlflow`
