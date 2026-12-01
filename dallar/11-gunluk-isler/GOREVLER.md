# 11 · Görev kartları: Günlük işler

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k11-1"></a>
## 11.1 · E-posta, dilekçe ya da resmî yazı yazmak

- **Tetikleyiciler:** e-posta, mail, dilekçe, resmi yazı, mesaj taslağı, cevap metni, metni düzelt, daha profesyonel yap
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Taslak ve düzenleme.
  - Sen: Kişisel bilgiler ve son onay.
- **Adımlar:**
  1. Dört şeyi netleştir: kime, amaç (tek cümle), ton (resmî ya da samimi), uzunluk. Eksikse en fazla 2 soru sor.
  2. Kişisel bilgileri yer tutucuyla bırak: `[Ad Soyad]`, `[Telefon]`.
  3. Taslağı yaz: ilk cümlede amaç, sonra gerekçe, sonda istenen eylem ve tarih.
  4. Kullanıcı örnek bir metin verdiyse üslubu ona yaklaştır.
  5. İki seçenek ver: kısa ve biraz daha ayrıntılı.
- **Araçlar:** [rehber Şablon 2](../../rehber/verimli-kullanim.md) (kısa ve doğrudan cevap) · Word çıktısı için kuruluysa `docx` skill'i
- **Çıktı:** Kopyalanmaya hazır metin; e-postada konu satırı dahil.
- **Kontrol:** Tarih, isim ve sayılar doğru mu? Yer tutucu kalmış mı? Resmî yazıda kurum adı ve tarih biçimi doğru mu?

<a id="k11-2"></a>
## 11.2 · Metin çevirmek

- **Tetikleyiciler:** çevir, tercüme et, ingilizceye çevir, türkçeye çevir, translate, yerelleştir
- **Boy:** S; çok sayıda metin varsa M
- **Görev dağılımı:**
  - Beyin: Tek ya da önemli metnin çevirisi, terim listesi ve kontrol.
  - Ücretsiz API: Çok sayıda kısa metnin taslak çevirisi; veri gizli değilse.
  - Yerel: Gizli belgenin taslak çevirisi.
- **Adımlar:**
  1. Hedef dili, okuru ve tonu belirle. Terim listesi varsa al; marka adları çevrilmez.
  2. Tek ya da önemli bir metni Beyin çevirir.
  3. Çok sayıda kısa metin varsa (ürün adları, arayüz yazıları) ücretsiz API'ye `--satir --grup 20` ile devret ([05.3](../05-llm-altyapi/GOREVLER.md#k05-3)). Terim listesini görev cümlesine yaz.
  4. Rastgele 10 satırı Beyin kontrol etsin: anlam kayması ve terim tutarlılığı.
  5. Web sitesi ya da SEO metniyse kuruluysa searchfit-seo `translate-content` skill'ini kullan.
- **Araçlar:** `araclar/devret.py` · kuruluysa searchfit-seo (`translate-content`)
- **Çıktı:** Çeviri metni; toplu işte tablo (kaynak | çeviri).
- **Kontrol:** Sayılar, birimler ve özel adlar korunmuş mu? Aynı terim her yerde aynı mı çevrilmiş?

<a id="k11-3"></a>
## 11.3 · Bir metni ya da belgeyi özetlemek

- **Tetikleyiciler:** özetle, özet çıkar, raporu özetle, belgeyi özetle, kısaca anlat, ana fikir ne, bu belgede ne var, madde madde
- **Boy:** S; çok sayıda ya da çok uzun belge varsa M
- **Görev dağılımı:**
  - Beyin: Tek belgenin özeti ve son düzenleme.
  - Okuyucu: Çok uzun ya da çok sayıda belgenin bölüm bölüm özeti (`ozetleyici`).
  - Ücretsiz API: Gizli olmayan çok sayıda kısa metnin toplu özeti.
  - Yerel: Gizli belgeler.
