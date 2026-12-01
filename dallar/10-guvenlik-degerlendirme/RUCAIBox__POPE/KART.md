# RUCAIBox/POPE

> The official GitHub page for ''Evaluating Object Hallucination in Large Vision-Language Models''

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2025-08-21 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/RUCAIBox/POPE |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Ölçüt, veri ya da standart |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `08d957b917e5a378a2f99d35b6293c536a66298b` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 269 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 25.4 MB |
| Son push | 2025-08-21 |
| Konular | — |
| Kopya | 180 dosya, 39.6 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This repo provides the source code & data of our paper: Evaluating Object Hallucination in Large Vision-Language Models (EMNLP 2023).

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- [10/8] 🎉🎉🎉 Our work is accepted to EMNLP 2023！
- [6/25] We upload the caption result used in Table 2. You can find them under ./captiondata.
- [6/3] We incorporate the code for using POPE with SEEM to handle unannotated datasets.
- [6/1] We release the code of POPE.
- autoseg: Whether to use automatic segmentation results. Default = False.
- imgpath: The path to the json file that contains the path of images to be segmented.
- segpath: The path to the segmentation path that containing ground-truth objects in the image.
- segnum: The number of images to be segmented. Default = 1000.
- samplenum: The number of negative objects to be sample for each image. Default = 3.
- imgnum: The number of images for building POPE. Default = 500.
- template: The prompt template. Default = "Is there a {} in the image?".
- dataset: The dataset name used for the filename of the built POPE. Default = "coco".
- savepath: The save path of the built POPE. Default = "./output/"
- {dataset}poperandom.json: The POPE built with random negative sampling strategy. Each question is a dict in the following format:
- {dataset}popepopular.json: The POPE built with popular negative sampling strategy.
- {dataset}popeadversarial.json: The POPE built with adversarial negative sampling strategy.
- {dataset}groundtruthobjects.json: The appearance frequencies of all objects in the selected images.
- {dataset}cooccur.json: The co-occurrence frequencies of all objects in the selected images.

## README başlıkları (içerik haritası)

- POPE: Polling-based Object Probing Evaluation for Object Hallucination
  - Update
  - Collect ground-truth objects
    - From annotations
    - From automatic segmentation results
  - Build POPE
  - Evaluation

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/RUCAIBox__POPE/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile RUCAIBox/POPE`
