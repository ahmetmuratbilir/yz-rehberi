# keras-team/keras

> Deep Learning for humans

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/keras-team/keras |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `579bad6a022a0faef964ad35fddb46a81476d555` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 64.452 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 58.9 MB |
| Son push | 2026-11-26 |
| Konular | data-science, deep-learning, jax, machine-learning, neural-networks, python, pytorch, tensorflow |
| Kopya | 1054 dosya, 11.6 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Keras 3 is a multi-backend deep learning framework, with support for JAX, TensorFlow, PyTorch, and OpenVINO (for inference-only). Effortlessly build and train models for computer vision, natural language processing, audio processing,

## Hangi işte kullanılır?

- [02.4 · Kendi verinle küçük bir model eğitmek](../../02-bilim-temelleri/GOREVLER.md#k02-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install with pip**

```text
pip install keras --upgrade
```

**Install with pip**

```text
pip install "keras[gcs]"
```

**Minimal installation**

```text
pip install -r requirements.txt
```

## Özellikler (README'den otomatik)

- Run your high-level Keras workflows on top of any framework -- benefiting at will from the advantages of each framework,
- Write custom components (e.g. layers, models, metrics) that you can use in low-level workflows in any framework.
- You can take a Keras model and train it in a training loop written from scratch in native TF, JAX, or PyTorch.
- You can take a Keras model and use it as part of a PyTorch-native Module or as part of a JAX-native model function.
- Make your ML code future-proof by avoiding framework lock-in.
- As a PyTorch user: get access to power and usability of Keras, at last!
- As a JAX user: get access to a fully-featured, battle-tested, well-documented modeling and training library.

## README başlıkları (içerik haritası)

- Keras 3: Deep Learning for Humans
  - Installation
    - Install with pip
    - Local installation
      - Minimal installation
  - Backend Compatibility Table
      - Adding GPU support
  - Configuring your backend
  - Backwards compatibility
  - Why use Keras 3?

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/keras-team__keras/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile keras-team/keras`
