# 02 · Görev kartları: Bilim temelleri

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k02-1"></a>
## 02.1 · Bir iddiayı kaynağıyla doğrulamak

- **Tetikleyiciler:** doğru mu, kanıtı var mı, makale var mı, kaynak bul, bu iddia, bilimsel olarak
- **Boy:** M; sağlık, hukuk ya da para söz konusuysa K
- **Görev dağılımı:**
  - Beyin: İddiayı sınanabilir hâle getirme ve kanıtı tartma.
  - Okuyucu: Rehberdeki makale taramasında arama.
  - Sen: Kritik kararda son onay.
- **Adımlar:**
  1. İddiayı tek cümleye indir: kim, neyi, hangi koşulda?
  2. Önce [rehber/makale-taramasi.md](../../rehber/makale-taramasi.md)'de ara; 141 kaynak orada.
  3. Yoksa web'de hakemli kaynak ara. Makale adını, yılını ve yayın yerini kaydet.
  4. Kaynağın [güven merdivenindeki](../../00-dusunce-sistemi/guven-ve-risk.md) basamağını yaz: hakemli yayın, ön baskı ya da blog.
  5. Sonucu tek etiketle ver: Doğrulandı, Kısmen ya da Doğrulanamadı. Nedenini de yaz.
- **Araçlar:** [nelson-liu/lost-in-the-middle](./nelson-liu__lost-in-the-middle/KART.md) (makale kodu örneği) · [rehber/makale-taramasi.md](../../rehber/makale-taramasi.md)
- **Çıktı:** Tablo: iddia | karar | kaynak (yazar, yıl, yayın yeri) | not.
- **Kontrol:** Kaynak gerçekten açılıp okundu mu? Uydurma atıf var mı? Sayılar kaynaktakiyle aynı mı?

<a id="k02-2"></a>
## 02.2 · Makale kodunu küçük bir örnekle denemek

- **Tetikleyiciler:** makaleyi dene, yeniden üret, reproduce, makale kodunu çalıştır, deney
- **Boy:** L
- **Görev dağılımı:**
  - Okuyucu: Repo yapısını ve giriş noktalarını çıkarma.
  - Beyin: Deney tasarımı ve sonuç karşılaştırması.
  - Sen: GPU ve çalışma ortamı.
- **Adımlar:**
  1. KART'ta lisansa ve son commit tarihine bak. Lisans yoksa kod yalnızca okunur.
  2. Kodu ayrı bir klasöre kopyala ya da `-Cek` ile `kaynak/` klasörüne çek. Arşivdeki kopyayı değiştirme.
  3. Sanal ortam kur. Kurulum komutlarını KART'ın "Hızlı kullanım" bölümünden al ve çalıştırmadan önce kullanıcıya göster.
  4. En küçük veriyle çalıştır; makaledeki bir sayıyla karşılaştır.
  5. Sapma varsa raporla. Nedenini tahmin etme; denediklerini yaz.
- **Araçlar:** [labmlai/annotated_deep_learning_paper_implementations](./labmlai__annotated_deep_learning_paper_implementations/KART.md) · [princeton-nlp/tree-of-thought-llm](./princeton-nlp__tree-of-thought-llm/KART.md) · [ysymyth/ReAct](./ysymyth__ReAct/KART.md) · [microsoft/LoRA](./microsoft__LoRA/KART.md) · [pytorch/pytorch](./pytorch__pytorch/KART.md) (çoğu makale kodunun altyapısı)
- **Alternatifler:** [google-research/bert](./google-research__bert/KART.md) · [kojima-takeshi188/zero_shot_cot](./kojima-takeshi188__zero_shot_cot/KART.md) · [facebookresearch/MobileLLM](./facebookresearch__MobileLLM/KART.md) · [artidoro/qlora](./artidoro__qlora/KART.md) · [microsoft/unilm](./microsoft__unilm/KART.md) · [Physical-Intelligence/openpi](./Physical-Intelligence__openpi/KART.md) (robot)
- **Çıktı:** Kullanılan komutlar, ortam bilgisi, sonuç tablosu (beklenen | çıkan).
- **Kontrol:** Rastgelelik tohumu sabit mi? İkinci çalıştırmada aynı sonuç çıkıyor mu?

<a id="k02-3"></a>
## 02.3 · Türkçe metnin token maliyetini ölçmek

- **Tetikleyiciler:** kaç token, türkçe pahalı mı, token say, maliyet hesapla, tokenizer
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Hesap. Başka role gerek yok.
- **Adımlar:**
  1. En az 500 kelimelik örnek bir metin al.
  2. OpenAI modelleri için tiktoken ile say. Claude için API'nin token sayma uç noktasını (`count_tokens`) kullan; tokenizer'lar farklıdır.
  3. Aynı metnin İngilizcesiyle oranla.
  4. Fiyat tablosuyla çarp ([rehber C1](../../rehber/verimli-kullanim.md)).
- **Araçlar:** [openai/tiktoken](./openai__tiktoken/KART.md) · [karpathy/minbpe](./karpathy__minbpe/KART.md) · [google/sentencepiece](./google__sentencepiece/KART.md)
- **Çıktı:** Tablo: dil | token | maliyet.
- **Kontrol:** Fiyat tablosunun tarihi ne? Tokenizer doğru model için mi?

<a id="k02-4"></a>
## 02.4 · Kendi verinle küçük bir model eğitmek

- **Tetikleyiciler:** model eğit, tahmin modeli kur, sınıflandırıcı eğit, makine öğrenmesi modeli, aykırı değer bul, anomali tespiti
- **Boy:** M
- **Girdi:** Tablo ya da etiketli metin; tahmin edilecek sütun.
- **Görev dağılımı:**
  - Beyin: Problemi adlandırmak, yöntemi seçmek, kodu yazmak, sonucu değerlendirmek.
  - Okuyucu: Büyük veri dosyasının yapısını özetlemek.
  - Sen: Verinin kullanım izni.
- **Adımlar:**
  1. Problemi adlandır: sınıflandırma, sayı tahmini (regresyon), kümeleme ya da aykırı değer. Çoğu zaman dil modeli gerekmez ([model-haritasi.md §3](../../00-dusunce-sistemi/model-haritasi.md)).
  2. Önce basit bir taban çizgisi kur: scikit-learn ile lojistik regresyon ya da karar ağacı.
  3. Veriyi eğitim ve test diye ayır; test verisine yalnızca en sonda bak.
  4. Aykırı değer işiyse pyod ile dene.
  5. Taban çizgisi yetmezse ve veri büyükse sinir ağına geç (keras).
  6. Metin sınıflandırmada önce gömme ve basit bir sınıflandırıcı dene; ince ayar en son seçenektir ([05.4](../05-llm-altyapi/GOREVLER.md#k05-4)).
- **Araçlar:** [scikit-learn/scikit-learn](./scikit-learn__scikit-learn/KART.md) · [yzhao062/pyod](./yzhao062__pyod/KART.md) · [keras-team/keras](./keras-team__keras/KART.md) · [microsoft/ML-For-Beginners](../01-ogrenme/microsoft__ML-For-Beginners/KART.md) (öğrenmek için)
- **Alternatifler:** [tensorflow/tensorflow](./tensorflow__tensorflow/KART.md) · [ludwig-ai/ludwig](../05-llm-altyapi/ludwig-ai__ludwig/KART.md)
- **Çıktı:** Çalışan bir betik ya da not defteri; test skoru ve taban çizgisiyle karşılaştırma.
- **Kontrol:** Test verisi eğitimde kullanılmadı mı? Skor taban çizgisinden iyi mi?
