# jlko/semantic_uncertainty

> Codebase for reproducing the experiments of the semantic uncertainty paper (short-phrase and sentence-length experiments).

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-04-12 · lisans BSD-3-Clause-Clear · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/jlko/semantic_uncertainty |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `a8d9aa8cecd5f3bec09b19ae38ab13552e0846f4` (2026-11-26) |
| Lisans | BSD-3-Clause-Clear |
| Yıldız | 431 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.1 MB |
| Son push | 2024-04-12 |
| Konular | — |
| Kopya | 20 dosya, 0.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository contains the code necessary to reproduce the short-phrase and sentence-length experiments of the Nature submission 'Detecting Hallucinations in Large Language Model

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation Guide**

```text
conda-env update -f environment.yaml
conda activate semantic_uncertainty
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- generateanswers.py: Sample responses (and their likelihods/hidden states) from the models for a set of input questions.
- computeuncertaintymeasures.py: Compute uncertainty metrics given responses.
- analyzeresults.py: Compute aggregate performance metrics given uncertainties.
- $MODEL is one of: [Llama-2-7b, Llama-2-13b, Llama-2-70b, Llama-2-7b-chat, Llama-2-13b-chat, Llama-2-70b-chat, falcon-7b, falcon-40b, falcon-7b-instruct, falcon-40b-instruct, Mistra
- $DATASET is one of [triviaqa, squad, bioasq, nq, svamp],
- and $EXTRACFG='' is empty for short-phrase generations and EXTRACFG=--numfewshot=0 --modelmaxnewtokens=100 --briefprompt=chat --metric=llmgpt-4 --entailmentmodel=gpt-3.5 --no-compu

## README başlıkları (içerik haritası)

- Detecting Hallucinations in Large Language Models Using Semantic Entropy
  - System Requirements
    - Hardware Dependencies
    - Software Dependencies
  - Installation Guide
  - Demo
  - Further Instructions
    - Repository Structure
    - Reproducing the Experiments

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/jlko__semantic_uncertainty/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile jlko/semantic_uncertainty`
