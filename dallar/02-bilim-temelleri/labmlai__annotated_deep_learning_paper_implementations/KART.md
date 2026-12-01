# labmlai/annotated_deep_learning_paper_implementations

> 🧑‍🏫 60+ Implementations/tutorials of deep learning papers with side-by-side notes 📝; including transformers (original, xl, switch, feedback, vit, ...), optimizers (adam, adabelief, sophia, ...), gans(cyclegan, stylegan2, ...), 🎮 reinforcement learning (ppo, dqn), capsnet, distillation, ... 🧠

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-02 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/labmlai/annotated_deep_learning_paper_implementations |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kurs, kitap ya da cookbook |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `db59a04a8a2c6af922f1656f8c0fd113dd9a51b8` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 67.796 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 152.7 MB |
| Son push | 2026-11-02 |
| Konular | attention, deep-learning, deep-learning-tutorial, gan, literate-programming, lora, machine-learning, neural-networks, optimizers, pytorch, reinforcement-learning, transformer, transformers |
| Kopya | 40 dosya, 0.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Note: use the Annotated Implementation Skill with coding agents to implement any paper with annotations.

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
pip install labml-nn
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- JAX implementation
- Multi-headed attention
- Triton Flash Attention
- Transformer building blocks
- Transformer XL
- Relative multi-headed attention
- Rotary Positional Embeddings
- Attention with Linear Biases (ALiBi)
- Compressive Transformer
- GPT Architecture
- kNN-LM: Generalization through Memorization
- Feedback Transformer
- Switch Transformer
- Fast Weights Transformer
- Attention Free Transformer
- Masked Language Model
- MLP-Mixer: An all-MLP Architecture for Vision
- Pay Attention to MLPs (gMLP)
- Vision Transformer (ViT)
- Generate on a 48GB GPU

## README başlıkları (içerik haritası)

- labml.ai Deep Learning Paper Implementations
  - Paper Implementations
      - ✨ Transformers
      - ✨ Low-Rank Adaptation (LoRA)
      - ✨ Eleuther GPT-NeoX
      - ✨ Diffusion models
      - ✨ Generative Adversarial Networks
      - ✨ Recurrent Highway Networks
      - ✨ LSTM
      - ✨ HyperNetworks - HyperLSTM
      - ✨ ResNet
      - ✨ ConvMixer
      - ✨ Capsule Networks
      - ✨ U-Net
      - ✨ Sketch RNN
      - ✨ Graph Neural Networks
      - ✨ Counterfactual Regret Minimization (CFR)
      - ✨ Reinforcement Learning
      - ✨ Optimizers
      - ✨ Normalization Layers
      - ✨ Distillation
      - ✨ Adaptive Computation
      - ✨ Uncertainty
      - ✨ Activations
      - ✨ Langauge Model Sampling Techniques
      - ✨ Scalable Training/Inference
    - Installation

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/labmlai__annotated_deep_learning_paper_implementations/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile labmlai/annotated_deep_learning_paper_implementations`