- **Adımlar:**
  1. Özetin amacını sor ya da varsay: karar vermek mi, hatırlamak mı, birine iletmek mi?
  2. Uzunluğu sabitle: 5 madde ya da 5 cümle.
  3. Belge taranmış PDF ya da görüntüyse önce metne çevir ([06.3](../06-rag-veri/GOREVLER.md#k06-3)).
  4. Uzun belgede önce bölüm bölüm özetle, sonra birleştir.
  5. Her maddenin belgede nereden geldiğini yaz: sayfa ya da bölüm.
- **Araçlar:** Kuruluysa `pdf` skill'i · uzun belge ve önbellek için [09.3](../09-prompt-baglam/GOREVLER.md#k09-3)
- **Çıktı:** 5 madde ve her maddenin kaynak yeri.
- **Kontrol:** Belgede olmayan bilgi eklenmiş mi? Sayılar belgedekiyle aynı mı?

<a id="k11-4"></a>
## 11.4 · Excel ya da CSV verisini analiz etmek

- **Tetikleyiciler:** excel, csv, tabloyu analiz et, veri analizi, grafik çiz, pivot, satış verisi, ortalama hesapla
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Soru, analiz kodu ve yorum.
  - Ücretsiz API: Serbest metin sütununun toplu kategorilenmesi; veri gizli değilse.
  - Sen: Veriyi paylaşmadan önce gereksiz kişisel bilgileri çıkarma.
- **Adımlar:**
  1. Soruyu tek cümleyle yaz. Örnek: "Hangi ürün en çok sattı?"
  2. Veriyi oku. Sütun adlarını, satır sayısını ve eksik değerleri raporla.
  3. Hesabı kodla yap (ör. pandas). Sayıları YZ'ye tahmin ettirme.
  4. Bir grafik çiz; eksenleri ve birimi yaz.
  5. Bulguyu 3 maddede yorumla. Neden-sonuç iddiasında dikkatli ol.
- **Araçlar:** Kuruluysa `xlsx` skill'i · tahmin ya da sınıflandırma gerekiyorsa [scikit-learn/scikit-learn](../02-bilim-temelleri/scikit-learn__scikit-learn/KART.md)
- **Çıktı:** Özet tablo, bir grafik ve 3 maddelik yorum. İstenirse düzenlenmiş Excel dosyası.
- **Kontrol:** Toplamlar ham veriyle tutuyor mu? Eksik ve yinelenen satırların nasıl işlendiği yazılı mı?

<a id="k11-5"></a>
## 11.5 · Sunum hazırlamak

- **Tetikleyiciler:** sunum hazırla, slayt, powerpoint, pptx, sunum yap, slide
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Akış, slayt yapısı ve metin.
  - Sen: Kurum şablonu, logo ve son onay.
- **Adımlar:**
  1. Dinleyiciyi, süreyi ve tek ana mesajı yaz.
  2. Akışı çıkar: başlık, sorun, çözüm, kanıt, eylem. Kaba kural: dakikada yaklaşık bir slayt [Genel Bilgi].
  3. Her slayta tek fikir koy; en fazla 3–4 madde.
  4. Sayı ve grafik varsa kaynağını slayta yaz.
  5. Kuruluysa `pptx` skill'iyle dosyayı üret. Değilse slayt metinlerini ve konuşmacı notlarını ver.
- **Araçlar:** Kuruluysa `pptx` skill'i · görseller için [08.2](../08-tasarim-medya/GOREVLER.md#k08-2)
- **Çıktı:** .pptx dosyası ya da slayt slayt metin ve konuşmacı notları.
- **Kontrol:** Slayt sayısı süreye uygun mu? Her sayının kaynağı var mı? Yazılar okunacak büyüklükte mi?

<a id="k11-6"></a>
## 11.6 · Word ya da PDF belgesi hazırlamak

- **Tetikleyiciler:** word belgesi, docx, pdf hazırla, belge oluştur, form doldur, pdf birleştir, rapor dosyası
- **Boy:** S; uzun bir raporsa M
- **Görev dağılımı:**
  - Beyin: İçerik ve dosya üretimi.
  - Sen: İçerik onayı.
- **Adımlar:**
  1. Belgenin türünü ve bölümlerini belirle.
  2. İçeriği önce düz metin olarak yaz ve onaylat.
  3. Kuruluysa `docx` ya da `pdf` skill'iyle dosyayı üret; başlık stilleri ve sayfa numarası ekle.
  4. PDF birleştirme, bölme ya da form doldurma için `pdf` skill'ini kullan.
- **Araçlar:** Kuruluysa `docx` ve `pdf` skill'leri · rapor düzenli üretilecekse [04.4](../04-ajan-otomasyon/GOREVLER.md#k04-4)
- **Çıktı:** .docx ya da .pdf dosyası.
- **Kontrol:** Başlıklar ve içindekiler doğru mu? Kişisel bilgiler yalnızca gereken yerde mi?

<a id="k11-7"></a>
## 11.7 · Küçük bir otomasyon betiği yazmak

- **Tetikleyiciler:** script yaz, betik yaz, dosyaları yeniden adlandır, excel dosyalarını birleştir, toplu işlem, klasördeki dosyalar, bilgisayarda otomatik yap
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Betik ve açıklama.
  - Sen: Deneme çıktısını onaylama ve gerçek çalıştırma.
- **Adımlar:**
  1. Girdiyi ve çıktıyı bir örnekle yaz. Örnek: "Bu klasördeki 50 PDF'i tarihe göre yeniden adlandır."
  2. Dili seç: Windows'ta PowerShell ya da Python.
  3. Bir deneme modu ekle: betik hiçbir şeyi değiştirmeden ne yapacağını listelesin.
  4. Silme ya da üzerine yazma varsa önce yedek al.
  5. Kullanıcı deneme çıktısını onaylayınca gerçek çalıştırmaya geç.
- **Araçlar:** Daha büyük bir kod işi için [03.2](../03-yz-ile-yazilim/GOREVLER.md#k03-2) · tekrarlayan iş için [04.1](../04-ajan-otomasyon/GOREVLER.md#k04-1)
- **Çıktı:** Betik dosyası ve kullanım komutu.
- **Kontrol:** Deneme modu var mı? Betik geri alınamaz bir işi onaysız yapıyor mu?

<a id="k11-8"></a>
## 11.8 · Kaynaklı kısa cevap ya da karşılaştırma

- **Tetikleyiciler:** nedir, hangisi daha iyi, karşılaştır, farkı ne, öner, tavsiye, ne almalıyım, güncel bilgi
- **Boy:** S; karar önemliyse M
- **Görev dağılımı:**
  - Beyin: Cevap ve karşılaştırma.
  - Okuyucu: Birden çok kaynak sayfasının özeti.
- **Adımlar:**
  1. Soru güncel bilgi gerektiriyor mu (fiyat, sürüm, mevzuat)? Gerektiriyorsa web'de ara.
  2. En az 2 bağımsız kaynak bul; resmî kaynak öncelikli.
  3. Karşılaştırma ölçütlerini kullanıcının amacına göre seç: bütçe, kullanım, süre.
  4. Kısa cevap ve gerekiyorsa tablo ver; her iddianın kaynağını yaz.
  5. Kesin olmayan bilgiyi [Doğrulanamadı] diye işaretle.
- **Araçlar:** Derin araştırma gerekirse [06.4](../06-rag-veri/GOREVLER.md#k06-4) · iddia doğrulama için [02.1](../02-bilim-temelleri/GOREVLER.md#k02-1)
- **Çıktı:** 3–5 cümlelik cevap; gerekiyorsa karşılaştırma tablosu ve kaynak bağlantıları.
- **Kontrol:** Kaynaklar güncel mi? Tek kaynak bir reklam ya da satış sayfası mı?

<a id="k11-9"></a>
## 11.9 · Özgeçmiş (CV) ve iş başvurusu hazırlamak

- **Tetikleyiciler:** özgeçmiş, cv, iş başvurusu, başvuru mektubu, motivasyon mektubu, cover letter, linkedin profili
- **Boy:** S
- **Girdi:** Mevcut özgeçmiş ve ilan metni.
- **Görev dağılımı:**
  - Beyin: Yazmak ve ilana uyarlamak. Özgeçmiş kişisel veridir; ücretsiz API'ye gitmez.
  - Sen: Bilgilerin doğruluğu.
- **Adımlar:**
  1. İlandan aranan 5–8 beceriyi çıkar.
  2. Özgeçmişteki deneyimleri bu becerilere göre sırala. Her satır kullanıcının verdiği bir bilgiye dayanır.
  3. Her deneyimi sonucuyla yaz: ne yaptın, ne değişti; mümkünse sayıyla.
  4. Başvuru mektubu üç paragraftır; ilk cümle o ilana özeldir.
  5. Word ya da PDF gerekiyorsa [11.6](#k11-6).
- **Araçlar:** [AienTech/dossier](../07-web-seo-pazarlama/AienTech__dossier/KART.md) (bilgisayarda çalışan özgeçmiş uygulaması; AGPL-3.0)
- **Çıktı:** İlana uyarlanmış özgeçmiş ve başvuru mektubu.
- **Kontrol:** Her iddia kullanıcının verdiği bilgiye dayanıyor mu?
