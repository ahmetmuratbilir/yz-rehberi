# 06 · Görev kartları: RAG ve veri

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k06-1"></a>
## 06.1 · Belgelerimle konuşan bir asistan (RAG)

- **Tetikleyiciler:** belgelerime göre cevap versin, pdf'lerle sohbet, kendi verimle, şirket dokümanları, rag, bilgi bankası
- **Boy:** L
- **Görev dağılımı:**
  - Beyin: Mimari ve test seti.
  - Okuyucu: Belgelerin yapısını özetleme.
  - Yerel: Belgeler gizliyse model.
  - Sen: Belgeler ve erişim.
- **Adımlar:**
  1. 20 gerçek soru ve beklenen cevaplarını yaz. Bunlardan 2'sinin cevabı belgelerde olmasın.
  2. Belgeler az ve kısaysa RAG kurma. Doğrudan bağlama koy ve önbellek kullan ([09.3](../09-prompt-baglam/GOREVLER.md#k09-3)).
  3. Değilse belgeleri metne çevir ([06.3](#k06-3)), sonra llama_index ile parçala ve indeksle.
  4. Önce getirme doğruluğunu ölç, sonra cevabı.
  5. "Bilmiyorum" kuralını koy ([rehber Şablon 1](../../rehber/verimli-kullanim.md)).
- **Araçlar:** [run-llama/llama_index](./run-llama__llama_index/KART.md) · [infiniflow/ragflow](./infiniflow__ragflow/KART.md) · [MODSetter/SurfSense](./MODSetter__SurfSense/KART.md) · [NirDiamant/RAG_Techniques](./NirDiamant__RAG_Techniques/KART.md)
- **Alternatifler:** [Tencent/WeKnora](./Tencent__WeKnora/KART.md) · [StarTrail-org/PixelRAG](./StarTrail-org__PixelRAG/KART.md) · [datawhalechina/all-in-rag](./datawhalechina__all-in-rag/KART.md) (Çince kurs) · [Tongji-KGLLM/RAG-Survey](../01-ogrenme/Tongji-KGLLM__RAG-Survey/KART.md) (makale taraması)
- **Çıktı:** Çalışan asistan ve test sonucu (getirme doğruluğu, cevap sadakati).
- **Kontrol:** Belgede cevabı olmayan 2 soruya "bilmiyorum" diyor mu?

<a id="k06-2"></a>
## 06.2 · Web'den veri toplamak

- **Tetikleyiciler:** siteden veri çek, scrape, kazı, crawl, rakip sitesini topla, fiyatları topla, sayfaları indir
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Hedef ve kurallar.
  - Ücretsiz API: Toplanan sayfaların toplu özeti ya da etiketlenmesi.
- **Adımlar:**
  1. robots.txt dosyasını ve sitenin şartlarını kontrol et.
  2. Araç seç: az sayfa ve LLM'e hazır metin için firecrawl; çok sayfa ve kurallı tarama için scrapy.
  3. Hız sınırı koy.
  4. Çıktıyı yapılandır: CSV ya da JSON.
  5. Toplanan veride kişisel bilgi var mı, kontrol et.
- **Araçlar:** [firecrawl/firecrawl](./firecrawl__firecrawl/KART.md) · [scrapy/scrapy](./scrapy__scrapy/KART.md) · [unclecode/crawl4ai](./unclecode__crawl4ai/KART.md) · [D4Vinci/Scrapling](./D4Vinci__Scrapling/KART.md)
- **Alternatifler:** [apache/seatunnel](./apache__seatunnel/KART.md) (büyük veri aktarımı)
- **Çıktı:** Yapılandırılmış veri dosyası.
- **Kontrol:** Rastgele 5 kaydı kaynak sayfayla karşılaştır.

<a id="k06-3"></a>
## 06.3 · PDF ya da görüntüden metin çıkarmak

- **Tetikleyiciler:** pdf'ten metin, ocr, taranmış belge, fotoğraftaki yazı, görüntüden metin, faturayı oku
- **Boy:** S; çok sayıda belge varsa M
- **Görev dağılımı:**
  - Beyin: Araç seçimi ve kalite kontrolü.
  - Yerel: Belgeler gizliyse OCR yerelde çalışır.
- **Adımlar:**
  1. PDF'in metin katmanı var mı bak. Varsa metni doğrudan çıkar; OCR gerekmez.
  2. Yoksa OCR kullan: karmaşık düzen ve tablo için PaddleOCR, hafif iş için tesseract.
  3. Türkçe karakterleri örnek bir sayfada test et.
  4. Gizli belgeleri yalnızca yerelde işle.
- **Araçlar:** [PaddlePaddle/PaddleOCR](./PaddlePaddle__PaddleOCR/KART.md) · [tesseract-ocr/tesseract](./tesseract-ocr__tesseract/KART.md)
- **Çıktı:** Metin ya da yapılandırılmış veri.
- **Kontrol:** ı, ş, ğ doğru mu? Tablolar bozulmuş mu?

<a id="k06-4"></a>
## 06.4 · Bir konuyu kaynaklı derin araştırmak

- **Tetikleyiciler:** araştır, derin araştırma, kaynaklı rapor, literatür taraması, piyasa araştırması, karşılaştırmalı inceleme
- **Boy:** L
- **Görev dağılımı:**
  - Beyin: Soru ağacı ve sentez.
  - Okuyucu: Kaynakların özetlenmesi.
  - Ücretsiz API: Kaynak listesinin konuya göre toplu etiketlenmesi.
- **Adımlar:**
  1. Ana soruyu 3–5 alt soruya böl.
  2. Her alt soru için kaynak ara. Hakemli ve resmî kaynaklar öncelikli.
  3. Kaynakları `ozetleyici` ile özetle; her özet kaynağın adını taşısın.
  4. Çelişen bulguları ayrı bir bölümde göster.
  5. Her iddiası bir kaynağa bağlı rapor yaz.
- **Araçlar:** Kuruluysa `deep-research` skill'i · [LearningCircuit/local-deep-research](./LearningCircuit__local-deep-research/KART.md) · [mvanhorn/last30days-skill](./mvanhorn__last30days-skill/KART.md)
- **Alternatifler:** [Imbad0202/academic-research-skills](../09-prompt-baglam/Imbad0202__academic-research-skills/KART.md) · [koala73/worldmonitor](./koala73__worldmonitor/KART.md) (haber) · [openbq-org/OpenBB](./openbq-org__OpenBB/KART.md) (finans verisi)
- **Çıktı:** Kaynaklı rapor.
- **Kontrol:** Her kaynak açılıp okundu mu? Uydurma atıf var mı?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [Panniantong/Agent-Reach](./Panniantong__Agent-Reach/KART.md): Karantina: platformları API'siz okur; platform şartları riski. Web verisi için 06.2
