# 05 · Görev kartları: LLM altyapısı

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k05-1"></a>
## 05.1 · Hangi modeli ya da servisi kullanacağına karar vermek

- **Tetikleyiciler:** hangi model, hangi yapay zeka, ucuz model, model seç, gpt mi claude mu, en iyi model, encoder mı decoder mı, gömme modeli seç
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Karar ve pilotun kontrolü.
- **Adımlar:**
  1. İşin türünü bul: yazı ya da kod mu (üretici), arama ya da benzerlik mi (gömme), görsel ya da ses mi ([model-haritasi.md §1 ve §3](../../00-dusunce-sistemi/model-haritasi.md)).
  2. Gereken en düşük seviyeyi (A, B, C, D) aynı tablodan al.
  3. Veri gizli mi? Gizliyse yerel model ya da veriyi eğitimde kullanmayan ücretli bir katman seç.
  4. Hacim büyük, iş basit mi? Öyleyse ücretsiz API ya da küçük model ([model-haritasi.md §4](../../00-dusunce-sistemi/model-haritasi.md)).
  5. Seçimi pilotla dene: 5 öğe ([gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md#pilot)). Daha geniş bir karşılaştırma için 10 örnek ([rehber C7](../../rehber/verimli-kullanim.md)).
  6. Genel eğilim için liderlik tablolarına bak (model-haritasi.md §5); kararı yine pilot verir.
- **Araçlar:** [model-haritasi.md](../../00-dusunce-sistemi/model-haritasi.md) · [ucretsiz-api.md](ucretsiz-api.md) · [lm-sys/RouteLLM](./lm-sys__RouteLLM/KART.md)
- **Alternatifler:** [vectara/hallucination-leaderboard](../10-guvenlik-degerlendirme/vectara__hallucination-leaderboard/KART.md) (özetlerken uydurma) · [jeinlee1991/chinese-llm-benchmark](../10-guvenlik-degerlendirme/jeinlee1991__chinese-llm-benchmark/KART.md) (Çince)
- **Çıktı:** Seçilen model türü, seviye ve model; pilot sonucu ve gerekçe; tek paragraf.
- **Kontrol:** Model haritasının ve ücretsiz API tablosunun kontrol tarihi 60 günü geçmiş mi? Pilot yapıldı mı?

<a id="k05-2"></a>
## 05.2 · Modeli kendi bilgisayarında çalıştırmak

- **Tetikleyiciler:** yerel model, offline, internetsiz, ollama, gizli veriyle çalış, kendi bilgisayarımda
- **Boy:** S; arayüz de kurulacaksa M
- **Görev dağılımı:**
  - Beyin: Kurulum ve test.
  - Yerel: İşin kendisi.
- **Adımlar:**
  1. Donanıma göre model boyunu seç. Kaba kural: 4 bit nicemlenmiş 7–8 milyar parametreli bir model yaklaşık 8 GB RAM ister [Genel Bilgi].
  2. `ollama pull <model>`, ardından `ollama serve`.
  3. Sohbet arayüzü gerekiyorsa open-webui kur.
  4. `python -I araclar/devret.py gonder --saglayici ollama ...` ile dene.
  5. Görevdeki kaliteyi 10 örnekle ölç.
- **Araçlar:** [ollama/ollama](./ollama__ollama/KART.md) · [ggml-org/llama.cpp](./ggml-org__llama.cpp/KART.md) · [open-webui/open-webui](./open-webui__open-webui/KART.md) · [Mintplex-Labs/anything-llm](./Mintplex-Labs__anything-llm/KART.md)
- **Alternatifler:** [mozilla-ai/llamafile](./mozilla-ai__llamafile/KART.md) · [mudler/LocalAI](./mudler__LocalAI/KART.md) · [bentoml/OpenLLM](./bentoml__OpenLLM/KART.md) · [mistralai/mistral-inference](./mistralai__mistral-inference/KART.md) · [lyogavin/airllm](./lyogavin__airllm/KART.md) · [openvinotoolkit/openvino](./openvinotoolkit__openvino/KART.md) · [RunanywhereAI/runanywhere-sdks](./RunanywhereAI__runanywhere-sdks/KART.md) · [jina-ai/serve](./jina-ai__serve/KART.md)
- **Çıktı:** Çalışan yerel model ve ölçüm sonucu.
- **Kontrol:** Model ağırlıklarının lisansı amaca uygun mu? Kod lisansından ayrıdır.

<a id="k05-3"></a>
## 05.3 · Basit toplu işi ücretsiz API'ye devretmek

- **Tetikleyiciler:** toplu iş, yüzlerce satır, her satır için, toplu etiketleme, yorumları etiketle, duygu analizi, ücretsiz api, bedava model, kotam yetmiyor
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Görevi ve kontrol ölçütünü yazma, örneklem kontrolü.
  - Ücretsiz API: İşin kendisi.
- **Adımlar:**
  1. Veri gizli değil mi? Girdide ad, e-posta, telefon ya da müşteri listesi varsa bu kartı kullanma. Kişiselleştirme için [07.7](../07-web-seo-pazarlama/GOREVLER.md#k07-7), sınıflandırma için yerel modele bak. `devret.py` ayrıca denetler, ama kararı sen ver.
  2. Görevi tek cümleyle ve çıktı biçimiyle yaz. Örnek: "Her satır için yalnızca etiket yaz: bilgi, ticari, yerel."
  3. **Pilot:** önce 5 satır gönder: `--satir --grup 5 --sinir 5`. 5'te 5 doğru değilse görevi bir kez düzelt ve pilotu yinele; yine olmazsa daha güçlü bir modele geç ([pilot](../../00-dusunce-sistemi/gorev-dagitimi.md#pilot)).
  4. Pilot geçtiyse tamamını gönder. Kota sınırı için `--bekle` kullan.
  5. En az 5 satırı ya da %10'unu Beyin kontrol etsin. Hata oranı %10'u aşarsa daha güçlü bir modele geç.
- **Araçlar:** `araclar/devret.py` · [mnfst/awesome-free-llm-apis](./mnfst__awesome-free-llm-apis/KART.md) · [ucretsiz-api.md](ucretsiz-api.md)
- **Çıktı:** JSONL dosyası (girdi, çıktı) ve kontrol notu.
- **Kontrol:** Örneklem kontrolü yapıldı mı? Hatalı satırlar ayrıca işaretlendi mi?

<a id="k05-4"></a>
## 05.4 · İnce ayar (fine-tuning) gerekiyor mu?

- **Tetikleyiciler:** fine-tune, ince ayar, kendi modelimi eğit, modeli eğit, lora, qlora
- **Boy:** L
- **Görev dağılımı:**
  - Beyin: Karar, veri tasarımı, değerlendirme.
  - Sen: GPU ve veri.
- **Adımlar:**
  1. Önce prompt, few-shot ve RAG dene ([reçeteler](../../00-dusunce-sistemi/baglantilar.md#receteler)).
  2. Hâlâ yetmiyorsa en az birkaç yüz temiz örnek hazırla [Genel Bilgi].
  3. Az VRAM ile QLoRA ince ayarı yap.
  4. Eğitimde kullanılmamış bir test setiyle ölç.
- **Araçlar:** [unslothai/unsloth](./unslothai__unsloth/KART.md) · [ConardLi/easy-dataset](./ConardLi__easy-dataset/KART.md) · [hiyouga/LlamaFactory](./hiyouga__LlamaFactory/KART.md) · [huggingface/peft](./huggingface__peft/KART.md) · [huggingface/transformers](./huggingface__transformers/KART.md) (modeli yükleme ve çalıştırma)
- **Alternatifler:** [axolotl-ai-cloud/axolotl](./axolotl-ai-cloud__axolotl/KART.md) · [modelscope/ms-swift](./modelscope__ms-swift/KART.md) · [oumi-ai/oumi](./oumi-ai__oumi/KART.md) · [MakazhanAlpamys/Soup](./MakazhanAlpamys__Soup/KART.md) · [ludwig-ai/ludwig](./ludwig-ai__ludwig/KART.md) · [h2oai/h2o-llmstudio](./h2oai__h2o-llmstudio/KART.md) · [Kiln-AI/Kiln](./Kiln-AI__Kiln/KART.md)
- **Çıktı:** Model, eğitim ayarları ve test sonucu.
- **Kontrol:** Test seti eğitim verisinden ayrı mı?

<a id="k05-5"></a>
## 05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek

- **Tetikleyiciler:** maliyet takibi, log tut, izleme, observability, ne kadar harcadım, llmops
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Kurulum ve haftalık yorum.
- **Adımlar:**
  1. Tek bir LLMOps aracı seç; önerilen langfuse.
  2. Her çağrıya iş türü etiketi ekle.
  3. Önbellek isabetini `usage` alanlarından izle ([gorev-boyutlandirma.md §4](../../00-dusunce-sistemi/gorev-boyutlandirma.md)).
  4. Her hafta biten iş başına maliyete bak.
- **Araçlar:** [langfuse/langfuse](./langfuse__langfuse/KART.md) · [comet-ml/opik](./comet-ml__opik/KART.md) · [Helicone/helicone](./Helicone__helicone/KART.md)
- **Alternatifler:** [Arize-ai/phoenix](./Arize-ai__phoenix/KART.md) · [mlflow/mlflow](./mlflow__mlflow/KART.md)
- **Çıktı:** Pano ve haftalık maliyet tablosu.
- **Kontrol:** Loglarda kişisel veri saklanıyor mu?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [tashfeenahmed/freellmapi](./tashfeenahmed__freellmapi/KART.md): Karantina: ücretsiz kotaları toplar; sağlayıcı şartları ve veri gizliliği riski. Ücretsiz API için 05.3
