# PaddlePaddle/PaddleOCR

> Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR toolkit that bridges the gap between images/PDFs and LLMs. Supports 100+ languages.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-09-16 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

**Ölçüm (sentetik, 2026-12-16):** Türkçe (lang=tr, PP-OCRv6) 12 görüntüde karakter hatası %1,8–2,1; hatalar ı/i, Ğ ve büyük İ'de. Görüntüyü kendisi okuyan ana model %0 aldı; PaddleOCR gizli belge ya da yüzlerce sayfa için yedek

**Bilinen tuzaklar (ölçümde bulundu):**
- Windows CPU'da `enable_mkldnn=False` vermeden NotImplementedError verir
- Kurulum yaklaşık 1,2 GB; aynı modellerin ONNX sürümü RapidOCR'un varsayılan modeli Türkçe harf bilmez

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/PaddlePaddle/PaddleOCR |
| Dal | [06-rag-veri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `dab3fe35379033fdcb2d0e9572fac0b36c9a9ebf` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 93.218 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1924.7 MB |
| Son push | 2026-09-16 |
| Konular | ai4science, chineseocr, document-parsing, document-translation, kie, ocr, paddleocr-vl, pdf-extractor-rag, pdf-parser, pdf2markdown, pp-ocr, pp-structure, rag |
| Kopya | 204 dosya, 2.0 MB; 454 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

7 ölçütlü testte sınanmadı; ölçüm sonucu yukarıda. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

English | 简体中文 | 繁體中文 | 日本語 | 한국어 | Français | Русский | Español | العربية

## Hangi işte kullanılır?

- [06.3 · PDF ya da görüntüden metin çıkarmak](../../06-rag-veri/GOREVLER.md#k06-3)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## Özellikler (README'den otomatik)

- SOTA Document VLM: Featuring PaddleOCR-VL-1.6 (0.9B), the industry's leading lightweight vision-language model for document parsing. It achieves 96.3% accuracy on OmniDocBench v1.6
- Structure-Aware Conversion: Powered by PP-StructureV3, seamlessly convert complex PDFs and images into Markdown or JSON. Unlike the PaddleOCR-VL series models, it provides more fin
- Production-Ready Efficiency: Achieve commercial-grade accuracy with an ultra-small footprint. Outperforms numerous closed-source solutions in public benchmarks while remaining reso
- 100+ Languages Supported: Native recognition for a vast global library. PP-OCRv6 supports 50 languages with a single unified model (Chinese, English, Japanese, and 46 Latin-script 
- Complex Element Mastery: Beyond standard text recognition, we support natural scene text spotting across a wide range of environments, including IDs, street views, books, and indus
- Performance Leap: PP-OCRv6 achieves +4.6% detection and +5.1% recognition accuracy over PP-OCRv5, surpassing mainstream Vision-Language Models. 5.2× CPU inference speedup end-to-en
- Seamless Integration: The premier choice for the AI Agent ecosystem—deeply integrated with Dify, RAGFlow, Pathway, and Cherry Studio.
- LLM Data Flywheel: A complete pipeline to build high-quality datasets, providing a sustainable "Data Engine" for fine-tuning Large Language Models.
- One-Click Deployment: Supports various hardware backends (NVIDIA GPU, Intel CPU, Kunlunxin XPU, and diverse AI Accelerators).
- Convert models to ONNX format: Obtaining ONNX Models.
- Accelerate inference using engines like OpenVINO, ONNX Runtime, TensorRT, or perform inference using ONNX format models: High-Performance Inference.
- Accelerate inference using multi-GPU and multi-process: Parallel Inference for Pipelines.
- Integrate PaddleOCR into applications written in C++, C#, Java, etc.: Serving.

## README başlıkları (içerik haritası)

    - Global Leading OCR Toolkit & Document AI Engine
  - 🚀 Key Features
    - 📄 Intelligent Document Parsing (LLM-Ready)
    - 🔍 Universal Text Recognition (Scene OCR)
    - 🛠️ Developer-Centric Ecosystem
  - 📣 Recent updates
    - 🔥 2026.07.22: HPD-Parsing is now available
  - 🚀 Quick Start
    - Step 1: Try Online
    - Step 2: Local Deployment
  - 🧩 More Features
  - 🔄 Quick Overview of Execution Results
    - PP-OCRv5
    - PP-StructureV3
    - PaddleOCR-VL
  - ✨ Stay Tuned
  - 👩‍👩‍👧‍👦 Community
  - 😃 Awesome Projects Leveraging PaddleOCR
  - 🌟 Star

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/PaddlePaddle__PaddleOCR/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile PaddlePaddle/PaddleOCR`
