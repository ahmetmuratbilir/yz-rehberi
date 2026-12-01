# gepa-ai/gepa

> Optimize prompts, code, and more with AI-powered Reflective Optimization

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-21 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/gepa-ai/gepa |
| Dal | [09-prompt-baglam](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 7.581 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 117.3 MB |
| Son push | 2026-11-21 |
| Konular | agent-skills, coding-agent, discovery, distributed-evolutionary-algorithms, evolutionary-algorithms, genetic-algorithm, harness, harness-ai, harness-engineering, iterative-methods, iterative-refinement, llm-agents, llm-evaluation, optimization, optimization-algorithms, optimizer, prompt-engineering, prompt-optimization |
| Kopya | 156 dosya, 0.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Optimize any text parameter — prompts, code, agent architectures, configurations — using LLM-based reflection and Pareto-efficient evolutionary search.

## Hangi işte kullanılır?

- [09.2 · Prompt'u ölçerek iyileştirmek](../../09-prompt-baglam/GOREVLER.md#k09-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
pip install gepa
```

**Installation**

```bash
pip install git+https://github.com/gepa-ai/gepa.git
```

**Quick Start**

```python
import gepa

trainset, valset, _ = gepa.examples.aime.init_dataset()

seed_prompt = {
    "system_prompt": "You are a helpful assistant. Answer the question. "
                     "Put your final answer in the format '### <answer>'"
}

result = gepa.optimize(
    seed_candidate=seed_prompt,
    trainset=trainset,
# ... (kısaltıldı; tamamı README'de)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Select a candidate from the Pareto frontier (candidates excelling on different task subsets)
- Execute on a minibatch, capturing full execution traces
- Reflect — an LLM reads the traces (error messages, profiler output, reasoning logs) and diagnoses failures
- Mutate — generate an improved candidate informed by accumulated lessons from all ancestors
- Accept — add to the pool if improved, update the Pareto front
- DSPy — dspy.GEPA for optimizing DSPy programs. Tutorials.
- MLflow — mlflow.genai.optimizeprompts() for automatic prompt improvement.
- Comet ML Opik — Core optimization algorithm in Opik Agent Optimizer.
- Pydantic — Prompt optimization for Pydantic AI.
- OpenAI Cookbook — Self-evolving agents with GEPA.
- HuggingFace Cookbook — Prompt optimization guide.
- Google ADK / Gemini Enterprise Agent Platform — adk optimize powered by GEPA, also shipped inside Google Cloud's Gemini Enterprise Agent Platform Quality Flywheel. ADK docs · Commu
- Microsoft AI: MAI-Thinking-1 — Uses GEPA / DSPy to optimize the Qwen3-30B LLM-judge prompt that filters Code pages in the model's pre-training pipeline (~233B tokens of curated dat
- Input Understanding:
- question is the original multi-hop question posed by the user.
- summary1 is a concise summary of information from a document retrieved in the first hop, which partially addresses the question.
- Purpose and Context:
- Your generated query aims to find the missing pieces of information needed to fully answer the question.
- The multi-hop retrieval system works in stages:
- Key Observations from Examples and Feedback:

## README başlıkları (içerik haritası)

  - What is GEPA?
    - Key Results
  - Installation
  - Quick Start
    - Simple Prompt Optimization
    - With DSPy (Recommended for AI Pipelines)
    - optimizeanything: Beyond Prompts
    - Use GEPA as an Agent Skill
  - How It Works
  - Adapters: Plug GEPA into Any System
  - Integrations
  - Example Optimized Prompts
  - When GEPA Shines
  - Further Reading
  - Contributions

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/09-prompt-baglam/gepa-ai__gepa/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile gepa-ai/gepa`
