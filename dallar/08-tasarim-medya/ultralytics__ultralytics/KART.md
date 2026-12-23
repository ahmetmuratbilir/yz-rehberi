# ultralytics/ultralytics

> Ultralytics YOLO27, YOLO26, YOLO11, YOLOv8 — object detection, instance segmentation, semantic segmentation, image classification, pose estimation, object tracking

**Durum: Kullanılabilir** · README beyanı; ölçüm var (2026-12-15), aşağıda · son güncelleme 2026-11-25 · lisans AGPL-3.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

**Ölçüm (2026-12-15):** MOT17 eğitim videolarında (MOTChallenge, Dendorfer vd. 2020, motchallenge.net; yalnızca sayılar) en iyi dedektör YOLO11s 1280 px. Yüksek kamerada 640 px'ten 1280 px'e çıkmak MOTA'yı 0,24'ten 0,45'e taşıdı. Lisansı temiz RF-DETR (Apache-2.0) göz hizasında başa baş, yüksek kamerada çöktü (0,16)

**Bilinen tuzaklar (ölçümde bulundu):**
- AGPL-3.0: kapalı üründe kullanmadan önce lisans kararı ver
- CPU gerçek zamanlıya yetmez: YOLO11s 1280 px ~3 kare/sn, YOLO11n ~6 kare/sn; uçta GPU ya da NPU gerekir
- Tavana yakın kamerada giriş çözünürlüğü dedektör seçiminden daha belirleyici

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ultralytics/ultralytics |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `3a31e32f2e254a13f86ea274d6331e19d0cb4d47` (2026-11-26) |
| Lisans | AGPL-3.0 |
| Yıldız | 63.751 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 66.8 MB |
| Son push | 2026-11-25 |
| Konular | computer-vision, deep-learning, image-classification, instance-segmentation, machine-learning, object-detection, object-tracking, pose-estimation, python, pytorch, rotated-object-detection, segment-anything, semantic-segmentation, tracking, ultralytics, yolo, yolo11, yolo26, yolo27, yolov8 |
| Kopya | 1048 dosya, 10.6 MB |

## Değerlendirmemiz

7 ölçütlü testte sınanmadı; ölçüm sonucu yukarıda. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

中文 | 한국어 | 日本語 | Русский | Deutsch | Français | Español | Português | Italiano | Türkçe | Tiếng Việt | العربية

## Hangi işte kullanılır?

- [08.5 · Görüntüde nesne bulmak ve görüntü işlemek](../../08-tasarim-medya/GOREVLER.md#k08-5)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- mAPval values refer to single-model single-scale performance on the COCO val2017 dataset. See YOLO Performance Metrics for details. Reproduce with yolo detect val data=coco.yaml de
- Speed metrics are averaged over COCO val images with ONNX on CPU and TensorRT10 on an NVIDIA T4 GPU.
- mAPval values are for single-model single-scale on the COCO val2017 dataset. See YOLO Performance Metrics for details. Reproduce with yolo segment val data=coco.yaml device=0 nms=F
- Speed metrics are averaged over COCO val images with ONNX on CPU and TensorRT10 on an NVIDIA T4 GPU.
- mIoUval values are for single-model single-scale on the Cityscapes validation set. Reproduce with yolo semantic val data=cityscapes.yaml device=0 imgsz=2048
- Speed metrics are averaged over Cityscapes validation images using an RTX3090 instance. Reproduce with yolo semantic val data=cityscapes.yaml batch=1 device=0|cpu imgsz=2048
- δNYU1 is the fraction of pixels where the predicted depth is within a factor of 1.25 of the ground truth, on the NYU Depth V2 Eigen test split (654 images) with multi-scale + horiz
- Single-scale accuracy without TTA is reproducible with yolo depth val model=yolo26n-depth.pt data=nyu-depth.yaml imgsz=768 device=0 (substitute model= for each size), which uses me
- absrel is the mean absolute relative error between predicted and ground-truth depth values.
- rmse is the root mean squared error in meters.
- Speed is inference-only latency (pre/post-processing excluded) at imgsz=768, batch=1, reported as mean ± std over timed runs after warmup. CPU ONNX is ONNX Runtime fp32 on a 32-cor
- params and FLOPs are measured at 768×768, the training resolution of the released weights.
- acc values represent model accuracy on the ImageNet dataset validation set. Reproduce with yolo classify val data=path/to/ImageNet device=0
- Speed metrics are averaged over ImageNet val images with ONNX on CPU and TensorRT10 on an NVIDIA T4 GPU.
- mAPval values are for single-model single-scale on the COCO Keypoints val2017 dataset. See YOLO Performance Metrics for details. Reproduce with yolo pose val data=coco-pose.yaml de
- Speed metrics are averaged over COCO val images with ONNX on CPU and TensorRT10 on an NVIDIA T4 GPU.
- mAPtest values are for single-model multiscale performance on the DOTAv1 test set. Reproduce by yolo obb val data=DOTAv1.yaml device=0 split=test nms=False savejson=True and submit
- Speed metrics are averaged over DOTAv1 val images with ONNX on CPU and TensorRT10 on an NVIDIA T4 GPU.
- AGPL-3.0 License: This OSI-approved open-source license is perfect for students, researchers, and enthusiasts. It encourages open collaboration and knowledge sharing. See the LICEN
- Ultralytics Enterprise License: For development and production use, this license enables seamless integration of Ultralytics software and AI models into business products and servi

## README başlıkları (içerik haritası)

  - 📄 Documentation
    - CLI
    - Python
  - ✨ Models
  - 🧩 Integrations
  - 🤝 Contribute
  - 📞 Contact

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/ultralytics__ultralytics/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ultralytics/ultralytics`
