# vectara/hallucination-leaderboard

> Leaderboard Comparing LLM Performance at Producing Hallucinations when Summarizing Short Documents

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/vectara/hallucination-leaderboard |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Ölçüt, veri ya da standart |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `cbc9ef156496e85912b647612cfb3d0d56aada28` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 3.331 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 528.0 MB |
| Son push | 2026-11-24 |
| Konular | generative-ai, hallucinations, llm |
| Kopya | 18 dosya, 6.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Public LLM leaderboard computed using Vectara's Hallucination Evaluation Model, also known as HHEM. This evaluates how often an LLM introduces hallucinations when summarizing a doc

## Hangi işte kullanılır?

- [05.1 · Hangi modeli ya da servisi kullanacağına karar vermek](../../05-llm-altyapi/GOREVLER.md#k05-1) (alternatif)
- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- First version based on HHEM-1.0, it is available here
- Most recent version, based on the previous dataset is available here
- Not publicly available to avoid overfitting by any LLM
- Contains over 7700 articles from a variery of sources includeing: news, technology, science, medicine, legal, sports, sports, business and education.
- Contains articles in both low and high complexity, from as short as 50 words to as long as 24K words.
- SUMMAC: Re-Visiting NLI-based Models for Inconsistency Detection in Summarization
- TRUE: Re-evaluating Factual Consistency Evaluation
- TrueTeacher: Learning Factual Consistency Evaluation with Large Language Models
- ALIGNSCORE: Evaluating Factual Consistency with A Unified Alignment Function
- MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents
- TOFUEVAL: Evaluating Hallucinations of LLMs on Topic-Focused Dialogue Summarization
- RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models
- FaithBench: A Diverse Hallucination Benchmark for Summarization by Modern LLMs
- Cut the Bull…. Detecting Hallucinations in Large Language Models.
- Introducing the Next Generation of Vectara's Hallucination Leaderboard
- Claude Sonnet 4, Claude Opus 4: Invoked the model using claude-sonnet-4-20250514 and claude-opus-4-20250514
- Claude Opus 4.1: Invoked the model using claude-opus-4-1-20250805.
- Claude Sonnet 4.5, Claude Haiku 4.5: Invoked the model using claude-haiku-4-5-20251001 and claude-sonnet-4-5-20250929
- Cohere Command R: Employed using the model command-r-08-2024 and the /chat endpoint.
- Cohere Command R Plus: Employed using the model command-r-plus-08-2024 and the /chat endpoint.

## README başlıkları (içerik haritası)

- Hallucination Leaderboard
  - Model
  - Dataset
  - Prior Research
  - Methodology
  - Prompt Used
  - API Integration Details
    - Anthropic Model
    - Cohere Models
    - DeepSeek Model
    - Google Closed-Source Models via Vertex AI
    - IBM Models
    - Llama Models
    - Microsoft Models
    - Mistral AI Models
    - Moonshot AI Models
    - OpenAI Models
    - Qwen Models
    - Snowflake Models
    - XAI Model
    - Zhipu AI Model
  - Frequently Asked Questions
  - Additional Resources

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/vectara__hallucination-leaderboard/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile vectara/hallucination-leaderboard`
