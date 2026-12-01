# potsawee/selfcheckgpt

> SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2024-06-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/potsawee/selfcheckgpt |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `19b492a2a380931bf1ed0ca94a9565c9aa7b03e1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 636 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1.2 MB |
| Son push | 2024-06-26 |
| Konular | — |
| Kopya | 24 dosya, 0.8 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

There are three variants of SelfCheck scores in this package as described in the paper: SelfCheckBERTScore(), SelfCheckMQAG(), SelfCheckNgram(). All of the variants have predict() 

## Hangi işte kullanılır?

- [10.1 · Yayından önce doğrulamak (olgu kontrolü)](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**SelfCheckGPT Usage: BERTScore, QA, n-gram**

```python
# Include necessary packages (torch, spacy, ...)
from selfcheckgpt.modeling_selfcheck import SelfCheckMQAG, SelfCheckBERTScore, SelfCheckNgram
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
selfcheck_mqag = SelfCheckMQAG(device=device) # set device to 'cuda' if GPU is available
selfcheck_bertscore = SelfCheckBERTScore(rescale_with_baseline=True)
selfcheck_ngram = SelfCheckNgram(n=1) # n=1 means Unigram, n=2 means Bigram, etc.

# LLM's text (e.g. GPT-3 response) to be evaluated at the sentence level  & Split it into sentences
passage = "Michael Alan Weiner (born March 31, 1942) is an American radio host. He is the host of The Savage Nation."
sentences = [sent.text.strip() for sent in nlp(passage).sents] # spacy sentence tokenization
print(sentences)
['Michael Alan Weiner (born March 31, 1942) is an American radio host.', 'He is the host of The Savage Nation.']
# ... (kısaltıldı; tamamı README'de)
```

**SelfCheckGPT Usage: NLI (recommended)**

```python
from selfcheckgpt.modeling_selfcheck import SelfCheckNLI
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
selfcheck_nli = SelfCheckNLI(device=device) # set device to 'cuda' if GPU is available

sent_scores_nli = selfcheck_nli.predict(
    sentences = sentences,                          # list of sentences
    sampled_passages = [sample1, sample2, sample3], # list of sampled passages
)
print(sent_scores_nli)
# [0.334014 0.975106 ] -- based on the example above
```

**SelfCheckGPT Usage: LLM Prompt**

```python
# Option1: open-source model
from selfcheckgpt.modeling_selfcheck import SelfCheckLLMPrompt
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
llm_model = "mistralai/Mistral-7B-Instruct-v0.2"
selfcheck_prompt = SelfCheckLLMPrompt(llm_model, device)

# Option2: API access 
# (currently only support OpenAI and Groq)
# from selfcheckgpt.modeling_selfcheck_apiprompt import SelfCheckAPIPrompt
# selfcheck_prompt = SelfCheckAPIPrompt(client_type="openai", model="gpt-3.5-turbo")
# selfcheck_prompt = SelfCheckAPIPrompt(client_type="groq", model="llama3-70b-8192", api_key="your-api-key")

# ... (kısaltıldı; tamamı README'de)
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Project page for our paper "SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models"
- We investigated several variants of the selfcheck approach: BERTScore, Question-Answering, n-gram, NLI, and LLM-Prompting.
- [Nov 2023] SelfCheckGPT-NLI Calibration Analysis thanks to Daniel Huynh \[Link to Article\]
- [Oct 2023] The paper is accepted and to appear at EMNLP 2023 \[Poster\]
- [Aug 2023] Slides from ML Collective Talk \[Link to Slides\]
- gpt3text: GPT-3 generated passage
- wikibiotext: Actual Wikipedia passage (first paragraph)
- gpt3sentences: gpt3text split into sentences using spacy
- annotation: human annotation at the sentence level
- wikibiotestidx: ID of the concept/individual from the original wikibio dataset (testset)
- gpt3textsamples: list of sampled passages (dosample = True & temperature = 1.0)
- Full details can be found in our paper.
- Note that our new results show that LLMs such as GPT-3 (text-davinci-003) or ChatGPT (gpt-3.5-turbo) are good at text inconsistency assessment. Based on this finding, we try SelfCh

## README başlıkları (içerik haritası)

- SelfCheckGPT
  - Code/Package
    - Installation
    - SelfCheckGPT Usage: BERTScore, QA, n-gram
    - SelfCheckGPT Usage: NLI (recommended)
    - SelfCheckGPT Usage: LLM Prompt
  - Dataset
    - Update
    - Option1: HuggingFace
    - Option2: Manual Download
  - Experiments
    - Probability-based baselines (e.g. GPT-3's probabilities)
    - Experimental Results
  - Miscellaneous
    - MQAG Usage

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/potsawee__selfcheckgpt/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile potsawee/selfcheckgpt`
