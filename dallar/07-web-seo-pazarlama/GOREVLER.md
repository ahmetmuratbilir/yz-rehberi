# 07 · Görev kartları: Web, SEO ve pazarlama

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k07-1"></a>
## 07.1 · Anahtar kelime analizi

- **Tetikleyiciler:** anahtar kelime, keyword, kelime araştırması, hangi kelimeleri hedefleyelim, içerik planı
- **Boy:** M
- **Girdi:** Site adresi, hedef ülke ve dil, 3–5 rakip. Varsa Search Console ve Keyword Planner dışa aktarımı.
- **Görev dağılımı:**
  - Beyin: Niyet kümeleri, önceliklendirme, sayfa eşlemesi.
  - Ücretsiz API: Ham kelime listesini niyete göre toplu etiketleme (`devret.py --satir --grup 20`).
  - Sen: Search Console ve Keyword Planner verisini dışa aktarma.
- **Adımlar:**
  1. Veriyi topla: Search Console sorguları (son 3–12 ay), Keyword Planner ve rakip sayfa başlıkları. Veri yoksa tahmini hacmi [Doğrulanamadı] diye işaretle.
  2. Listeyi temizle; yinelenenleri ve yazım farklarını birleştir.
  3. Her kelimeyi niyete göre etiketle: bilgi, ticari, yerel, marka. Bunu ücretsiz API'ye devret, 10 satırını Beyin kontrol etsin.
  4. Kelimeleri kümele. Her kümeye tek bir hedef sayfa ata; böylece iki sayfa aynı kelimede yarışmaz.
  5. Önceliklendir: iş değeri × ulaşılabilirlik. İlk 10 kümeyi seç.
- **Araçlar:** Kuruluysa `anahtar-kelime-analizi` skill'i ve searchfit-seo eklentisi (`keyword-clustering`). Kuruluysa Search Console MCP. Teknik denetim için [AgriciDaniel/claude-seo](./AgriciDaniel__claude-seo/KART.md).
- **Çıktı:** Tablo: küme | kelimeler | niyet | hacim | hedef sayfa | öncelik | veri kaynağı.
- **Kontrol:** Her hacim sayısının kaynağı var mı? Aynı kelime iki sayfaya atanmamış mı?

<a id="k07-2"></a>
## 07.2 · Teknik SEO denetimi

- **Tetikleyiciler:** seo denetimi, site neden çıkmıyor, teknik seo, site hızı, indekslenmiyor, audit, sıralama düştü
- **Boy:** M
- **Girdi:** Kod tabanı ya da canlı site adresi. Varsa Search Console erişimi.
- **Görev dağılımı:**
  - Okuyucu: Kod tabanında başlık, meta, canonical ve sitemap taraması.
  - Beyin: Bulguları önceliklendirme ve düzeltme.
  - Sen: Search Console erişimi ve canlıya alma onayı.
- **Adımlar:**
  1. Kapsamı belirle: kod tabanı mı, canlı site mi, ikisi mi?
  2. Tek bir denetim aracı seç ve çalıştır (claude-seo ya da searchfit-seo `seo-audit`). İkisini birlikte kurma.
  3. Bulguları etkiye göre sırala: önce indekslenme ve tarama, sonra hız ve Core Web Vitals, en son meta etiketleri.
  4. Düzeltmeleri küçük ve geri alınabilir değişikliklerle uygula.
  5. Search Console'da 4–8 hafta sonra aynı ölçülerle karşılaştır.
- **Araçlar:** [AgriciDaniel/claude-seo](./AgriciDaniel__claude-seo/KART.md) · kuruluysa searchfit-seo (`seo-audit`, `technical-seo`)
- **Çıktı:** Tablo: bulgu | örnek URL | etki | zahmet | düzeltme.
- **Kontrol:** Her bulgu örnek bir URL'de gerçekten var mı? Düzeltme başka sayfayı bozmuyor mu?

<a id="k07-3"></a>
## 07.3 · SEO içeriği yazmak

- **Tetikleyiciler:** blog yazısı, içerik yaz, makale yaz, sayfa metni, landing metni, ürün açıklaması
- **Boy:** M
- **Girdi:** Hedef kelime kümesi (07.1), okur, marka sesi, iç bağlantı verilecek sayfalar.
- **Görev dağılımı:**
  - Beyin: İçerik özeti (brief), taslak ve son düzenleme.
  - Ücretsiz API: Başlık ve meta açıklama alternatifleri, çok sayıda ürün açıklaması taslağı.
  - Sen: Marka sesi onayı ve olgu kontrolü.
