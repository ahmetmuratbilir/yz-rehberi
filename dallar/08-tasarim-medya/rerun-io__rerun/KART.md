# rerun-io/rerun

> Visualize, query, and stream to train on multimodal robotics data.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/rerun-io/rerun |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `55eb5b085f4eb1d4630c11b43fc18e22a9b49f2f` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 11.867 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 297.9 MB |
| Son push | 2026-11-25 |
| Konular | computer-vision, cpp, multimodal, python, robotics, rust, visualization |
| Kopya | 530 dosya, 2.0 MB; 781 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Log, query, visualize, and stream to training on shared columnar storage built for multimodal data.

## Hangi işte kullanılır?

- [08.5 · Görüntüde nesne bulmak ve görüntü işlemek](../../08-tasarim-medya/GOREVLER.md#k08-5) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Run the Rerun Viewer in your browser
- Get started with the docs
- Ingest robot logs, egocentric/UMI rigs, sim, and web video into one substrate
- Run CV pipelines (SLAM, hand tracking, motion retargeting) as table edits
- Query raw, intermediate, and derived data with dataframes or SQL
- Visualize multi-rate, multimodal sequences across the pipeline
- Stream dataset mixes directly to training — no export jobs, no stale copies
- Python: pip install rerun-sdk or on conda
- Rust: cargo add rerun
- 📚 High-level docs
- ⏃ Loggable Types
- 📖 Code snippets
- 🌊 C++ API docs
- 🐍 Python API docs
- 🦀 Rust API docs
- ⁉️ Troubleshooting
- The viewer slows down when there are too many entities
- Multi-million point clouds can be slow
- RGB camera feed
- segmentation image (how the robot interprets what it sees)

## README başlıkları (içerik haritası)

- The data layer for physical AI
    - Use cases
    - Data types
    - A short taste
  - Getting started
    - Installing the Rerun Viewer binary
    - Documentation
    - Agent skills
  - Status
  - What is Rerun for?
    - Example use case
    - Rerun vs. Rviz
  - Business model
- Development
  - Installing a pre-release Python SDK

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/rerun-io__rerun/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile rerun-io/rerun`
