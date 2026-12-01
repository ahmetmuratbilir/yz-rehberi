# mlabonne/llm-course

> Course to get into Large Language Models (LLMs) with roadmaps and Colab notebooks.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-02-05 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mlabonne/llm-course |
| Dal | [01-ogrenme](../README.md) |
| Tür | Kurs, kitap ya da cookbook |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `7abd96e8284bfae232048fdb77b52397a2114847` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 85.234 (26 Kasım 2026) |
| Dil | — |
| Upstream boyutu | 7.5 MB |
| Son push | 2026-02-05 |
| Konular | course, large-language-models, llm, machine-learning, roadmap |
| Kopya | 7 dosya, 0.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

The LLM course is divided into three parts:

## Hangi işte kullanılır?

- [01.1 · Yeni bir YZ konusunu öğrenmek](../../01-ogrenme/GOREVLER.md#k01-1)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 🧩 LLM Fundamentals is optional and covers fundamental knowledge about mathematics, Python, and neural networks.
- 🧑‍🔬 The LLM Scientist focuses on building the best possible LLMs using the latest techniques.
- 👷 The LLM Engineer focuses on creating LLM-based applications and deploying them.
- Linear Algebra: This is crucial for understanding many algorithms, especially those used in deep learning. Key concepts include vectors, matrices, determinants, eigenvalues and eig
- Calculus: Many machine learning algorithms involve the optimization of continuous functions, which requires an understanding of derivatives, integrals, limits, and series. Multivar
- Probability and Statistics: These are crucial for understanding how models learn from data and make predictions. Key concepts include probability theory, random variables, probabil
- 3Blue1Brown - The Essence of Linear Algebra: Series of videos that give a geometric intuition to these concepts.
- StatQuest with Josh Starmer - Statistics Fundamentals: Offers simple and clear explanations for many statistical concepts.
- Seeing Theory: A visual introduction to probability and statistics from Brown University.
- Immersive Linear Algebra: Another visual interpretation of linear algebra.
- Khan Academy - Linear Algebra: Great for beginners as it explains the concepts in a very intuitive way.
- Khan Academy - Calculus: An interactive course that covers all the basics of calculus.
- Khan Academy - Probability and Statistics: Delivers the material in an easy-to-understand format.
- Python Basics: Python programming requires a good understanding of the basic syntax, data types, error handling, and object-oriented programming.
- Data Science Libraries: It includes familiarity with NumPy for numerical operations, Pandas for data manipulation and analysis, Matplotlib and Seaborn for data visualization.
- Data Preprocessing: This involves feature scaling and normalization, handling missing data, outlier detection, categorical data encoding, and splitting data into training, validati
- Machine Learning Libraries: Proficiency with Scikit-learn, a library providing a wide selection of supervised and unsupervised learning algorithms, is vital. Understanding how to i
- Real Python: A comprehensive resource with articles and tutorials for both beginner and advanced Python concepts.
- freeCodeCamp - Learn Python: Long video that provides a full introduction into all of the core concepts in Python.
- Python Data Science Handbook: Free digital book that is a great resource for learning pandas, NumPy, Matplotlib, and Seaborn.

## README başlıkları (içerik haritası)

  - 📝 Notebooks
    - Tools
    - Fine-tuning
    - Quantization
    - Other
  - 🧩 LLM Fundamentals
    - 1. Mathematics for Machine Learning
    - 2. Python for Machine Learning
    - 3. Neural Networks
    - 4. Natural Language Processing (NLP)
  - 🧑‍🔬 The LLM Scientist
    - 1. The LLM Architecture
    - 2. Pre-Training Models
    - 3. Post-Training Datasets
    - 4. Supervised Fine-Tuning
    - 5. Preference Alignment
    - 6. Evaluation
    - 7. Quantization
    - 8. New Trends
  - 👷 The LLM Engineer
    - 1. Running LLMs
    - 2. Building a Vector Storage
    - 3. Retrieval Augmented Generation
    - 4. Advanced RAG
    - 5. Agents
    - 6. Inference optimization
    - 7. Deploying LLMs
    - 8. Securing LLMs

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/mlabonne__llm-course/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mlabonne/llm-course`
