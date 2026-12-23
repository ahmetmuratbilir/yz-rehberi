# roboflow/trackers

> Trackers gives you clean, modular re-implementations of leading multi-object tracking algorithms released under the permissive Apache 2.0 license. You combine them with any detection model you already use.

**Durum: Kullanılabilir** · README beyanı; ölçüm var (2026-12-15), aşağıda · son güncelleme 2026-12-22 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

**Ölçüm (2026-12-15):** MOT17 eğitim videolarında (MOTChallenge, Dendorfer vd. 2020, motchallenge.net; yalnızca sayılar) ultralytics'in AGPL izleyicisiyle aynı düzeyde (yolo11n: MOTA 0,517 / 0,522). Aynı dedektörle 9 karşılaştırmada ByteTrack MOTA'da 8'ini, OC-SORT kimlik sürekliliğinde (IDF1) 5'ini kazandı ve 7'sinde daha az kimlik değişimi yaptı

**Bilinen tuzaklar (ölçümde bulundu):**
- Ziyaret ve bekleme ölçümünde göz hizası kamerada OC-SORT, küçük insanlı yüksek kamerada ByteTrack seç
- Ölçüm iki sahnede ve tek işlemcide yapıldı; kendi kameranda yeniden dene

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/roboflow/trackers |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `3c160fdf338b5e75ced77027cf63a7d8c06b76e7` (2026-12-23) |
| Lisans | Apache-2.0 |
| Yıldız | 4.043 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 15.5 MB |
| Son push | 2026-12-22 |
| Konular | bot-sort, bytetrack, cbiou, dancetrack, mcbyte, mot17, multi-object-tracking, oc-sort, soccernet, sort, sportsmot, trackeval |
| Kopya | 297 dosya, 5.1 MB |

## Değerlendirmemiz

7 ölçütlü testte sınanmadı; ölçüm sonucu yukarıda. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Plug-and-play object tracking in Python (multi-object) for any detection model.

## Hangi işte kullanılır?

- [08.5 · Görüntüde nesne bulmak ve görüntü işlemek](../../08-tasarim-medya/GOREVLER.md#k08-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
pip install trackers
```

**Install**

```bash
pip install git+https://github.com/roboflow/trackers.git
```

**Quick Start**

```python
import cv2
import supervision as sv
from inference import get_model
from trackers import ByteTrackTracker

model = get_model(model_id="rfdetr-medium")
tracker = ByteTrackTracker()

cap = cv2.VideoCapture("video.mp4")
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- Clean-room implementations. Every algorithm is re-implemented from the original paper — not vendored or wrapped. You can read it, understand it, and modify it.
- Apache 2.0, no copyleft. Ship it inside closed-source products — unlike AGPL-3.0 alternatives such as BoxMOT.
- Detector-agnostic. Works with YOLO, DETR, RT-DETR, or any model that produces bounding boxes. No inference library required or assumed.
- supervision.Detections native. Plugs directly into the supervision ecosystem. Pass detections in, get tracked detections back — zero glue code.
- Benchmarked across four datasets. MOT17, SportsMOT, SoccerNet, and DanceTrack — at default parameters and after hyperparameter tuning (McByte: defaults only, by design), so you kno
- Tunable with one extra. Optuna-based hyperparameter search via trackers tune (pip install "trackers[tune]") so you can optimize for your specific scene and detector.
- Camera motion compensation. BoT-SORT and McByte handle moving cameras natively, keeping track IDs stable even when the whole frame shifts.
- Optional appearance ReID. BoT-SORT can fuse visual embeddings with motion for harder association scenes: install trackers[reid] (pulls in the reid package), pass an encoder name su

## README başlıkları (içerik haritası)

- trackers
  - Why trackers?
  - Install
  - Quick Start
  - Track from CLI
  - Algorithms
  - Evaluate
  - Download Datasets
  - Where to go next
  - Contributing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/roboflow__trackers/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile roboflow/trackers`
