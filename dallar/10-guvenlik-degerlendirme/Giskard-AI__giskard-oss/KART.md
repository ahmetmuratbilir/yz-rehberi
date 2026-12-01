# Giskard-AI/giskard-oss

> 🐢 Open-Source Evaluation & Testing library for LLM Agents

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Giskard-AI/giskard-oss |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | 4 · Kalite ve test |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e48ca61d34bd9d5e92f77fffc401e2c47c23bcfa` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 5.972 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 175.5 MB |
| Son push | 2026-11-25 |
| Konular | agent-evaluation, ai-red-team, ai-security, ai-testing, fairness-ai, llm, llm-eval, llm-evaluation, llm-security, llmops, ml-testing, ml-validation, mlops, rag-evaluation, red-team-tools, responsible-ai, trustworthy-ai |
| Kopya | 469 dosya, 3.2 MB; 3 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Telemetry: optional aggregated analytics via giskard-core. No prompts or outputs are sent. Opt out with export DONOTTRACK=1 or export GISKARDTELEMETRYDISABLED=1 (or the same keys in a .env file in the working directory). Set them before import to skip creating ~/.giskard

## Hangi işte kullanılır?

- [10.3 · Prompt enjeksiyonu ve güvenlik taraması](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```sh
pip install giskard           # checks (+ agents, llm, core)
pip install "giskard[scan]"   # + vulnerability / quality scan
pip install "giskard[openai]" # provider SDK for LLM judges / generators
```

**Quickstart**

```python
from giskard.checks import Scenario, Groundedness


def get_answer(inputs: str) -> str:
    return "Paris"  # replace with your model / agent


scenario = (
    Scenario("test_france_capital")
    .interact(inputs="What is the capital of France?", outputs=get_answer)
    .check(
        Groundedness(
# ... (kısaltıldı; tamamı README'de)
```

**Quickstart**

```python
result = await scenario.run()
result.print_report()
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Catch regressions — verify your system still behaves correctly after changes
- Validate RAG quality — check if answers are grounded in retrieved context
- Enforce safety rules — ensure outputs conform to your content policies
- Evaluate multi-turn agents — test full conversations, not just single exchanges
- Target — your system under test: any sync/async callable (inputs) -> outputs (optionally with trace)
- Scenario — one eval: interactions + checks
- Check — assertion or LLM judge over the trace
- Suite — many scenarios run together
- Red-team your agent — automatically generate adversarial inputs across OWASP LLM Top-10 threat categories
- Run prompt-injection probes — built-in dataset of injection payloads ready to use
- Extend with custom generators — pass your own ScenarioGenerator instances to generatesuite, or register them on vulnerabilitysuitegeneratorregistry

## README başlıkları (içerik haritası)

- Evals, Red Teaming and Test Generation for Agentic Systems
    - Modular, Lightweight, Dynamic and Async-first
  - Install
  - Giskard Checks — create and apply evals for testing agents
    - Concepts
    - Quickstart
  - Giskard Scan — vulnerability scanner for AI agents
    - Quickstart
  - Looking for Giskard v2?
    - Scan — automatically detect performance, bias & security issues
    - RAGET — generate evaluation datasets for RAG applications
- 👋 Community

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/Giskard-AI__giskard-oss/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Giskard-AI/giskard-oss`
