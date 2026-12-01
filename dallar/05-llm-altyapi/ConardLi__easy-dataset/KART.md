# ConardLi/easy-dataset

> A powerful tool for creating datasets for LLM fine-tuning 、RAG and Eval

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-05-01 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ConardLi/easy-dataset |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `4002b09d9c5726cafb9f61a8d12765cb96a2d94b` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 15.142 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 19.2 MB |
| Son push | 2026-05-01 |
| Konular | dataset, fine-tuning, javascript, llm, rag |
| Kopya | 583 dosya, 19.6 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

A powerful tool for creating fine-tuning datasets for Large Language Models

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install with NPM**

```bash
   git clone https://github.com/ConardLi/easy-dataset.git
   cd easy-dataset
```

**Install with NPM**

```bash
   npm install
```

**Install with NPM**

```bash
   npm run build

   npm run start
```

## Özellikler (README'den otomatik)

- Intelligent Document Processing: Supports PDF, Markdown, DOCX, TXT, EPUB and more formats with intelligent recognition
- Intelligent Text Splitting: Multiple splitting algorithms (Markdown structure, recursive separators, fixed length, code-aware chunking), with customizable visual segmentation
- Intelligent Question Generation: Auto-extract relevant questions from text segments, with question templates and batch generation
- Domain Label Tree: Intelligently builds global domain label trees based on document structure, with auto-tagging capabilities
- Answer Generation: Uses LLM API to generate comprehensive answers and Chain of Thought (COT), with AI optimization
- Data Cleaning: Intelligent text cleaning to remove noise and improve data quality
- Single-Turn QA Datasets: Standard question-answer pairs for basic fine-tuning
- Multi-Turn Dialogue Datasets: Customizable roles and scenarios for conversational format
- Image QA Datasets: Generate visual QA data from images, with multiple import methods (directory, PDF, ZIP)
- Data Distillation: Generate label trees and questions directly from domain topics without uploading documents
- Evaluation Datasets: Generate true/false, single-choice, multiple-choice, short-answer, and open-ended questions
- Automated Model Evaluation: Use Judge Model to automatically evaluate model answer quality with customizable scoring rules
- Human Blind Test (Arena): Double-blind comparison of two models' answers for unbiased evaluation
- AI Quality Assessment: Automatic quality scoring and filtering of generated datasets
- Custom Prompts: Project-level customization of all prompt templates (question generation, answer generation, data cleaning, etc.)
- GA Pair Generation: Genre-Audience pair generation to enrich data diversity
- Task Management Center: Background batch task processing with monitoring and interruption support
- Resource Monitoring Dashboard: Token consumption statistics, API call tracking, model performance analysis
- Model Testing Playground: Compare up to 3 models simultaneously

## README başlıkları (içerik haritası)

  - Overview
  - News
  - Features
    - 📄 Document Processing & Data Generation
    - 🔄 Multiple Dataset Types
    - 📊 Model Evaluation System
    - 🛠️ Advanced Features
    - 📤 Export & Integration
    - 🤖 Model Support
    - 🌐 User Experience
  - Quick Demo
  - Local Run
    - Download Client
    - Install with NPM
    - Using the Official Docker Image
    - Building with a Local Dockerfile
  - Documentation
  - Community Practice
  - Contributing
  - Join Discussion Group & Contact the Author

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/ConardLi__easy-dataset/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ConardLi/easy-dataset`
