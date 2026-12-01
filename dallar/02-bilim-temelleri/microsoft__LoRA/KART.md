# microsoft/LoRA

> Code for loralib, an implementation of "LoRA: Low-Rank Adaptation of Large Language Models"

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-12-17 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/microsoft/LoRA |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `c4593f060e6a368d7bb5af5273b8e42810cdef90` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 13.941 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 34.1 MB |
| Son push | 2024-12-17 |
| Konular | adaptation, deberta, deep-learning, gpt-2, gpt-3, language-model, lora, low-rank, pytorch, roberta |
| Kopya | 1177 dosya, 24.0 MB; 12 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repo contains the source code of the Python package loralib and several examples of how to integrate it with PyTorch models, such as those in Hugging Face.

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quickstart**

```bash
 pip install loralib
 # Alternatively
 # pip install git+https://github.com/microsoft/LoRA
```

**Quickstart**

```python
 # ===== Before =====
 # layer = nn.Linear(in_features, out_features)

 # ===== After ======
 import loralib as lora
 # Add a pair of low-rank adaptation matrices with rank r=16
 layer = lora.Linear(in_features, out_features, r=16)
```

**Quickstart**

```python
 import loralib as lora
 model = BigModel()
 # This sets requires_grad to False for all parameters without the string "lora_" in their names
 lora.mark_only_lora_as_trainable(model)
 # Training loop
 for batch in dataloader:
    ...
```

## Özellikler (README'den otomatik)

- loralib/ contains the source code for the package loralib, which needs to be installed to run the examples we provide;
- examples/NLG/ contains an example implementation of LoRA in GPT-2 using our package, which can be used to reproduce the result in our paper;
- examples/NLU/ contains an example implementation of LoRA in RoBERTa and DeBERTa using our package, which produces competitive results on the GLUE benchmark;
- See how we use loralib in GPT-2, RoBERTa, and DeBERTa v2

## README başlıkları (içerik haritası)

- LoRA: Low-Rank Adaptation of Large Language Models
  - Repository Overview
  - Quickstart
      - Now training can proceed as usual.
  - Additional Notes
  - Contact
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/microsoft__LoRA/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile microsoft/LoRA`
