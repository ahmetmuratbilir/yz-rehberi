# nelson-liu/lost-in-the-middle

> Code and data for "Lost in the Middle: How Language Models Use Long Contexts"

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-01-04 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/nelson-liu/lost-in-the-middle |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `29b8a6d042ce29abccee3db1a73171a107d7e6af` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 405 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 499.0 MB |
| Son push | 2024-01-04 |
| Konular | — |
| Kopya | 30 dosya, 1.0 MB; 18 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository contains accompanying material for Lost in the Middle: How Language Models Use Long Contexts.

## Hangi işte kullanılır?

- [02.1 · Bir iddiayı kaynağıyla doğrulamak](../../02-bilim-temelleri/GOREVLER.md#k02-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```sh
conda create -n lost-in-the-middle python=3.9 --yes
conda activate lost-in-the-middle
```

**Installation**

```sh
pip install -e .
```

**Installation**

```sh
pre-commit install
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Set up a conda environment
- Install package and requirements
- (optional) set up pre-commit hooks for development.
- First, download Contriever retrieval results for each of the queries:
- Then, to generate examples with 20 total documents with the relevant documents at positions 0, 4, 9, 14, and 19, run:

## README başlıkları (içerik haritası)

- Lost in the Middle: How Language Models Use Long Contexts
  - Installation
  - Multi-Document Question Answering Experiments
  - Multi-Document Question Answering Data
    - Generating new multi-document QA data.
  - Key-Value Retrieval Experiments
  - Key-Value Retrieval Data
    - Generating new key-value retrieval data
  - Testing Prompting Templates
  - References

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/nelson-liu__lost-in-the-middle/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile nelson-liu/lost-in-the-middle`
