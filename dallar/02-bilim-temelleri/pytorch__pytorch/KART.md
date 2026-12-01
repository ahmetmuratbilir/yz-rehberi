# pytorch/pytorch

> Tensors and Dynamic neural networks in Python with strong GPU acceleration

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/pytorch/pytorch |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `f8a8dd25ad84298ffbd713e8dbdb5bba38ef907d` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 105.761 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1697.1 MB |
| Son push | 2026-11-26 |
| Konular | autograd, deep-learning, gpu, machine-learning, neural-network, numpy, python, tensor |
| Kopya | 270 dosya, 2.0 MB; 503 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

PyTorch is a Python package that provides two high-level features:

## Hangi işte kullanılır?

- [02.2 · Makale kodunu küçük bir örnekle denemek](../../02-bilim-temelleri/GOREVLER.md#k02-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```bash
$ source <CONDA_INSTALL_DIR>/bin/activate
$ conda create -y -n <CONDA_NAME>
$ conda activate <CONDA_NAME>
```

**Installation**

```bash
$ source <CONDA_INSTALL_DIR>\Scripts\activate.bat
$ conda create -y -n <CONDA_NAME>
$ conda activate <CONDA_NAME>
$ call "C:\Program Files\Microsoft Visual Studio\<VERSION>\Community\VC\Auxiliary\Build\vcvarsall.bat" x64
```

**Installation**

```bash
git clone https://github.com/pytorch/pytorch
cd pytorch
# if you are updating an existing checkout
git submodule sync
git submodule update --init --recursive
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Tensor computation (like NumPy) with strong GPU acceleration
- Deep neural networks built on a tape-based autograd system
- A replacement for NumPy to use the power of GPUs.
- A deep learning research platform that provides maximum flexibility and speed.
- Python 3.11 or later
- A compiler that fully supports C++20, such as clang or gcc (gcc 11.3.0 or newer is required, on Linux)
- Visual Studio or Visual Studio Build Tool (Windows only)
- At least 10 GB of free disk space
- 30-60 minutes for the initial build (subsequent rebuilds are much faster)
- NVIDIA cuDNN v9.0 or above
- Compiler compatible with CUDA
- AMD ROCm 4.0 and above installation
- ROCm is currently supported only for Linux systems.
- PyTorch Prerequisites for Intel GPUs instructions.
- Intel GPU is supported for Linux and Windows.
- Tutorials: get you started with understanding and using PyTorch
- Examples: easy to understand PyTorch code across all domains
- The API Reference
- PyTorch Tutorials
- PyTorch Examples

## README başlıkları (içerik haritası)

  - More About PyTorch
    - A GPU-Ready Tensor Library
    - Dynamic Neural Networks: Tape-Based Autograd
    - Python First
    - Imperative Experiences
    - Fast and Lean
    - Extensions Without Pain
  - Installation
    - Binaries
      - NVIDIA Jetson Platforms
    - From Source
      - Prerequisites
      - Get the PyTorch Source
      - Install Dependencies
      - Install PyTorch
    - Docker Image
      - Using pre-built images
      - Building the image yourself
    - Previous Versions
  - Getting Started
  - Resources
  - Communication
  - Releases and Contributing
  - The Team

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/pytorch__pytorch/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile pytorch/pytorch`
