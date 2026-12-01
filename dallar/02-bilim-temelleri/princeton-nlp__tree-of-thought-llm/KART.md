# princeton-nlp/tree-of-thought-llm

> [NeurIPS 2023] Tree of Thoughts: Deliberate Problem Solving with Large Language Models

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2025-01-16 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/princeton-nlp/tree-of-thought-llm |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `8050e67d0e3a0fddc424d7fa5801538722a4c4cc` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 6.088 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 2.2 MB |
| Son push | 2025-01-16 |
| Konular | large-language-models, llm, prompting, tree-of-thoughts, tree-search |
| Kopya | 46 dosya, 19.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Official implementation for paper Tree of Thoughts: Deliberate Problem Solving with Large Language Models with code, prompts, model outputs.

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Setup**

```bash
pip install tree-of-thoughts-llm
```

**Setup**

```bash
git clone https://github.com/princeton-nlp/tree-of-thought-llm
cd tree-of-thought-llm
pip install -r requirements.txt
pip install -e .  # install `tot` package
```

**Quick Start**

```python
import argparse
from tot.methods.bfs import solve
from tot.tasks.game24 import Game24Task

args = argparse.Namespace(backend='gpt-4', temperature=0.7, task='game24', naive_run=False, prompt_sample=None, method_generate='propose', method_evaluate='value', method_select='greedy', n_generate_sample=1, n_evaluate_sample=3, n_select_sample=5)

task = Game24Task()
ys, infos = solve(args, task, 900)
print(ys[0])
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Set up OpenAI API key and store in environment variable OPENAIAPIKEY (see here).
- Install tot package in two ways:
- Option 1: Install from PyPI
- Option 2: Install from source
- naiverun: if True, run naive IO/CoT sampling instead of ToT + BFS.
- promptsample (choices=[standard, cot]): sampling prompt
- methodgenerate (choices=[sample, propose]): thought generator, whether to sample independent thoughts (used in Creative Writing) or propose sequential thoughts (used in Game of 24)
- methodevaluate (choices=[value, vote]): state evaluator, whether to use the value states independently (used in Game of 24) or vote on states together (used in Creative Writing)
- ngeneratesample: number of times to prompt for thought generation
- nevaluatesample: number of times to prompt for state evaluation
- nselectsample: number of states to keep from each step (i.e. b in the paper's ToT + BFS algorithm)
- Set up a new task class in tot/tasks/ and task files in tot/data/. See tot/tasks/game24.py for an example. Add the task to tot/tasks/init.py.
- Set up task-specific prompts in tot/prompts/. See tot/prompts/game24.py for an example. Depending on the nature of the task, choose --methodgenerate (choices=[sample, propose]) and

## README başlıkları (içerik haritası)

- Official Repo of Tree of Thoughts (ToT)
  - Setup
  - Quick Start
  - Paper Experiments
  - Paper Trajectories
  - How to Add A New Task

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/princeton-nlp__tree-of-thought-llm/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile princeton-nlp/tree-of-thought-llm`
