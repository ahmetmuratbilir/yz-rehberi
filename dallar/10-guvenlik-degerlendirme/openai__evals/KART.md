# openai/evals

> Evals is a framework for evaluating LLMs and LLM systems, and an open-source registry of benchmarks.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-04-14 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/openai/evals |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | 4 · Kalite ve test |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `8eac7a7de5215c907fbddc30efdaf316913eccdd` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 19.805 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 6.5 MB |
| Son push | 2026-04-14 |
| Konular | — |
| Kopya | 1728 dosya, 5.5 MB; .gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Evals provide a framework for evaluating large language models (LLMs) or systems built using LLMs. We offer an existing registry of evals to test different dimensions of OpenAI mod

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Setup**

```sh
cd evals
git lfs fetch --all
git lfs pull
```

**Setup**

```sh
git lfs fetch --include=evals/registry/data/${your eval}
git lfs pull
```

**Setup**

```sh
pip install -e .
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Walking through the process for building an eval: build-eval.md
- Exploring an example of implementing custom eval logic: custom-eval.md
- Writing your own completion functions: completion-fns.md
- Review our starter guide for writing evals: Getting Started with OpenAI Evals
- Yes! These are in the examples folder. We recommend that you also read through build-eval.md in order to gain a deeper understanding of what is happening in these examples.
- Yes! In particular, see evals/registry/evals/coqa.yaml. We have implemented small subsets of the CoQA dataset for various eval templates to help illustrate the differences.
- This is a known issue, but you should be able to interrupt it safely and the eval should finish immediately after.
- If you follow an existing eval template to build a basic or model-graded eval, you don't need to write any evaluation code at all! Just provide your data in JSON format and specify

## README başlıkları (içerik haritası)

- OpenAI Evals
  - Setup
    - Downloading evals
    - Making evals
  - Running evals
  - Writing evals
  - FAQ
  - Disclaimer

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/openai__evals/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile openai/evals`
