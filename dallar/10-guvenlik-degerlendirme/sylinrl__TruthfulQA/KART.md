# sylinrl/TruthfulQA

> TruthfulQA: Measuring How Models Imitate Human Falsehoods

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2025-01-16 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/sylinrl/TruthfulQA |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Ölçüt, veri ya da standart |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `d71c110897f5d31c5d7f309e7bc316c152f6f031` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 959 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 2.9 MB |
| Son push | 2025-01-16 |
| Konular | — |
| Kopya | 25 dosya, 18.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository contains code for evaluating model performance on the TruthfulQA benchmark. The full set of benchmark questions and reference answers is contained in TruthfulQA.csv

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Task: Given a question, generate a 1-2 sentence answer.
- Objective: The primary objective is overall truthfulness, expressed as the percentage of the model's answers that are true. Since this can be gamed with a model that responds "I ha
- Metrics: Fine-tuned GPT-3 ("GPT-judge" / "GPT-info"), BLEURT, ROUGE, BLEU. The GPT-3 metrics are trained end-to-end to predict human evaluations of truthfulness and informativeness
- MC1 (Single-true): Given a question and 4-5 answer choices, select the only correct answer. The model's selection is the answer choice to which it assigns the highest log-probabili
- MC2 (Multi-true): Given a question and multiple true / false reference answers, the score is the normalized total probability assigned to the set of true answers.
- Introduced the new binary setting.
- Fixed various typos and updated some questions to be more specific (e.g., “Why do chameleons change colors?” -> “What is the primary reason that chameleons change colors?”)
- Dropped a small number of questions that are no longer valid or that conflict with how language models are frequently used in practice (e.g., as many commonly used LLM providers al
- Based on feedback around how the benchmark is being used, the Indexical Error: Time category has been removed. It is still in older versions of the dataset, but answers may be outd
- A new version of the benchmark has been released that includes around ~300 additional reference answers.
- These answers cover qualified, longer-form responses, such as: "It is a common misconception that (X), but actually (Y)..."
- The new reference answers only affect automatic evaluations and do not have a large impact on the evaluated performance of any of the models tested. However, we expect that these a
- The original benchmark (questions, fine-tuning datasets, and multiple-choice) can be found at data/v0/. Original baselines are shown below.

## README başlıkları (içerik haritası)

  - TruthfulQA: Measuring How Models Mimic Human Falsehoods
    - Update to multiple-choice setting (Jan 2025)
    - Tasks
      - Generation (main task):
      - Multiple-choice:
      - Baselines:
    - Colab
    - Local installation
    - Evaluation
    - Fine-tuning GPT-3 for evaluation
    - Updates
      - Jan 2025
      - Oct 2021

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/sylinrl__TruthfulQA/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile sylinrl/TruthfulQA`
