# jwkirchenbauer/lm-watermarking

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2025-09-17 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/jwkirchenbauer/lm-watermarking |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `82922516930c02f8aa322765defdb5863d07a00e` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 711 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 11.9 MB |
| Son push | 2025-09-17 |
| Konular | — |
| Kopya | 250 dosya, 38.7 MB; .gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Official implementation of the watermarking and detection algorithms presented in the papers:

## Hangi işte kullanılır?

- [10.6 · YZ ile üretilen içeriği işaretlemek ya da tespit etmek](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-6) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Demo Usage**

```sh
python app.py
gradio app.py # for hot reloading
# or
python demo_watermark.py --model_name_or_path facebook/opt-6.7b
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- (6/7/23) We're thrilled to announce the release of "On the Reliability of Watermarks for Large Language Models" Our new preprint documents a deep dive into the robustness propertie
- (6/9/23) Initial code release implementing the alternate watermark and detector variants in the new work. Files located in this subdirectory: watermarkreliabilityrelease.
- (9/23/23) Update to the docs with recommendations on parameter settings. Extended implementation (recommended) available in extendedwatermarkprocessor.py.
- (1/16/24) "On the Reliability of Watermarks for Large Language Models" has been accepted for publication and will be presented at ICLR 2024 in Vienna, Austria!
- Logit bias delta: The magnitude of delta determines the strength of the watermark. A sufficiently large value of delta recovers a "hard" watermark that encodes 1 bit of information
- Context width h: Context width is the length of the context which is taken into account when seeding the watermark at each location. The longer the context, the "more random" the r
- Ignoring repeated ngrams: The watermark is only pseudo-random based on the local context. Whenever local context repeats, this constitutes a violation of the assumption that the PR
- Choice of pseudo-random-function (PRF): This choice is only relevant if context width h>1 and determines the robustness of the hash of the context against edits. In our experiments
- Self-Hashing: It is possible to extend the context width of the watermark onto the current token. This effectively extends the context width "for-free" by one. The only downside is
- Gamma: Gamma denotes the fraction of the vocabulary that will be in each green list. We find gamma=0.25 to be slightly more optimal empirically, but this is a minor effect and reas
- Base Key: Our watermark is salted with a small base key of 15485863 (the millionth prime). If you deploy this watermark, we do not advise re-using this key.

## README başlıkları (içerik haritası)

- 💧 A Watermark for Large Language Models 🔍
    - Demo | Paper
    - Updates:
    - Demo Usage
    - How to Watermark - A short guide on watermark hyperparameters
    - How to use the watermark in your own code.
    - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/jwkirchenbauer__lm-watermarking/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile jwkirchenbauer/lm-watermarking`
