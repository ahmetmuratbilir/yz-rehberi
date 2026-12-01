# yzhao062/pyod

> A Python library for anomaly detection across tabular, time series, graph, text, image, and audio data. 60+ detectors, benchmark-backed ADEngine orchestration, and an agentic workflow for AI agents.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-22 · lisans BSD-2-Clause · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/yzhao062/pyod |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e9d86709c0a8fcc763a28dceacc27bf2d360734f` (2026-11-26) |
| Lisans | BSD-2-Clause |
| Yıldız | 10.101 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 45.4 MB |
| Son push | 2026-11-22 |
| Konular | agentic-ai, anomaly-detection, data-mining, data-science, deep-learning, foundation-models, fraud-detection, graph-anomaly-detection, image-anomaly-detection, machine-learning, multimodal, nlp-anomaly-detection, novelty-detection, out-of-distribution-detection, outlier-detection, outlier-ensembles, time-series, time-series-anomaly-detection, unsupervised-learning |
| Kopya | 446 dosya, 12.8 MB; 2 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

PyOD 3: Agentic Anomaly Detection At Scale

## Hangi işte kullanılır?

- [02.4 · Kendi verinle küçük bir model eğitmek](../../02-bilim-temelleri/GOREVLER.md#k02-4)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- API Cheatsheet & Reference
- Implemented Algorithms (Tabular, Time Series, Graph, Embedding)
- Additional Topics (Model Save/Load, SUOD, Thresholding)
- Quick Start for Outlier Detection
- How to Contribute
- Inclusion Criteria
- fit(X): Fit the detector. The parameter y is ignored in unsupervised methods.
- decisionfunction(X): Predict raw anomaly scores for X using the fitted detector.
- predict(X): Determine whether a sample is an outlier or not as binary labels using the fitted detector.
- predictproba(X): Estimate the probability of a sample being an outlier using the fitted detector.
- predictconfidence(X): Assess the model's confidence on a per-sample basis (applicable in predict and predictproba) [#Perini2020Quantifying].
- predictwithrejection(X)\ : Allow the detector to reject (i.e., abstain from making) highly uncertain predictions (output = -2) [#Perini2023Rejection].
- decisionscores: Outlier scores of the training data. Higher scores typically indicate more abnormal behavior. Outliers usually have higher scores.
- labels: Binary labels of the training data, where 0 indicates inliers and 1 indicates outliers/anomalies.
- ADBench [#Han2022ADBench]: 30 algorithms on 57 tabular datasets. See comparison .
- NLP-ADBench : 19 methods on 8 text datasets. Two-step (embedding + detector) beats end-to-end.
- TSB-AD [#Liu2024TSB]: 40 algorithms on 1070 time series datasets (NeurIPS 2024).
- BOND [#Liu2022BOND]: 14 graph anomaly detection algorithms on 14 datasets (NeurIPS 2022).
- Model Save & Load : Use joblib or pickle for saving and loading PyOD models. See example .
- Fast Train with SUOD : Accelerate training and prediction with the SUOD framework [#Zhao2021SUOD]. See example .

## README başlıkları (içerik haritası)

- Python Outlier Detection (PyOD) 3
      - Core Team
      - Install
      - About PyOD
      - API Cheatsheet & Reference
      - Benchmarks
      - Additional Topics
      - Implemented Algorithms
      - Quick Start for Outlier Detection
      - Reference

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/yzhao062__pyod/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile yzhao062/pyod`
