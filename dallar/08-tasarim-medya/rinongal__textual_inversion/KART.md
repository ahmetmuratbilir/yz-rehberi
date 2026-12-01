# rinongal/textual_inversion

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2023-02-27 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/rinongal/textual_inversion |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `424192de1518a358f1b648e0e781fdbe3f40c210` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 3.054 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 4.3 MB |
| Son push | 2023-02-27 |
| Konular | — |
| Kopya | 140 dosya, 5.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Yet, it is unclear how such freedom can be exercised to generate images of specific unique concepts, modify their appearance, or compose them in new roles and novel scenes. In other words, we ask: how can we use language-guided models to turn our cat into a painting, or imagine a new product based on our favorite toy?

## Hangi işte kullanılır?

- [08.2 · Görsel üretmek](../../08-tasarim-medya/GOREVLER.md#k08-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Setup**

```text
conda env create -f environment.yaml
conda activate ldm
```

**Setup**

```text
mkdir -p models/ldm/text2img-large/
wget -O models/ldm/text2img-large/model.ckpt https://ommer-lab.com/files/latent-diffusion/nitro/txt2img-f8-large/model.ckpt
```

**Usage**

```text
python main.py --base configs/latent-diffusion/txt2img-1p4B-finetune.yaml 
               -t 
               --actual_resume /path/to/pretrained/model.ckpt 
               -n <run_name> 
               --gpus 0, 
               --data_root /path/to/directory/with/images
               --init_word <initialization_word>
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- [x] Release code!
- [x] Optimize gradient storing / checkpointing. Memory requirements, training times reduced by ~55%
- [x] Release data sets
- [ ] Release pre-trained embeddings
- [ ] Add Stable Diffusion support
- Adding "a photo of" to the prompt usually results in better target consistency.
- Results can be seed sensititve. If you're unsatisfied with the model, try re-inverting with a new seed (by adding --seed to the prompt).

## README başlıkları (içerik haritası)

- An Image is Worth One Word: Personalizing Text-to-Image Generation using Textual Inversion
  - Description
  - Updates
  - TODO:
  - Setup
  - Usage
    - Inversion
    - Generation
    - Merging Checkpoints
    - Pretrained Models / Data
  - Stable Diffusion
  - Tips and Tricks
  - Results

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/rinongal__textual_inversion/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile rinongal/textual_inversion`
