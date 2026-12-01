# 02 · Bilim temelleri

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Bir iddiayı kaynağından doğrulamak istediğinde. Örnek iddialar: "adım adım düşün demek işe yarıyor" ya da "uzun bağlamın ortası kayboluyor". Bu dalda makalelerin resmî kodları, tokenizer'lar ve temel ML kütüphaneleri var.

## Makale → kod eşleşmesi

| Konu | Makale | Kod (bu dalda) | Pratikte ne öğretir? |
|---|---|---|---|
| Zero-shot düşünce zinciri | Kojima ve ark. (2022). Large Language Models are Zero-Shot Reasoners. *NeurIPS* | kojima-takeshi188/zero_shot_cot | "Adım adım düşünelim" eski modellerde akıl yürütmeyi belirgin artırdı. Yeni "düşünen" modellerde etkisi azalıyor ([rehber](../../rehber/makale-taramasi.md)) |
| Düşünce ağacı | Yao ve ark. (2023). Tree of Thoughts. *NeurIPS* | princeton-nlp/tree-of-thought-llm | Birden çok yolu deneyip değerlendirmek. Maliyeti yüksektir; yalnızca arama gerektiren problemlerde kullan |
| Akıl yürüt + eylem | Yao ve ark. (2023). ReAct. *ICLR* | ysymyth/ReAct | Bugünkü araç kullanan ajanların temel kalıbı ([04](../04-ajan-otomasyon/README.md)) |
| Uzun bağlam | Liu ve ark. (2024). Lost in the Middle. *TACL* | nelson-liu/lost-in-the-middle | Önemli bilgiyi bağlamın başına ya da sonuna koy ([06](../06-rag-veri/README.md)) |
| Verimli ince ayar | Hu ve ark. (2022). LoRA. *ICLR* · Dettmers ve ark. (2023). QLoRA. *NeurIPS* | microsoft/LoRA, artidoro/qlora | Tüketici GPU'sunda ince ayar ([05](../05-llm-altyapi/README.md)) |
| Küçük modeller | Liu ve ark. (2024). MobileLLM. *ICML* | facebookresearch/MobileLLM | 1 milyar parametre altında derin ve ince mimari |
| Tokenizer | Sennrich ve ark. (2016). BPE · Kudo ve Richardson (2018). SentencePiece | karpathy/minbpe, google/sentencepiece, openai/tiktoken | Türkçe metin İngilizceden daha çok token tutar; maliyeti doğrudan etkiler ([rehber](../../rehber/verimli-kullanim.md)) |
| Ön eğitimli kodlayıcı | Devlin ve ark. (2019). BERT. *NAACL* | google-research/bert | Sınıflandırma ve gömme için hâlâ ucuz ve güçlü bir temel |
| Makale uygulamaları | — | labmlai/annotated_deep_learning_paper_implementations | Onlarca makalenin satır satır açıklamalı kodu |

## Temel kütüphaneler

