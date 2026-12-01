# Physical-Intelligence/openpi

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-08-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Physical-Intelligence/openpi |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `215abfb217dbac7d5f1273282331b9b1866c0479` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 14.766 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 24.7 MB |
| Son push | 2026-08-24 |
| Konular | — |
| Kopya | 140 dosya, 1.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

openpi holds open-source models and packages for robotics, published by the Physical Intelligence team.

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
git clone --recurse-submodules git@github.com:Physical-Intelligence/openpi.git

# Or if you already cloned the repo:
git submodule update --init --recursive
```

**Installation**

```bash
GIT_LFS_SKIP_SMUDGE=1 uv sync
GIT_LFS_SKIP_SMUDGE=1 uv pip install -e .
```

**Setup**

```bash
   cp -r ./src/openpi/models_pytorch/transformers_replace/* .venv/lib/python3.11/site-packages/transformers/
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- the π₀ model, a flow-based vision-language-action model (VLA).
- the π₀-FAST model, an autoregressive VLA, based on the FAST action tokenizer.
- the π₀.₅ model, an upgraded version of π₀ with better open-world generalization trained with knowledge insulation. Note that, in this repository, we currently only support the flow
- [Sept 2025] We released PyTorch support in openpi.
- [Sept 2025] We released pi05, an upgraded version of pi0 with better open-world generalization.
- [Sept 2025]: We have added an improved idle filter for DROID training.
- [Jun 2025]: We have added instructions for using openpi to train VLAs on the full DROID dataset. This is an approximate open-source implementation of the training pipeline used to 
- Convert your data to a LeRobot dataset (which we use for training)
- Defining training configs and running training
- Spinning up a policy server and running inference
- LiberoInputs and LiberoOutputs: Defines the data mapping from the LIBERO environment to the model and vice versa. Will be used for both, training and inference.
- LeRobotLiberoDataConfig: Defines how to process raw LIBERO data from LeRobot dataset for training.
- TrainConfig: Defines fine-tuning hyperparameters, data config, and weight loader.
- ALOHA Simulator
- The π₀-FAST model
- Mixed precision training
- FSDP (fully-sharded data parallelism) training
- LoRA (low-rank adaptation) training
- EMA (exponential moving average) weights during training
- Make sure that you have the latest version of all dependencies installed: uv sync

## README başlıkları (içerik haritası)

- openpi
  - Updates
  - Requirements
  - Installation
  - Model Checkpoints
    - Base Models
    - Fine-Tuned Models
  - Running Inference for a Pre-Trained Model
  - Fine-Tuning Base Models on Your Own Data
    - 1. Convert your data to a LeRobot dataset
    - 2. Defining training configs and running training
    - 3. Spinning up a policy server and running inference
    - More Examples
  - PyTorch Support
    - Setup
    - Converting JAX Models to PyTorch
    - Running Inference with PyTorch
    - Policy Server with PyTorch
    - Finetuning with PyTorch
    - Precision Settings
  - Troubleshooting

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/Physical-Intelligence__openpi/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Physical-Intelligence/openpi`