- **Adımlar:**
  1. İçerik özetini yaz: hedef küme, niyet, okur, bölümler, iç bağlantılar.
  2. İlk 5 arama sonucunun başlık yapısını incele ([06.2](../06-rag-veri/GOREVLER.md#k06-2)).
  3. Taslak yaz: önce okurun sorusuna doğrudan cevap, sonra ayrıntı.
  4. Her sayıyı ve iddiayı doğrula ([10.1](../10-guvenlik-degerlendirme/GOREVLER.md#k10-1)).
  5. Başlık ve meta alternatiflerini ücretsiz API'ye ürettir; seçimi Beyin yapsın.
- **Araçlar:** [coreyhaines31/marketingskills](./coreyhaines31__marketingskills/KART.md) · kuruluysa searchfit-seo (`content-brief`, `create-content`) · [blader/humanizer](./blader__humanizer/KART.md) (yalnızca üslup için)
- **Çıktı:** İçerik özeti + metin + 3 başlık + 3 meta açıklama.
- **Kontrol:** Kaynaksız istatistik var mı? Kelime doldurma var mı? İç bağlantılar çalışıyor mu?

<a id="k07-4"></a>
## 07.4 · Yapılandırılmış veri (schema) eklemek

- **Tetikleyiciler:** schema, json-ld, rich snippet, zengin sonuç, yapılandırılmış veri, yerel işletme bilgisi
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Türü seçme ve JSON-LD üretme.
  - Sen: Canlıya alma.
- **Adımlar:**
  1. Sayfa türünü belirle: LocalBusiness, Article, FAQPage ya da Product.
  2. JSON-LD'yi yalnızca sayfada görünen bilgilerle üret.
  3. Google'ın zengin sonuç testiyle doğrula.
  4. Sayfanın `<head>` bölümüne ekle.
- **Araçlar:** Kuruluysa searchfit-seo (`schema-markup`).
- **Çıktı:** Yapıştırmaya hazır JSON-LD bloğu.
- **Kontrol:** Schema'daki her bilgi sayfada da görünüyor mu? Sahte puan ya da yorum yok mu?

<a id="k07-5"></a>
## 07.5 · YZ cevap motorlarında görünürlük (GEO)

- **Tetikleyiciler:** chatgpt'de çıkmak, yapay zeka aramasında görünmek, geo, aeo, ai overview, llm görünürlüğü
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Soru listesi, içerik değişiklikleri.
  - Ücretsiz API: Hedef soru listesini konuya göre toplu gruplama.
  - Sen: Ölçüm aracına erişim.
- **Adımlar:**
  1. Hedef soruları listele: kullanıcı bir YZ'ye ne sorar?
  2. Mevcut görünürlüğü ölç. Kuruluysa Semrush ya da searchfit `ai-visibility` kullan; değilse aynı soruları elle sor ve kaydet.
  3. İçeriğe doğrudan cevap paragrafları, kaynak gösterimi ve tutarlı işletme bilgisi ekle.
  4. 4–8 hafta sonra aynı sorularla yeniden ölç.
- **Araçlar:** [zubair-trabzada/geo-seo-claude](./zubair-trabzada__geo-seo-claude/KART.md) · kuruluysa searchfit-seo (`ai-visibility`)
- **Çıktı:** Soru | şu an görünüyor mu | hedef sayfa | yapılacak değişiklik.
- **Kontrol:** Ölçüm aynı sorularla mı tekrarlandı? [Yorum] Alan yeni; etkiler kesin değil, söz verme.

<a id="k07-6"></a>
## 07.6 · Rakip analizi

- **Tetikleyiciler:** rakip analizi, rakipler ne yapıyor, rakip karşılaştırması, rakip siteleri
- **Boy:** M
- **Görev dağılımı:**
  - Ücretsiz API: Toplanan rakip sayfalarının toplu özeti.
  - Beyin: Boşluk analizi ve öneriler.
- **Adımlar:**
  1. 3–5 rakip seç.
  2. Sayfa yapılarını ve başlıklarını topla ([06.2](../06-rag-veri/GOREVLER.md#k06-2)).
  3. Kuruluysa Semrush ile kelime örtüşmesine bak.
  4. Boşluğu bul: rakiplerde olup sende olmayan konular.
  5. Öncelikli öneri listesini çıkar.
- **Araçlar:** [firecrawl/firecrawl](../06-rag-veri/firecrawl__firecrawl/KART.md) · kuruluysa searchfit-seo (`competitor-analyzer`)
- **Çıktı:** Rakip | güçlü konular | bizde eksik | öneri.
- **Kontrol:** Verinin tarihi yazılı mı? Tahmini trafik [Doğrulanamadı] diye işaretli mi?

<a id="k07-7"></a>
## 07.7 · Kişiselleştirilmiş toplu e-posta (kampanya)

- **Tetikleyiciler:** kişiselleştirilmiş e-posta, kampanya metni, müşteri listesi, her müşteriye özel, toplu e-posta, mail merge, bülten gönder
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Segmentler ve her segment için yer tutuculu şablon.
  - Yerel betik: Şablonu listeyle birleştirme ([11.7](../11-gunluk-isler/GOREVLER.md#k11-7)).
  - Sen: Liste, gönderim aracı ve gönderim onayı.
  - Ücretsiz API: **Kullanılmaz.** Müşteri listesi kişisel veridir.
- **Adımlar:**
  1. Kişisel veriyi hiçbir modele gönderme. Modelin görmesi gereken tek şey sütun adları ve segmentler olsun (ör. şehir, ilgi alanı).
  2. Listeyi 2–5 segmente ayır.
  3. Beyin, her segment için bir şablon yazsın: konu satırı ve gövde; `{ad}`, `{sehir}` gibi yer tutucularla.
  4. Birleştirmeyi yerel bir betik yapsın: CSV + şablon → her kişi için metin. Önce deneme modunda 5 kişiyle çalıştır.
  5. Gönderimi kullanıcının kendi e-posta aracı yapsın. Ticari ileti onayı ve abonelikten çıkma bağlantısı olsun (Türkiye'de İYS ve KVKK; [Genel Bilgi], hukuki tavsiye değildir).
- **Araçlar:** [coreyhaines31/marketingskills](./coreyhaines31__marketingskills/KART.md) (metin) · birleştirme betiği için [11.7](../11-gunluk-isler/GOREVLER.md#k11-7)
- **Çıktı:** Segment başına şablon, birleştirme betiği ve 5 kişilik deneme çıktısı.
- **Kontrol:** Kişisel veri herhangi bir modele ya da ücretsiz API'ye gitti mi? Yer tutucular her kayıtta doldu mu? Abonelikten çıkma bağlantısı var mı?
