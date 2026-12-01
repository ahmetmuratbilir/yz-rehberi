# microsoft/promptbase

> All things prompt engineering

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-06-04 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/microsoft/promptbase |
| Dal | [09-prompt-baglam](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `bf5d0dcc7f92650e50f351bf3878efbeb6dae385` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 5.779 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1.3 MB |
| Son push | 2024-06-04 |
| Konular | — |
| Kopya | 127 dosya, 1.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

promptbase is an evolving collection of resources, best practices, and example scripts for eliciting the best performance from foundation models like GPT-4. We currently host scrip

## Hangi işte kullanılır?

- [09.2 · Prompt'u ölçerek iyileştirmek](../../09-prompt-baglam/GOREVLER.md#k09-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Dynamic Few Shots: Few-shot learning -- providing several examples of the task and response to a foundation model -- enables models quickly adapt to a specific domain and
- Self-Generated Chain of Thought (CoT): Chain-of-thought (CoT) uses natural language statements, such as “Let’s think step by step,” to explicitly encourage the model to generate a 
- Majority Vote Ensembling: Ensembling refers to combining the output of several algorithms together to yield better predictive performance than any individual algorithm. Frontier mo
- MMLU: https://github.com/hendrycks/test
- Download the data.tar file from the above page
- Extract the contents
- Run mkdir src/promptbase/datasets/mmlu
- Run python ./src/promptbase/format/formatmmlu.py --mmlucsvdir /path/to/extracted/csv/files --outputpath ./src/promptbase/datasets/mmlu
- You will also need to set the following environment variables:
- Run with python -m promptbase mmlu --subject where is one of the MMLU datasets (such as 'abstractalgebra')
- In addition to the individual subjects, the formatmmlu.py script prepares files which enables all to be passed as a subject, which will run on the entire dataset
- HumanEval: https://huggingface.co/datasets/openaihumaneval
- DROP: https://allenai.org/data/drop
- GSM8K: https://github.com/openai/grade-school-math
- MATH: https://huggingface.co/datasets/hendrycks/competitionmath
- Big-Bench-Hard: https://github.com/suzgunmirac/BIG-Bench-Hard

## README başlıkları (içerik haritası)

- promptbase
  - Medprompt and The Power of Prompting
  - Medprompt+ | Extending the power of prompting
  - Running Scripts
  - Dataset Links
  - Other Resources:

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/09-prompt-baglam/microsoft__promptbase/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile microsoft/promptbase`
