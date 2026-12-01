# mistralai/mistral-inference

> Official inference library for Mistral models

**Durum: Eskimiş** · sahibi repoyu arşivlemiş, güncellenmiyor · son güncelleme 2026-06-16 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mistralai/mistral-inference |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `9eaeb91c17450e09021b6065a1d5cc69876507c8` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 10.819 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 0.6 MB |
| Son push | 2026-06-16 · upstream arşivlenmiş, güncellenmiyor |
| Konular | llm, llm-inference, mistralai |
| Kopya | 27 dosya, 0.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repository is archived and no longer actively maintained. We may launch a new library or a major update in the future if the community needs it or we believe we can bring valu

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```text
pip install mistral-inference
```

**Installation**

```text
cd $HOME && git clone https://github.com/mistralai/mistral-inference
cd $HOME/mistral-inference && poetry install .
```

**Usage**

```sh
export MISTRAL_MODEL=$HOME/mistral_models
mkdir -p $MISTRAL_MODEL
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- mixtral-8x22B-Instruct-v0.3.tar is exactly the same as Mixtral-8x22B-Instruct-v0.1, only stored in .safetensors format
- mixtral-8x22B-v0.3.tar is the same as Mixtral-8x22B-v0.1, but has an extended vocabulary of 32768 tokens.
- codestral-22B-v0.1.tar has a custom non-commercial license, called Mistral AI Non-Production (MNPL) License
- mistral-large-instruct-2407.tar has a custom non-commercial license, called Mistral AI Research (MRL) License
- All of the listed models above support function calling. For example, Mistral 7B Base/Instruct v3 is a minor update to Mistral 7B Base/Instruct v2, with the addition of function ca
- The "coming soon" models will include function calling as well.
- You can download the previous versions of our models from our docs.
- Chat with Codestral
- Chat with Codestral-Mamba
- Chat with Mathstral
- Chat with Mistral Small 3.1 24B Instruct
- Instruction Following:
- Multimodal Instruction Following:
- Function Calling:
- Fill-in-the-middle (FIM):
- Use Mistral models on Mistral AI official API (La Plateforme)
- Use Mistral models via cloud providers

## README başlıkları (içerik haritası)

- Mistral Inference
  - ⚠️ Archived — no longer maintained
  - Installation
    - PyPI
    - Local
  - Model download
    - Direct links
    - From Hugging Face Hub
    - Usage
  - Usage
    - CLI
    - Python
    - Test
  - Deployment
  - Model platforms
  - References

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/mistralai__mistral-inference/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mistralai/mistral-inference`
