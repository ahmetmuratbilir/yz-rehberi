# langfuse/langfuse

> 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open platform for every AI call and every agent. Self-host or use Langfuse Cloud.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/langfuse/langfuse |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `df64daee50d447d27e6aec7a7b9c253c0b4c5fe5` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 37.851 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 290.4 MB |
| Son push | 2026-11-25 |
| Konular | ai-gateway, analytics, evaluation, gateway, langchain, large-language-models, llama-index, llm, llm-evaluation, llm-gateway, llm-observability, llmops, monitoring, observability, open-source, openai, playground, prompt-engineering, prompt-management, self-hosted |
| Kopya | 325 dosya, 1.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

<img src="https://img.shields.io/discord/1111061815649124414?logo=discord&labelColor=%20%235462eb&logoColor=%20%23f5f5f5&color=%20%235462eb"

## Hangi işte kullanılır?

- [05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek](../../05-llm-altyapi/GOREVLER.md#k05-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**🛠️ Manual installation**

```bash
pip install langfuse openai
```

**🛠️ Manual installation**

```bash
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="pk-lf-..."
LANGFUSE_BASE_URL="https://cloud.langfuse.com" # 🇪🇺 EU region
# LANGFUSE_BASE_URL="https://us.cloud.langfuse.com" # 🇺🇸 US region
# LANGFUSE_BASE_URL="https://jp.cloud.langfuse.com" # 🇯🇵 Japan region
# LANGFUSE_BASE_URL="https://hipaa.cloud.langfuse.com" # ⚕️ HIPAA region
```

**🛠️ Manual installation**

```python
from langfuse import observe
from langfuse.openai import openai # OpenAI integration

@observe()
def story():
    return openai.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "What is Langfuse?"}],
    ).choices[0].message.content

@observe()
def main():
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- AI Observability: Instrument your app and start ingesting traces to Langfuse, thereby tracking LLM calls and other relevant logic in your app such as retrieval, embedding, or agent
- Prompt Management helps you centrally manage, version control, and collaboratively iterate on your prompts. Thanks to strong caching on server and client side, you can iterate on p
- Skill Management (beta) brings versioning and labels to agent skills: a SKILL.md with task instructions plus optional supporting files. Promote or roll back versions without changi
- Evaluations are key to the AI agent development workflow, and Langfuse adapts to your needs. It supports LLM-as-a-judge, code evaluators, user feedback collection, manual labeling,
- AI Gateway (beta) gives your organization one endpoint for calls to your model providers. Keep provider credentials in one place, hand out per-user or service account gateway keys,
- Metrics and Dashboards: Track latency, cost, and quality across any dimension with custom dashboards, the metrics API, and alerts.
- Comprehensive API: Langfuse is frequently used to power bespoke AI engineering workflows while using the building blocks provided by Langfuse via the API. An OpenAPI spec, typed SD

## README başlıkları (içerik haritası)

  - ✨ Core Features
  - 📦 Deploy Langfuse
    - Langfuse Cloud
    - Self-Host Langfuse
  - 🔌 Integrations
    - Main Integrations
    - Packages integrated with Langfuse
  - 🚀 Quickstart
    - 🤖 Agentic installation (recommended)
    - 🛠️ Manual installation
      - 1️⃣ Create new project
      - 2️⃣ Log your first LLM call
      - 3️⃣ See traces in Langfuse
  - 💭 Support
  - 🤝 Contributing
  - Dependencies
  - ❤️ Open Source Projects Using Langfuse
  - 🔒 Security & Privacy
    - Telemetry

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/langfuse__langfuse/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile langfuse/langfuse`
