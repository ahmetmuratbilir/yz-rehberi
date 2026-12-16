# Model haritası: hangi iş, hangi tür model, hangi seviye?

Kontrol tarihi: 2026-11-29 · 60 gün sonra (28 Ocak 2027) yeniden doğrula.

Model adları ve sıralamalar birkaç ayda bir değişir. Bu yüzden bu dosya model **adı** değil, model **türü** ve **seviyesi** verir. Güncel sıralama için §5'teki tablolara bak.

**Ana kural:** Her iş için "en iyi model" diye bir şey yoktur; işi gören en ucuz model vardır. Tahmini §3'ten al, kararı **pilotla** ver: aday modele önce 5 öğe gönder, sonucu kendin kontrol et ([protokol §4](../global/beceriler/rehber/SKILL.md)).

## 1. Model türleri: hangisi yazar, hangisi anlar?

| Tür | Ne yapar? | Örnek aileler | Hangi işte? | Bu arşivde |
|---|---|---|---|---|
| **Üretici dil modeli** (decoder) | Metni parça parça üretir: sohbet, yazı, kod, akıl yürütme | GPT, Claude, Gemini, Llama, Qwen, Mistral, DeepSeek | Yazı, özet, çeviri, kod, plan, etiketleme | [ollama](../dallar/05-llm-altyapi/ollama__ollama/KART.md), [transformers](../dallar/05-llm-altyapi/huggingface__transformers/KART.md) |
| **Kodlayıcı** (encoder) | Metni, anlamını taşıyan bir sayı dizisine (vektöre) çevirir. Metin üretmez | BERT, RoBERTa | Sınıflandırma, varlık tanıma (ad, yer, tarih), benzerlik | [google-research/bert](../dallar/02-bilim-temelleri/google-research__bert/KART.md) |
| **Gömme modeli** (embedding) | Arama için eğitilmiş kodlayıcı: her metne bir vektör verir, yakın anlamlılar yakın düşer | Sentence-BERT ailesi; sağlayıcıların embedding modelleri | Anlamsal arama, RAG'de belge bulma, yinelenen metni bulma, kümeleme | [06.1](../dallar/06-rag-veri/GOREVLER.md#k06-1) içindeki RAG araçları |
| **Yeniden sıralayıcı** (reranker, cross-encoder) | Soruyu ve aday metni birlikte okuyup uygunluk puanı verir | — | RAG'de bulunan 50 sonucu en iyi 5'e indirmek | [06.1](../dallar/06-rag-veri/GOREVLER.md#k06-1) |
| **Kodlayıcı-üretici** (encoder-decoder) | Girdinin tamamını okuyup başka bir çıktıya dönüştürür | T5, BART, Whisper | Çeviri, özet, konuşmayı metne çevirme | [openai/whisper](../dallar/08-tasarim-medya/openai__whisper/KART.md) |
| **Görsel-dil modeli** (VLM) | Görsel ve metin alır, metin üretir | LLaVA, Janus; büyük sohbet modellerinin çoğu | Görsel hakkında soru-cevap, ekran görüntüsü ya da grafik okuma | [LLaVA](../dallar/08-tasarim-medya/haotian-liu__LLaVA/KART.md), [Janus](../dallar/08-tasarim-medya/deepseek-ai__Janus/KART.md) |
| **Görsel-metin eşleştirici** (CLIP) | Görseli ve metni aynı vektör uzayına koyar; iki kodlayıcıdan oluşur | CLIP, OpenCLIP | Görsel arama, bir etiket listesiyle görsel sınıflandırma | [openai/CLIP](../dallar/08-tasarim-medya/openai__CLIP/KART.md), [open_clip](../dallar/08-tasarim-medya/mlfoundations__open_clip/KART.md) |
| **Difüzyon modeli** | Gürültüden adım adım görsel üretir | Stable Diffusion | Görsel üretme ve düzenleme | [stable-diffusion](../dallar/08-tasarim-medya/CompVis__stable-diffusion/KART.md) |
| **Nesne tanıma** | Görseldeki nesnelerin türünü ve yerini bulur | YOLO | Sayma, denetim, kırpma | [ultralytics](../dallar/08-tasarim-medya/ultralytics__ultralytics/KART.md) |
| **Ses üretimi** (TTS) | Metinden konuşma üretir | CosyVoice | Seslendirme, sesli asistan | [CosyVoice](../dallar/08-tasarim-medya/QwenAudio__CosyVoice/KART.md) |

**İki not:**
- GPT, Claude ve Gemini'nin iç mimarisi resmî olarak açıklanmadı. Davranışları üretici modeldir; ayrıntısı [Doğrulanamadı].
- Üretici bir model sınıflandırma da yapabilir. Ama on binlerce metni sınıflandırmak gibi toplu işlerde, gömme ve küçük bir sınıflandırıcı genellikle çok daha ucuzdur ([02.4](../dallar/02-bilim-temelleri/GOREVLER.md#k02-4)) [Genel Bilgi].

## 2. Seviyeler: modelin gücü

| Seviye | Ne için yeter? | Örnekler (Kasım 2026) |
|---|---|---|
| **A · sınır** | Belirsiz ve çok adımlı akıl yürütme, mimari karar, büyük kod değişikliği, K boyundaki işler | Claude Opus; Google ve OpenAI'nin en büyük modelleri [Doğrulanamadı: sürümler sık değişir] |
| **B · orta** | Çoğu kod, yazı ve özet; yayımlanacak Türkçe metin | Claude Sonnet, Gemini Flash; büyük açık modeller [Doğrulanamadı] |
| **C · küçük** | Sabit bir listeyle etiketleme, metinden alan çıkarma, biçim dönüştürme, kısa taslak çeviri | Claude Haiku, Gemini Flash-Lite, küçük ve orta açık modeller; ücretsiz API'lerdeki modellerin çoğu [Doğrulanamadı] |
| **D · yerel küçük** | Yalnızca etiketleme ve sınıflandırma | Bilgisayarda çalışan 3–8 milyar parametreli modeller. [Ölçüm] qwen2.5:3b Türkçe üretimde zayıf kaldı ([gorev-dagitimi.md](gorev-dagitimi.md)) |

Seviyesini bilmediğin bir modeli **C** say. Pilot sonucu iyiyse bir üst seviyeymiş gibi kullan.

## 3. İş → model türü ve en düşük seviye

Bu tablo bizim yargımızdır [Yorum]. Pilotun sonucu tablodan önce gelir.

| İş | Model türü | En düşük seviye | Not |
|---|---|---|---|
| Kuralı betikle yazılabilen dönüştürme (CSV → JSON, yeniden adlandırma) | Model gerekmez | — | Betiği Beyin yazar ([11.7](../dallar/11-gunluk-isler/GOREVLER.md#k11-7)) |
| Sabit bir etiket listesiyle sınıflandırma (niyet, duygu, kategori) | Üretici ya da kodlayıcı | D | 1.000'den fazla öğede gömme ve küçük bir sınıflandırıcı daha ucuzdur |
| Metinden alan çıkarma (tarih, fiyat, ürün adı) | Üretici | C | Biçimi somut bir örnekle ver |
| Taslak çeviri | Üretici ya da kodlayıcı-üretici | C | Yayımlanacaksa B ve insan kontrolü |
| Tek bir belgeyi özetlemek | Üretici | C | Uzun belgede bağlam uzunluğuna bak ([09.3](../dallar/09-prompt-baglam/GOREVLER.md#k09-3)) |
| Yayımlanacak Türkçe metin (e-posta, makale, SEO içeriği) | Üretici | B | [Ölçüm] Küçük modeller Türkçe üretimde zayıf |
| Küçük betik | Üretici | B | Çalıştırıp dene |
| Büyük kod tabanında değişiklik ya da zor hata | Üretici | A | Beyin'in işi |
| Mimari, plan, belirsiz problem | Üretici | A | Beyin'in işi |
| Anlamsal arama, benzer metin, RAG'de belge bulma | Gömme | — | Sohbet modeli değil ([06.1](../dallar/06-rag-veri/GOREVLER.md#k06-1)) |
| Bulunan sonuçları sıralama | Yeniden sıralayıcı | — | |
| Görsel hakkında soru, ekran görüntüsü okuma | Görsel-dil | B | [08.7](../dallar/08-tasarim-medya/GOREVLER.md#k08-7) |
| Görsel arama, görselleri etiketleme | CLIP | — | [08.7](../dallar/08-tasarim-medya/GOREVLER.md#k08-7) |
| Görsel üretme | Difüzyon | — | [08.2](../dallar/08-tasarim-medya/GOREVLER.md#k08-2) |
| Görselde nesne bulma, sayma | Nesne tanıma | — | [08.5](../dallar/08-tasarim-medya/GOREVLER.md#k08-5) |
| Konuşmayı metne çevirme | Kodlayıcı-üretici (Whisper) | — | [08.3](../dallar/08-tasarim-medya/GOREVLER.md#k08-3) |
| Metni sese çevirme | Ses üretimi | — | [08.6](../dallar/08-tasarim-medya/GOREVLER.md#k08-6) |
| Sağlık, hukuk ya da para kararı | Üretici | A | İnsan onayı şart (K boyu) |

"—" işaretli işlerde seviye değil, doğru türden bir model seçilir.

## 4. Ücretsiz sağlayıcılar

Güncel model listesi, kotalar ve anahtar durumu: `python -I araclar/devret.py liste`. Şartlar ve kaynaklar: [ucretsiz-api.md](../dallar/05-llm-altyapi/ucretsiz-api.md).

<!-- SAGLAYICILAR:BAS -->

> Otomatik üretilir: `araclar/saglayicilar.json` (kontrol 2026-11-28) ve ücretsiz API listesi (data.json, 2026-11-15). Elle düzenleme.

| Sağlayıcı | Güçlü yanı | Listede model | En uzun bağlam | Girdi türleri | Veri eğitimde kullanılır mı? |
|---|---|---|---|---|---|
| gemini | Çok uzun bağlam; görsel, ses ve video girdisi | 8 | 1M | Audio, Image, Text, Video | Evet: ücretsiz katman verisi ürün geliştirmede kullanılır, insanlar okuyabilir |
| openrouter | Tek anahtarla birçok ücretsiz model; günde 50 istek | 7 | 1M | Audio, Image, Text, Video | Modeli sunan sağlayıcıya bağlı; hesap gizlilik ayarından eğitim yapan sağlayıcıları kapat |
| groq | Çok hızlı; model başına günde 1.000 istek | 3 | 131K | Image, Text | [Doğrulanamadı] Veri sayfası eğitimden söz etmiyor; ZDR ayarı tüm müşterilere açık |
| mistral | Mistral'in kendi modelleri | — | — | — | Ücretsiz planda varsayılan olarak evet; Admin > Privacy menüsünden kapat |
| cloudflare | Metin, görsel, ses ve gömme modelleri tek hesapta; günde 10.000 Neuron | 6 | 256K | Audio, Embeddings, Image, Multimodal, Text, Vision | [Doğrulanamadı] |
| nvidia | 100'den fazla model; gömme ve konuşma modelleri de var | 1 | 1M | Embeddings, Image, Speech, Text, Video | [Doğrulanamadı] |
| ollama | Veri bilgisayardan çıkmaz: gizli veri için | — | — | — | Hayır: veri bilgisayardan çıkmaz |
| cohere | Gömme (embed) ve yeniden sıralama (rerank) modelleri; çok dilli arama ve RAG için | 11 | 256K | Image, Text, Text (reasoning) | [Doğrulanamadı] deneme (trial) anahtarı şartlarını kontrol et |

<!-- SAGLAYICILAR:SON -->

## 5. Güncel sıralama nereden bakılır?

| Soru | Kaynak |
|---|---|
| Sohbet kalitesi (insanların oyu) | LMArena: https://lmarena.ai [Doğrulanamadı: 29 Kasım 2026'da otomatik erişime kapalıydı] |
| Zekâ, hız ve fiyat karşılaştırması | Artificial Analysis: https://artificialanalysis.ai |
| Gömme modelleri | MTEB liderlik tablosu: https://huggingface.co/spaces/mteb/leaderboard |
| Kod ajanları | SWE-bench: https://www.swebench.com · Aider: https://aider.chat/docs/leaderboards/ |
| Özetlerken uydurma oranı | [vectara/hallucination-leaderboard](../dallar/10-guvenlik-degerlendirme/vectara__hallucination-leaderboard/KART.md) |
| Çince modeller | [jeinlee1991/chinese-llm-benchmark](../dallar/10-guvenlik-degerlendirme/jeinlee1991__chinese-llm-benchmark/KART.md) |
| Türkçe | Bu arşivde Türkçe bir liderlik tablosu yok. Kendi 10 örneğinle ölç ([rehber C7](../rehber/verimli-kullanim.md)) |

Liderlik tabloları genel bir eğilim gösterir; senin işindeki başarıyı göstermez. Seçimi yine pilot belirler [Yorum].

## Kaynaklar

- Vaswani, A. vd. (2017). *Attention Is All You Need.* NeurIPS. Kodlayıcı-üretici Transformer.
- Radford, A. vd. (2018). *Improving Language Understanding by Generative Pre-Training.* OpenAI. Yalnızca üreticiden oluşan GPT.
- Devlin, J. vd. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding.* NAACL.
- Reimers, N. ve Gurevych, I. (2019). *Sentence-BERT.* EMNLP. Gömme modelleri.
- Raffel, C. vd. (2020). *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer* (T5). JMLR.
- Radford, A. vd. (2021). *Learning Transferable Visual Models From Natural Language Supervision* (CLIP). ICML.
- Rombach, R. vd. (2022). *High-Resolution Image Synthesis with Latent Diffusion Models.* CVPR. Stable Diffusion.
- Radford, A. vd. (2023). *Robust Speech Recognition via Large-Scale Weak Supervision* (Whisper). ICML.
- Liu, H. vd. (2023). *Visual Instruction Tuning* (LLaVA). NeurIPS.
- Ücretsiz sağlayıcı verisi: [mnfst/awesome-free-llm-apis](../dallar/05-llm-altyapi/mnfst__awesome-free-llm-apis/KART.md) `data.json`.