- **Derin öğrenme:** pytorch/pytorch (araştırmada en yaygın), tensorflow/tensorflow, keras-team/keras (çoklu altyapı API'si).
- **Klasik ML:** scikit-learn/scikit-learn. Tablo verisinde çoğu zaman LLM'den ucuz ve açıklanabilir. yzhao062/pyod aykırı değer tespiti yapar.

## Kurallar

- **Makale sonucu senin verinde aynı çıkmayabilir.** Kod buradaysa küçük bir örnekle tekrar et.
- **Yayın yerine ve yılına bak.** Hakemli konferans ya da dergi, arXiv ön baskısından bir basamak daha güvenilirdir ([güven merdiveni](../../00-dusunce-sistemi/guven-ve-risk.md)).
- **Lisansı olmayan makale kodları kopyalanmadı.** Örneğin zero_shot_cot. Yalnızca bağlantısı var.

## Kaynaklar

Tablodaki makaleler. 141 kaynaklı ayrıntılı tarama: [rehber/makale-taramasi.md](../../rehber/makale-taramasi.md).

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [pytorch/pytorch](./pytorch__pytorch/KART.md) | Önerilir | kutuphane | B | belge | NOASSERTION | 105.761 | Tensors and Dynamic neural networks in Python with strong GPU acceleration |
| ★ | [openai/tiktoken](./openai__tiktoken/KART.md) | Önerilir | kutuphane | B | tam | MIT | 19.725 | tiktoken is a fast BPE tokeniser for use with OpenAI's models. |
| ★ | [karpathy/minbpe](./karpathy__minbpe/KART.md) | Eskimiş | kutuphane | B | tam | MIT | 11.085 | Minimal, clean code for the Byte Pair Encoding (BPE) algorithm commonly used in LLM tokenization. |
|  | [tensorflow/tensorflow](./tensorflow__tensorflow/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 201.832 | An Open Source Machine Learning Framework for Everyone |
|  | [scikit-learn/scikit-learn](./scikit-learn__scikit-learn/KART.md) | Kullanılabilir | kutuphane | B | tam | BSD-3-Clause | 68.334 | scikit-learn: machine learning in Python |
|  | [labmlai/annotated_deep_learning_paper_implementations](./labmlai__annotated_deep_learning_paper_implementations/KART.md) | Kullanılabilir | kurs | C | belge | MIT | 67.796 | 🧑‍🏫 60+ Implementations/tutorials of deep learning papers with side-by-side notes 📝; including transformers (o |
|  | [keras-team/keras](./keras-team__keras/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 64.452 | Deep Learning for humans |
|  | [google-research/bert](./google-research__bert/KART.md) | Eskimiş | makale | C | tam | Apache-2.0 | 40.019 | TensorFlow code and pre-trained models for BERT |
|  | [microsoft/unilm](./microsoft__unilm/KART.md) | Kullanılabilir | makale | C | belge | MIT | 22.252 | Large-scale Self-supervised Pre-training Across Tasks, Languages, and Modalities |
|  | [Physical-Intelligence/openpi](./Physical-Intelligence__openpi/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 14.766 |  |
|  | [microsoft/LoRA](./microsoft__LoRA/KART.md) | Kullanılabilir | makale | C | tam | MIT | 13.941 | Code for loralib, an implementation of "LoRA: Low-Rank Adaptation of Large Language Models" |
|  | [google/sentencepiece](./google__sentencepiece/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 12.182 | Unsupervised text tokenizer for Neural Network-based text generation. |
|  | [artidoro/qlora](./artidoro__qlora/KART.md) | Kullanılabilir | makale | C | belge | MIT | 11.073 | QLoRA: Efficient Finetuning of Quantized LLMs |
|  | [yzhao062/pyod](./yzhao062__pyod/KART.md) | Kullanılabilir | kutuphane | B | tam | BSD-2-Clause | 10.101 | A Python library for anomaly detection across tabular, time series, graph, text, image, and audio data. 60+ de |
|  | [princeton-nlp/tree-of-thought-llm](./princeton-nlp__tree-of-thought-llm/KART.md) | Kullanılabilir | makale | C | tam | MIT | 6.088 | [NeurIPS 2023] Tree of Thoughts: Deliberate Problem Solving with Large Language Models |
|  | [ysymyth/ReAct](./ysymyth__ReAct/KART.md) | Kullanılabilir | makale | C | tam | MIT | 4.295 | [ICLR 2023] ReAct: Synergizing Reasoning and Acting in Language Models |
|  | [facebookresearch/MobileLLM](./facebookresearch__MobileLLM/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 1.472 | MobileLLM Optimizing Sub-billion Parameter Language Models for On-Device Use Cases. In ICML 2024. |
| ⚠ | [kojima-takeshi188/zero_shot_cot](./kojima-takeshi188__zero_shot_cot/KART.md) | Dikkatli | makale | C | submodul | yok | 447 | Prod Env |
|  | [nelson-liu/lost-in-the-middle](./nelson-liu__lost-in-the-middle/KART.md) | Kullanılabilir | makale | C | tam | MIT | 405 | Code and data for "Lost in the Middle: How Language Models Use Long Contexts" |

<!-- REPOLAR:SON -->
