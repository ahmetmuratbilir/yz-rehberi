# facebookresearch/MobileLLM

> MobileLLM Optimizing Sub-billion Parameter Language Models for On-Device Use Cases. In ICML 2024.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-04-30 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/facebookresearch/MobileLLM |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `6cb80c4064183622a64105c875cdd8a35fc8c56b` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 1.472 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.4 MB |
| Son push | 2026-04-30 |
| Konular | — |
| Kopya | 39 dosya, 2.6 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository contains the training code of MobileLLM introduced in our work: "MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases", published in 

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Jan 2026: 🔥 MobileLLM-R1 has been accepted to ICLR 2026.
- Nov 2025: 🌟 MobileLLM-R1.5 is released. MobileLLM-R1.5-950M outperforms DeepSeek-R1-Distill-Qwen-1.5B on all evaluated math and coding benchmarks, despite having significantly fewe
- Sept 2025: 🔥 Our follow-up work, MobileLLM-R1 is released. With only ~2T pretraining tokens (<5T total), it matches or surpasses Qwen3-0.6B (36T tokens) on MATH, GSM8K, MMLU, and L
- Oct 30, 2024: 🚀 MobileLLM models are publicly available on HuggingFace
- python 3.9, pytorch >= 2.0
- pip install -r requirement.txt
- In pretrain.sh file, specify the --traindatalocalpath to the pre-processed data in Step 2 and --inputmodelfilename to ./configs/{modelsize}/.
- Run bash pretrain.sh
- Run bash eval.sh

## README başlıkları (içerik haritası)

- MobileLLM
  - News
  - Run
    - Step 1. Requirements:
    - Step 2. Data preprocessing
    - Step 3. Training script
    - Evaluation on Wiki
  - Training cost
  - Results on Zero-shot Common Sense Reasoning tasks
    - MobileLLM-125M
    - MobileLLM-350M
    - MobileLLM-600M
    - MobileLLM-1B
    - MobileLLM-1.5B
  - Contact
  - Relevant Projects
  - What's Next?

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/facebookresearch__MobileLLM/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile facebookresearch/MobileLLM`
