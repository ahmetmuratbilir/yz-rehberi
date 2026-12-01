# Makale taraması (141 kaynak)

> **Kaynak:** Bu dosya `YZ_Ana_Rehber.md, Kısım B` dosyasının 26 Kasım 2026 tarihli kopyasıdır. Asıl dosya ders klasöründe durur ve değiştirilmedi.
> Bazı başlıklar ders haftalarına göre adlandırılmış; içerik geneldir. Metindeki dosya adları ders klasörünü gösterir. Bu repodaki karşılıkları:
> - `YZ_Ana_Rehber.md` Kısım B → [makale-taramasi.md](makale-taramasi.md)
> - Kısım C → [verimli-kullanim.md](verimli-kullanim.md)
> - `YZ_Repo_Katalogu.md` → [repo-degerlendirme.md](repo-degerlendirme.md)


Hazırlanma: 14 Kasım 2026 · Atıf sayıları ve kaynaklara erişim: 14 Kasım 2026
Kapsam: ara sınav dosyalarındaki bilgiler (Hafta 1–7) ve bu bilgilerin dayandığı akademik literatür

Bu dosya bir **ektir**. Çalışma sayfasını, testleri, ders dosyalarını ve ilk ek dosyayı (Kısım A) değiştirmez.

> **Sınav uyarısı:** Sınavda müfredat ve ders notları ne diyorsa onu işaretle. Bu dosya, ders bilgisinin akademik makalelerle ne kadar örtüştüğünü ve dersin ötesinde neler bilinmesi gerektiğini gösterir.

> **Not:** Bu taramayı bir yapay zeka (Claude) yaptı. Makalelerin çoğunda yalnızca özet (abstract) okundu. Bir iddiadan şüphelenirsen kaynakçadaki linkten makaleyi aç.

---

## B0. Sonuç tablosu

- **Taranan akademik kaynak:** 141 kayıt (124 arXiv makalesi + 17 dergi makalesi). 139 tanesinin yayın yeri ve atıf sayısı Semantic Scholar'dan doğrulandı. Ek olarak 1 makalenin tam metni (PDF) ve 6 haber, mahkeme ve rapor kaynağı kullanıldı.
- **Karşılaştırılan bilgi:** 113 satır. Bunların 100 tanesi derste geçen bir bilgi, 13 tanesi derste olmayan yeni bir bilgi.
- **✓ Doğrulandı:** 91 satır. 8 tanesinde makale aynı şeyi neredeyse aynı sözlerle söylüyor (birebir).
- **≈ Nüans:** 13 satır. Bunların 3 tanesinde literatür kendi içinde çelişkili. Bölüm 9'da tartışmalı 5 konu ayrıca özetlendi.
- **+ Yeni bilgi:** 20 satır. Ayrıca bölüm B8'de 14 maddelik özet var.
- **[K] Sınavda çıkan (kırmızı) bilgiler:** 22 tanesi makaleyle eşleştirildi, 22 tanesi doğrulandı. Eşleştirilemeyenler bölüm B10'da.
- **Makalelerle doğrudan çelişen ders bilgisi:** bulunmadı. Ders bilgisinin hatalı ya da eskimiş olduğu yerler Kısım A'da.

**Okuma rehberi:**
- **✓** Ders bilgisi makaleyle doğrulandı. "Birebir" yazıyorsa makale aynı şeyi neredeyse aynı sözlerle söylüyor.
- **≈** Doğru ama makale bir nüans ekliyor, ya da literatür kendi içinde çelişkili.
- **+** Derste olmayan ama bilmeye değer yeni bilgi.
- **[K]** Hocanın test sorularında geçen bilgi (çalışma sayfasında kırmızıyla işaretli olanlar).

---

## B1. Hafta 1 · Yapay zekaya giriş (002_YapayZeka.ppt)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Deep Blue 1997'de Kasparov'u yendi (reaktif yapay zeka örneği) | Campbell vd. (2002), *Deep Blue*, Artificial Intelligence | Deep Blue'nun mimarisini anlatan makale. Özeti veri tabanında yok; maç tarihi önceki aramada doğrulandı. | ✓ Doğrulandı |
| AlphaGo, Lee Sedol'u yendi | Silver vd. (2016), Nature | AlphaGo'nun Nature makalesi (19.669 atıf). Maç Mart 2016'da Seul'de yapıldı, sonuç 4–1. | ✓ Doğrulandı |
| — (derste yok) | Turing (1950); McCarthy vd. (1955) Dartmouth önerisi | Turing 1950'de "Makineler düşünebilir mi?" sorusunu sordu. "Yapay zeka" (artificial intelligence) terimi 1955 tarihli Dartmouth yaz okulu önerisinde geçti. | + Yeni |

---

## B2. Hafta 2 · Temel kavramlar (müfredat s. 2–3)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Seq2seq'te bütün girdi tek bir sabit boyutlu vektöre sıkışır; attention her adımda girdinin tamamına bakar | Bahdanau vd. (2014), ICLR | Yazarlar sabit uzunluklu vektörün bir **darboğaz** olduğunu öne sürüyor; modelin kaynak cümlede ilgili parçaları kendisinin "araması" (soft-search) için attention'ı öneriyor. | ✓ Birebir |
| Transformer 2017'de "Attention Is All You Need" makalesiyle tanıtıldı | Vaswani vd. (2017), NeurIPS | İngilizce–Almanca çeviride 28,4 BLEU; İngilizce–Fransızca'da 41,8 BLEU. Eğitim 8 GPU'da 3,5 gün sürdü. Bu taramada en çok atıf alan makale. | ✓ Doğrulandı |
| BPE tokenization (GPT) | Sennrich vd. (2016), ACL | Nadir kelimeleri alt birimlere (subword) bölüyor; yöntem "byte pair encoding" sıkıştırma algoritmasına dayanıyor. | ✓ Doğrulandı |
| WordPiece (BERT) | Wu vd. (2016), Google NMT | Kelimeler sınırlı sayıda ortak alt birime ("wordpieces") bölünüyor; nadir kelime sorunu böyle çözülüyor. | ✓ Doğrulandı |
| SentencePiece (T5) | Kudo & Richardson (2018), EMNLP | Dilden bağımsız; alt birimleri doğrudan ham cümlelerden öğreniyor. | ✓ Doğrulandı |
| Embedding teknolojisi Word2Vec ve GloVe ile başladı | Mikolov vd. (2013a, 2013b) | 1,6 milyar kelimelik veriden bir günden kısa sürede kaliteli kelime vektörleri; kelime benzerliği testlerinde en iyi sonuç. | ✓ Doğrulandı |
| Günümüzde embedding'ler bağlama duyarlı (contextual) | Peters vd. (2018) ELMo; Devlin vd. (2018) BERT | ELMo, bir kelimenin bağlama göre değişen anlamını (çok anlamlılık) modelliyor ve altı görevde en iyi sonucu veriyor. | ✓ Doğrulandı |
| RNN'lerde gradyan kaybolması (vanishing gradient); çözüm LSTM | Pascanu vd. (2013), ICML; Hochreiter & Schmidhuber (1997) | Gradyanın kaybolması ve patlaması problemi analitik olarak inceleniyor. LSTM bu problem için önerildi (113.935 atıf). | ✓ Doğrulandı |
| BERT çift yönlü; tek çıkış katmanıyla birçok göreve uyarlanır | Devlin vd. (2018), NAACL | 11 görevde en iyi sonuç; GLUE skoru %80,5 (+7,7 puan). | ✓ Doğrulandı |

---

## B3. Hafta 3 · Büyük dil modelleri ve prompt engineering (müfredat s. 4–22)

### B3.1 Modeller ve eğitim

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| GPT otoregresif, sonraki kelimeyi tahmin eder; few-shot öğrenebilir | Brown vd. (2020) GPT-3, NeurIPS | 175 milyar parametreli otoregresif model; birkaç örnekle (few-shot) çeviri, soru-cevap gibi görevlerde güçlü. | ✓ Doğrulandı |
| T5 her görevi metinden metne (text-to-text) çevirir | Raffel vd. (2020), JMLR | Tek bir text-to-text çerçevesi; C4 veri setiyle özetleme, soru-cevap ve sınıflandırmada en iyi sonuçlar. | ✓ Doğrulandı |
| ChatGPT'nin nazik davranışı ince ayar aşamasında (RLHF) kazanılır | Ouyang vd. (2022) InstructGPT, NeurIPS | Büyük modeller kendiliğinden kullanıcının niyetine uymuyor (yanlış, toksik ya da yardımsız çıktılar). İnsan geri bildirimiyle ince ayar bunu düzeltiyor. | ✓ Doğrulandı |
| — (derste yok) | Ouyang vd. (2022) | İnsanlar 1,3 milyar parametreli InstructGPT'nin cevaplarını 175 milyarlık GPT-3'e tercih etti; model 100 kat küçük olmasına rağmen. | + Yeni |
| — (derste yok) | Kaplan vd. (2020); Hoffmann vd. (2022) Chinchilla | Modelin hatası; boyut, veri ve hesaplama gücüyle düzenli bir "güç yasası" izleyerek azalıyor. Chinchilla: model boyutu iki katına çıkınca eğitim verisi de iki katına çıkmalı. 70B'lik Chinchilla, 280B'lik Gopher'ı ve 175B'lik GPT-3'ü geçti. | + Yeni |
| GPT-4 bazı görevlerde insan seviyesine yakın | OpenAI (2023) GPT-4 Teknik Raporu | Simüle baro sınavında sınava girenlerin ilk %10'u seviyesinde puan. | ✓ Doğrulandı |

### B3.2 Bağlam penceresi ve örnekleme

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Uzun bağlamda "kaybolma" problemi; talimatı başa ve sona koymak (primacy/recency) | Liu vd. (2024) Lost in the Middle, TACL | Performans, ilgili bilgi girdinin **başında ya da sonundayken** en yüksek; ortadayken belirgin şekilde düşüyor. Uzun bağlam için tasarlanmış modellerde bile. | ✓ Birebir |
| Top-p (nucleus sampling) | Holtzman vd. (2020), ICLR | Top-p'yi öneren makale. Olasılık dağılımının güvenilmez "kuyruğunu" kesip çekirdekten örnekliyor. Aynı modelde bile çözümleme (decoding) stratejisi metin kalitesini çok değiştiriyor. | ✓ Doğrulandı |
| Bir kelime 1–2 token (Kısım A'da Türkçe için düzeltildi) | Petrov vd. (2023), NeurIPS | Aynı metin, dile göre **15 kata kadar** farklı sayıda token tutabiliyor. Kısım A'daki Türkçe ölçümünü destekliyor. | ≈ Nüans |

### B3.3 Halüsinasyon

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Model "bilmiyorum" demek yerine uydurur, çünkü eğitim onu cevap üretmeye teşvik eder | Kalai vd. (2025) | Eğitim ve değerlendirme, belirsizliği kabul etmek yerine tahmin etmeyi ödüllendiriyor. Halüsinasyon gizemli bir şey değil; doğal istatistiksel baskıyla oluşan bir "ikili sınıflandırma hatası". | ✓ Birebir |
| Modelin güveni (confidence) ile doğruluğu her zaman örtüşmez | Kadavath vd. (2022); GPT-4 Teknik Raporu | Büyük modeller doğru formatta sorulunca iyi kalibre oluyor. Ancak GPT-4'te ön eğitimli model iyi kalibreyken, sonraki eğitim (post-training) kalibrasyonu düşürüyor (ikincil kaynaklardan teyit). | ✓ Doğrulandı · ≈ Nüans |
| RAG halüsinasyonu azaltır | Lewis vd. (2020) RAG, NeurIPS | RAG modelleri, yalnızca kendi parametrelerine dayanan modele göre daha spesifik, çeşitli ve doğru metin üretiyor. | ✓ Doğrulandı |
| RAG'in sınırı (A2.12) | Dahl vd. (2024), JLA; Magesh vd. (2025), JELS | Genel LLM'ler belirli dava sorularında %58 (GPT-4) ile %88 (Llama 2) arasında halüsinasyon üretiyor. RAG kullanan hukuk araçlarında oran %17–33'e iniyor. | ✓ Doğrulandı · ≈ Nüans |
| Çıktıyı başka bir modelle veya sistemle çapraz kontrol et | Manakul vd. (2023) SelfCheckGPT; Dhuliawala vd. (2024) CoVe; Farquhar vd. (2024), Nature | Aynı soruya birkaç cevap alıp tutarlılığa bakmak halüsinasyonu yakalıyor. Modelin kendi doğrulama sorularını sorup cevaplaması (CoVe) halüsinasyonu azaltıyor. Anlam düzeyinde belirsizlik ölçümü (semantik entropi) uydurmaları tespit ediyor. | ✓ Doğrulandı |
| Halüsinasyon %100 engellenemez | Kalai vd. (2025); Huang vd. (2025) derleme | Halüsinasyonun istatistiksel kökenleri var. Derleme çalışmaları azaltma yöntemlerini sınıflandırıyor ama sıfırlayan bir yöntem bildirmiyor. | ✓ Doğrulandı |

### B3.4 Prompt teknikleri

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Few-shot örnekleri dengeli olmalı, yoksa model önyargı (bias) gösterir | Zhao vd. (2021), ICML; Lu vd. (2022), ACL | Örneklerin seçimi ve sırası sonucu ciddi şekilde değiştiriyor. Kalibrasyon doğruluğu %30'a kadar artırıyor; doğru sıralama %13 göreli iyileşme sağlıyor. | ✓ Doğrulandı |
| — (derste yok) | Min vd. (2022), EMNLP | Örneklerdeki doğru etiketler rastgele etiketlerle değiştirilse bile performans çok az düşüyor. Asıl önemli olan etiket kümesi, girdilerin dağılımı ve format. | + Yeni |
| Optimal örnek sayısı genellikle 3–5 | Agarwal vd. (2024) Many-Shot ICL, NeurIPS | Yüzlerce ya da binlerce örnek, few-shot'a göre büyük kazanç sağlayabiliyor; maliyet doğrusal artıyor. | ≈ Nüans |
| Chain-of-thought (CoT) akıl yürütme doğruluğunu artırır | Wei vd. (2022), NeurIPS | 540B'lik bir modele 8 CoT örneği vermek matematik problemlerinde (GSM8K) en iyi sonucu verdi; ince ayarlı GPT-3'ü bile geçti. | ✓ Doğrulandı |
| "Adım adım düşünelim" = Zero-shot CoT [K] | Kojima vd. (2022), NeurIPS | Tek bir şablon cümle, sıfır atışlı performansı aritmetik ve sembolik akıl yürütmede belirgin şekilde artırıyor. | ✓ Birebir |
| — CoT bugün | Meincke vd. (2025), Wharton | Akıl yürüten (reasoning) modellerde CoT'nin getirisi marjinal; buna karşılık token, maliyet ve süre artıyor. | ≈ Nüans |
| Self-consistency | Wang vd. (2023), ICLR | Aynı soruya birden çok akıl yürütme alıp çoğunluk cevabını seçmek: GSM8K +%17,9, SVAMP +%11, AQuA +%12,2. | ✓ Doğrulandı |
| ReAct (Reasoning + Acting) | Yao vd. (2023), ICLR | Yalnızca 1–2 örnekle ALFWorld'de +%34, WebShop'ta +%10 başarı. | ✓ Doğrulandı |
| Tree of Thoughts | Yao vd. (2023), NeurIPS | Game of 24 bulmacasında CoT'li GPT-4 görevlerin %4'ünü, Tree of Thoughts %74'ünü çözdü. | ✓ Doğrulandı |
| Prompt chaining [K] | Wu vd. (2022) AI Chains, CHI | 20 kişilik kullanıcı çalışmasında zincirleme; sonuç kalitesini, şeffaflığı, kontrol edilebilirliği ve iş birliği hissini artırdı. Dersteki "+%40 doğruluk" gibi sayılar bu makalede yok. | ✓ Doğrulandı |
| — (derste yok) | Zhou vd. (2023) Least-to-Most, ICLR | Zor problemi önce alt problemlere bölüp sırayla çözmek. Chaining'in akrabası; SCAN testinde 14 örnekle en az %99. | + Yeni |
| Meta-prompting: modele kendisi için en iyi promptu yazdırmak | Zhou vd. (2023) APE, ICLR; Yang vd. (2024) OPRO, ICLR; Suzgun & Kalai (2024) | Modelin yazdığı talimatlar 24 görevin 19'unda insanınkine eşit ya da daha iyi (APE). Optimize edilmiş promptlar insanınkini GSM8K'de %8, BBH'de %50'ye kadar geçti (OPRO). Not: Literatürde "meta-prompting" adı, bir "şef" modelin uzman kopyalarını yönettiği başka bir yönteme verilmiş (Suzgun & Kalai). | ✓ Doğrulandı · ≈ Nüans |
| Prompt ensembling | Arora vd. (2023) Ask Me Anything, ICLR | Birden fazla promptun cevaplarını oylamak ortalama %10,2 kazanç sağlıyor. 6B'lik bir model 20 görevin 15'inde 175B'lik GPT-3'e yetişti. | ✓ Doğrulandı |
| Constitutional AI (A2.17) | Bai vd. (2022), Anthropic | Zararlı çıktıları işaretleyen insan etiketi olmadan eğitim: model ilkelerle kendini eleştirip düzeltiyor, ardından yapay zeka geri bildirimiyle (RLAIF) pekiştiriliyor. Sonuç: zararsız ama kaçamak cevap vermeyen bir asistan. | ✓ Doğrulandı |
| Role prompting | Kong vd. (2024), NAACL; Zheng vd. (2024), EMNLP Findings | Rol yaptırmak ChatGPT'de akıl yürütme testlerinde doğruluğu yükseltti (AQuA %53,5'ten %63,8'e; Last Letter %23,8'den %84,2'ye). Buna karşılık 162 persona ve 2.410 bilgi sorusunda persona eklemek fayda sağlamadı. | ≈ Çelişkili |
| System prompt tüm konuşmada geçerli ve önceliklidir; instruction following | Wallace vd. (2024) Instruction Hierarchy; Zhou vd. (2023) IFEval | Modeller "sistem > kullanıcı > araç çıktısı" önceliğiyle eğitilince saldırılara karşı çok daha dayanıklı oluyor. Talimata uyum, doğrulanabilir 25 talimat türüyle ölçülüyor. | ✓ Doğrulandı |
| — (derste yok) | Sclar vd. (2024), ICLR | Prompt formatındaki küçük değişiklikler (boşluk, ayraç, büyük-küçük harf) doğrulukta **76 puana kadar** fark yaratabiliyor. | + Yeni |
| — (derste yok) | Schulhoff vd. (2024) The Prompt Report | 58 metin prompt tekniğini sınıflandıran sistematik derleme; ileri okuma için. | + Yeni |

---

## B4. Hafta 4 · Küçük dil modelleri ve alana özel yapay zeka (müfredat s. 22–33)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| SLM'lerde "textbook quality data" | Gunasekar vd. (2023) phi-1 | 1,3B parametreli phi-1: 6B token "ders kitabı kalitesinde" web verisi ve 1B token sentetik ders kitabıyla eğitildi (8 A100'de 4 gün). Kod testi HumanEval'da %50,6. | ✓ Doğrulandı |
| Phi-3-mini 3,8B, GPT-3.5 seviyesinde; small 7B, medium 14B | Abdin vd. (2024) | 3,3 trilyon token; Mixtral 8x7B ve GPT-3.5 ile yarışıyor (MMLU %69). Makalenin başlığı: "Telefonunda yerel çalışan" model. | ✓ Doğrulandı |
| Mistral 7B, Llama 2 13B'yi geçti | Jiang vd. (2023) | Değerlendirilen bütün benchmark'larda. Ayrıca akıl yürütme, matematik ve kodda Llama 1 34B'yi de geçti. | ✓ Doğrulandı |
| Mixtral 8x7B bir MoE modeli | Jiang vd. (2024) | Değerlendirilen bütün benchmark'larda Llama 2 70B ve GPT-3.5'i geçiyor ya da yakalıyor; 32K bağlam. | ✓ Doğrulandı |
| Gemma 2B ve 7B; "responsible AI" | Gemma Team (2024) | 2B ve 7B sürümleri var; benzer boyuttaki açık modelleri 18 görevin 11'inde geçiyor. Güvenlik değerlendirmesi kapsamlı, ama üreticinin kendi değerlendirmesi. | ✓ Doğrulandı · ≈ Nüans |
| — (derste yok) | Hinton vd. (2015) | Damıtma (distillation): büyük bir modelin ya da model topluluğunun bilgisini tek bir küçük modele aktarmak. SLM'lerin temel tekniklerinden. | + Yeni |
| Fine-tuning pahalıdır (GPU, zaman) | Hu vd. (2022) LoRA, ICLR; Dettmers vd. (2023) QLoRA, NeurIPS | LoRA eğitilen parametre sayısını 10.000 kat, GPU belleğini 3 kat azaltıyor ve kaliteden ödün vermiyor. QLoRA ile 65B'lik bir model tek bir 48 GB GPU'da ince ayarlanabiliyor. | ≈ Nüans |
| Sürekli güncellenen bilgi için RAG | Ovadia vd. (2024), EMNLP | Modele bilgi eklemede RAG, denetimsiz ince ayarı hem bilinen hem de tamamen yeni bilgide tutarlı biçimde geçiyor. | ✓ Doğrulandı |
| En iyi yaklaşım çoğu zaman hibrit | Balaguer vd. (2024), Microsoft | İnce ayar doğruluğu 6 puan artırdı; üstüne RAG 5 puan daha ekledi. Etkiler toplanıyor. | ✓ Doğrulandı |
| — (derste yok) | Gekhman vd. (2024), EMNLP | İnce ayarla yeni bilgi öğretmek zor: yeni bilgi içeren örnekler yavaş öğreniliyor ve öğrenildikçe modelin halüsinasyon eğilimi doğrusal olarak artıyor. | + Yeni |
| Catastrophic forgetting riski | Luo vd. (2025) | Sürekli ince ayarda 1B–7B modellerde genel olarak gözleniyor. | ✓ Doğrulandı |
| On-device AI | Liu vd. (2024) MobileLLM, ICML | Cihaz için optimize edilmiş milyar altı (125M ve 350M) modeller: derin ve ince mimari, paylaşılan embedding'ler, GQA. | ✓ Doğrulandı |
| 80-20 kuralı: basit ve sık işler SLM'e, karmaşık işler LLM'e | Belcak vd. (2025), NVIDIA | Ajan sistemlerindeki tekrarlı ve dar görevler için SLM'ler yeterince güçlü, daha uygun ve daha ekonomik; karma (heterojen) sistemler öneriliyor. | ✓ Doğrulandı |
| Uzmanlaşmış model genel modelden daha iyidir (hukuk örneğinde %20–30) | Nori vd. (2023) Medprompt; Li vd. (2023), EMNLP | Genel model GPT-4, yalnızca prompt teknikleriyle tıp sınavı MedQA'da uzman modellerin hata oranını %27 düşürdü ve ilk kez %90'ı geçti. Finansta da GPT-4, BloombergGPT'yi çoğu görevde geçti. | ≈ Çelişkili |
| Med-PaLM 2 ABD tıp sınavında %85+ | Singhal vd. (2025), Nature Medicine | MedQA'da %86,5. Ayrıca 1.066 soruda doktorlar, 9 değerlendirme ekseninin 8'inde Med-PaLM 2'nin cevaplarını doktor cevaplarına tercih etti. | ✓ Doğrulandı · + Yeni |
| BloombergGPT finansa özel (A2.18) | Wu vd. (2023) | 50B parametre; 363B token finans verisi ve 345B token genel veri. | ✓ Doğrulandı |
| Veri kalitesi nicelikten önemli | Zhou vd. (2023) LIMA, NeurIPS | Yalnızca 1.000 özenle seçilmiş örnekle ince ayar yapıldı. İnsanlar LIMA'nın cevaplarını vakaların %43'ünde GPT-4'ünkine eşit ya da daha iyi buldu. | ✓ Doğrulandı |
| Hukukta halüsinasyon riski çok yüksek; RAG gerekli | Dahl vd. (2024); Magesh vd. (2025) | Genel LLM'lerde %58–88, RAG kullanan hukuk araçlarında %17–33 halüsinasyon. | ✓ Doğrulandı |
| Mentor botları öğretmenin yerini almamalı; Sokratik sorularla yönlendirmeli | Bastani vd. (2025), PNAS | Bir lisedeki saha deneyinde GPT-4 desteği alıştırmalarda performansı artırdı, ama destek kaldırılınca öğrenciler daha kötü yaptı (beceri kaybı). Cevap vermek yerine öğretmenin hazırladığı ipuçlarını veren "korumalı" bir tutor bu zararı büyük ölçüde azalttı. | ✓ Doğrulandı · + Yeni |
| — (derste yok) | Brynjolfsson vd. (2025), QJE | 5.172 müşteri destek temsilcisinde yapay zeka yardımı, saatte çözülen sorun sayısını ortalama %15 artırdı. En çok deneyimsizler kazandı; en deneyimlilerde kalite hafifçe düştü. Müşteriler de daha kibar davrandı. | + Yeni |

---

## B5. Hafta 5 · Üretken yapay zeka (müfredat s. 33, Hafta 5 notu ve slaytı)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Ayırt edici model P(Y\|X) öğrenir; üretken model veri dağılımını öğrenir [K] | Goodfellow vd. (2014) GAN | Üretici G veri dağılımını yakalıyor; ayırt edici D, bir örneğin gerçek mi üretilmiş mi olduğunun olasılığını tahmin ediyor. | ✓ Doğrulandı |
| GAN'ın ideal dengesinde ayırt edici her örnek için 0,5 verir [K] | Goodfellow vd. (2014) | "D her yerde 1/2'ye eşit"; G, eğitim verisinin dağılımını tam olarak yakalıyor. | ✓ Birebir |
| Mod çöküşü ve kararsız eğitim; çözümlerden biri WGAN [K] | Arjovsky vd. (2017) WGAN | Öğrenme kararlılığını artırıyor ve mod çöküşü gibi sorunları gideriyor. | ✓ Doğrulandı |
| StyleGAN | Karras vd. (2019), CVPR | Poz ve kimlik gibi üst düzey özellikleri, çil ve saç gibi rastlantısal ayrıntılardan ayırıyor. | ✓ Doğrulandı |
| VAE'de yeniden parametrelendirme hilesi: rastgele örneklemeye rağmen geri yayılım [K] | Kingma & Welling (2014), ICLR | Varyasyonel alt sınırın yeniden parametrelendirilmesi, standart stokastik gradyan yöntemleriyle optimize edilebilen bir tahminci veriyor. | ✓ Birebir |
| DDPM (2020) | Ho vd. (2020), NeurIPS | CIFAR-10'da FID 3,17 ile en iyi sonuç. | ✓ Doğrulandı |
| Gizli (latent) difüzyon hesaplama maliyetini düşürür [K] | Rombach vd. (2022), CVPR | Difüzyon sıkıştırılmış gizli uzayda yapılınca hesaplama ihtiyacı belirgin şekilde azalıyor ve sonuçlar en iyi seviyede kalıyor. | ✓ Doğrulandı |
| DiT: U-Net yerine Transformer kullanan difüzyon | Peebles & Xie (2023), ICCV | Daha fazla hesaplama gücü, daha düşük FID demek. ImageNet 256'da FID 2,27. | ✓ Doğrulandı |
| Flow matching: gürültü ile veri arasında düz bir yol [K] | Lipman vd. (2023), ICLR; Liu vd. (2023) Rectified Flow, ICLR | Difüzyon yollarından daha verimli yollar; daha hızlı eğitim ve örnekleme. Rectified flow iki dağılım arasında düz yollarla taşıma yapıyor. | ✓ Doğrulandı |
| SD3 ve FLUX flow matching kullanır | Esser vd. (2024) SD3, ICML | Rectified flow Transformer. Metin ve görüntü için ayrı ağırlıklar ve aralarında iki yönlü bilgi akışı var; yazı ve tipografi iyileşiyor. (FLUX'un makalesi bu taramada yok.) | ✓ Doğrulandı |
| CFG (classifier-free guidance, w) | Ho & Salimans (2022) | Koşullu ve koşulsuz model birlikte eğitilip birleştiriliyor; böylece çeşitlilik ile kalite arasında denge kuruluyor. Makale bunu düşük temperature'a benzetiyor. | ✓ Doğrulandı |
| FID: ne kadar düşükse görüntü gerçeğe o kadar yakın | Heusel vd. (2017) | FID'i ilk kez tanıtan makale; üretilen görüntülerin gerçeklere benzerliğini Inception Score'dan daha iyi ölçüyor. | ✓ Doğrulandı |
| Top-p: %50 + %25 + %15 = %90 → 3 aday [K] | Holtzman vd. (2020) | Top-p, kümülatif olasılık eşiğine kadar olan "çekirdek" token'lardan örnekliyor. Dersteki hesap bu tanıma uyuyor. | ✓ Doğrulandı |
| Difüzyon dil modelleri (dLLM) | Nie vd. (2025) LLaDA, NeurIPS | 8B'lik difüzyon dil modeli LLaMA3 8B ile rekabet edebiliyor. | ✓ Doğrulandı |
| GPT-3'ün eğitimi: 1.287 MWh, 552 ton CO₂ eşdeğeri | Patterson vd. (2021) — **tam metin, PDF s. 7** | Makalede birebir: "Its estimated carbon emissions due to training are 552 tCO2e and its energy consumption is 1287 MWh." | ✓ Birebir |
| Veri merkezleri 2024'te ~415 TWh | IEA (2025) Energy and AI raporu | ~415 TWh, küresel elektriğin ~%1,5'i. Temel senaryoda 2030'da ~945 TWh. | ✓ Doğrulandı · + Yeni |
| — (derste yok) | Luccioni vd. (2024), FAccT | Çok amaçlı üretken modeller, çıkarımda göreve özel modellere göre kat kat (orders of magnitude) daha pahalı. | + Yeni |
| — (derste yok) | Patterson vd. (2021) | Seyrek (MoE) büyük modeller, yoğun modellere göre enerjinin onda birinden azını harcayabiliyor. Bulut veri merkezleri tipik merkezlere göre 1,4–2 kat verimli. | + Yeni |
| Önyargı: "CEO" isteminde beyaz orta yaşlı erkek | Luccioni vd. (2023) Stable Bias, NeurIPS | DALL-E 2 ve Stable Diffusion çıktıları ABD iş gücü demografisiyle uyumlu ve marjinal kimlikleri tutarlı biçimde az temsil ediyor. | ✓ Doğrulandı |
| Deepfake'leri insanlar ayırt edemiyor | Nightingale & Farid (2022), PNAS; Mai vd. (2023), PLOS ONE | Yapay zekanın ürettiği yüzler gerçeklerinden ayırt edilemiyor, üstelik **daha güvenilir** bulunuyor. Ses deepfake'lerini 529 kişi yalnızca %73 doğrulukla yakaladı. | ✓ Doğrulandı · + Yeni |
| Arup vakası: 25 milyon $ | Haber kaynakları (CFO Dive vb.) | Şubat 2024'te açıklandı: 200 milyon HK$, yaklaşık 25 milyon $. | ✓ Doğrulandı |
| Filigran ve SynthID | Dathathri vd. (2024), Nature; Kirchenbauer vd. (2023), ICML | SynthID-Text yalnızca örnekleme adımını değiştiriyor ve kaliteyi bozmuyor. Yaklaşık 20 milyon Gemini cevabında canlı olarak test edildi. | ✓ Doğrulandı · + Yeni |
| Anthropic 1,5 milyar $'lık uzlaşma | Hukuk ve haber kaynakları | Yaklaşık 482.460 kitap için kitap başına ~3.000 $. Yargıç Alsup modeli eğitmeyi "adil kullanım" saydı; korsan kopyalar ayrı tutuldu. | ✓ Doğrulandı |
| Getty v. Stability: model ağırlıkları eserin kopyasını içermez [K] | Birleşik Krallık Yüksek Mahkemesi kararı (4 Kasım 2025) | Ağırlıklar "ihlal eden kopya" sayılmadı. Çıktılarda filigran göründüğü için sınırlı bir marka ihlali bulundu. | ✓ Doğrulandı |
| Aynı konunun teknik tarafı | Carlini vd. (2023), USENIX Security; Somepalli vd. (2023), CVPR | Difüzyon modelleri bazı eğitim görüntülerini ezberleyip üretimde geri verebiliyor; binden fazla eğitim örneği çıkarıldı. Mahkeme kararı hukuki bir soruya cevap veriyor, bu makaleler teknik bir soruya. | ≈ Çelişkili |
| — (derste yok) | Shumailov vd. (2024), Nature | Model çöküşü: üretilmiş veriyle gelişigüzel eğitim, dağılımın "kuyruklarını" (nadir içerikleri) kalıcı olarak yok ediyor. | + Yeni |

---

## B6. Hafta 6 · Multimodal yapay zeka (Hafta 6 notu ve slaytı)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Multimodal öğrenmenin beş temel sorunu: temsil, çeviri, hizalama, füzyon, ortak öğrenme [K] | Baltrušaitis vd. (2019), IEEE TPAMI | Özette aynı liste var: "representation, translation, alignment, fusion, and co-learning". | ✓ Birebir |
| CLIP: 400 milyon görüntü-metin çifti; sıfır atışlı sınıflandırma [K] | Radford vd. (2021), ICML | 400 milyon (görüntü, metin) çifti. ImageNet'in 1,28 milyon eğitim örneğinin hiçbiri kullanılmadan ResNet-50'nin doğruluğu yakalandı. | ✓ Doğrulandı |
| ALIGN: 1,8 milyar gürültülü çift | Jia vd. (2021), ICML | Özette "bir milyardan fazla" filtresiz görüntü–alt metin çifti geçiyor. Veri setinin büyüklüğü gürültüyü telafi ediyor. | ✓ Doğrulandı |
| Karşıtlıklı (contrastive) öğrenme; N² − N negatif çift [K] | van den Oord vd. (2018) CPC; Chen vd. (2020) SimCLR, ICML | InfoNCE kaybı ve aynı gruptaki (batch) diğer örneklerin negatif olarak kullanılması. SimCLR'de %76,5 top-1 doğruluk. N² − N hesabı dersin kendi örneği. | ✓ Doğrulandı |
| Görüntü kodlayıcı yamalarla çalışır; çözünürlük arttıkça token sayısı artar (336/14 = 24 → 576 token) [K] | Dosovitskiy vd. (2021) ViT, ICLR | Saf bir Transformer, görüntü yamalarından oluşan diziye uygulanınca CNN'e gerek kalmıyor. Dersteki 576 hesabı aritmetik olarak doğru. | ✓ Doğrulandı |
| Adaptörlü LLM: görüntü kodlayıcının çıktısı LLM'in token uzayına çevrilir [K] | Alayrac vd. (2022) Flamingo; Li vd. (2023) BLIP-2; Liu vd. (2023) LLaVA | Önceden eğitilmiş görüntü ve dil modelleri birbirine "köprüleniyor". BLIP-2'de dondurulmuş kodlayıcı ile LLM arasında hafif bir Q-Former var; LLaVA görüntü kodlayıcıyı LLM'e bağlıyor. | ✓ Doğrulandı |
| Omni model: uçtan uca, düşük gecikme, ses tonunu korur [K] | OpenAI (2024) GPT-4o Sistem Kartı | Metin, görüntü ve ses aynı ağda uçtan uca işleniyor. Ses girdisine en az 232 ms, ortalama 320 ms'de cevap; insan konuşmasına yakın. | ✓ Doğrulandı |
| Konuşma tanıma | Radford vd. (2023) Whisper, ICML | 680.000 saatlik çok dilli, zayıf denetimli ses verisi; doğrulukta insana yaklaşıyor. | ✓ Doğrulandı · + Yeni |
| Kokteyl partisi problemi: konuşmacının yüzünü izleyerek sesini ayırmak | Ephrat vd. (2018), ACM TOG | Görüntü ve sesi birlikte kullanan model, yalnızca sese dayalı ayırmadan açıkça daha iyi. (Test 4'te soru olarak var.) | ✓ Doğrulandı |
| Görsel halüsinasyon; sayma ve uzamsal ilişkiler hâlâ zayıf [K] | Li vd. (2023) POPE, EMNLP | Büyük görsel-dil modelleri, görüntüde olmayan nesneleri ciddi oranda "uyduruyor". | ✓ Doğrulandı |
| Görsel istem enjeksiyonu [K] | Greshake vd. (2023), AISec | Dolaylı prompt enjeksiyonu; Bing'in GPT-4 tabanlı sohbetine karşı gerçek saldırılar gösterildi. | ✓ Doğrulandı |
| Görüntü-dil-eylem (VLA) modelleri: RT-2 (2023), π0 | Brohan vd. (2023), CoRL; Black vd. (2024) | RT-2 web'den öğrendiği bilgiyi robot kontrolüne aktarıyor (6.000 deneme; örneğin taşı doğaçlama çekiç olarak seçiyor). π0, bir görsel-dil modelinin üzerine flow matching ekliyor. | ✓ Doğrulandı |
| AB'de işyerinde ve okulda duygu tanıma yasağı, Şubat 2025 [K] | AB Yapay Zeka Yasası, Madde 5 (hukuk yorumları) | 2 Şubat 2025'ten beri yürürlükte; tıbbi ve güvenlik amaçlı istisnası var. | ✓ Doğrulandı |

---

## B7. Hafta 7 · Görsel üretken yapay zeka (Hafta 7 notu ve slaytı)

| Derste geçen | Makale | Makalede ne var | Sonuç |
|---|---|---|---|
| Metinden görüntü üreten modeller ve metin kodlayıcının rolü | Ramesh vd. (2021, 2022) DALL-E, DALL-E 2; Saharia vd. (2022) Imagen, NeurIPS | DALL-E 2, CLIP'in gizli temsillerini kullanıyor. Imagen'de metin kodlayıcıyı (T5) büyütmek, görüntü modelini büyütmekten çok daha fazla kalite ve metin uyumu kazandırıyor. | ✓ Doğrulandı · + Yeni |
| ControlNet yapıyı kontrol eder: kenar, derinlik, poz, eskiz (mimari eskizden bina) [K] | Zhang vd. (2023), ICCV | Kenar, derinlik, segmentasyon ve insan pozu koşullarıyla test edildi. "Sıfır konvolüsyonlar" sayesinde ince ayar modele zarar vermiyor. Hem küçük (<50 bin) hem büyük (>1 milyon) veriyle sağlam. | ✓ Doğrulandı |
| Görüntüden görüntüye (img2img) güç 0,3: kompozisyon korunur, doku ve stil değişir [K] | Meng vd. (2022) SDEdit, ICLR | Temel ödünleşim: kullanıcının girdisine sadakat ile gerçekçilik. Az gürültü eklemek girdiye sadakati korur. | ✓ Doğrulandı |
| LoRA ile karakter ya da stil öğretmek; rank 8'de 65.536 parametre | Hu vd. (2022) LoRA | Eğitilen parametre sayısı 10.000 kat azalıyor. Hesap doğru: 4096×8 + 8×4096 = 65.536. | ✓ Doğrulandı |
| Kişiselleştirme için az sayıda görsel yeter | Ruiz vd. (2023) DreamBooth, CVPR; Gal vd. (2023) Textual Inversion, ICLR | DreamBooth "birkaç görsel", Textual Inversion 3–5 görsel kullanıyor. Notlardaki "LoRA için 15–30 görsel" bir uygulama kuralı; makalede doğrulamadım. | ≈ Nüans |
| SDXL | Podell vd. (2024), ICLR | 3 kat büyük U-Net ve ikinci bir metin kodlayıcı. | ✓ Doğrulandı |
| Video üretimi: zamansal tutarlılık, kısa klipler (8–30 sn) [K] | Ho vd. (2022) Video Diffusion; Blattmann vd. (2023) SVD; Polyak vd. (2024) Movie Gen | Görüntü modeline zamansal katmanlar ekleniyor. Movie Gen 30B parametreli; 16 fps'de 16 saniyelik, 1080p ve senkron sesli video üretiyor. | ✓ Doğrulandı |
| Senkron ses 2025'te Veo 3 ile standart hale geldi (Hafta 5 notu) | Polyak vd. (2024) Movie Gen | Meta, senkron sesli video üretimini Ekim 2024'te göstermişti. Notlar "standart hale geldi" diyor; bu doğru, ama ilk örnek bu değil. | ≈ Nüans |
| İstem anatomisi: özne + stil + diğer katmanlar | Liu & Chilton (2022), CHI | 5.493 üretim ve 51 özne × 51 stil üzerinde yapılan deneylerden, özne ve stil anahtar kelimelerine dayalı tasarım ilkeleri çıkarıldı. | ✓ Doğrulandı |

---

## B8. Derste olmayan ama bilmeye değer 14 bulgu

1. **Hizalama boyuttan önemli olabilir.** İnsanlar 1,3 milyar parametreli InstructGPT'nin cevaplarını 175 milyarlık GPT-3'e tercih etti (Ouyang vd., 2022).
2. **Veri de model kadar önemli.** Chinchilla kuralı: model iki katına çıkınca veri de iki katına çıkmalı. 70B'lik Chinchilla 280B'lik Gopher'ı geçti (Hoffmann vd., 2022).
3. **Prompt formatı tek başına 76 puan fark yaratabilir.** Promptu değerlendirirken birkaç farklı formatla dene (Sclar vd., 2024).
4. **Few-shot örneklerde etiketten çok format önemli** (Min vd., 2022).
5. **Fine-tuning yeni bilgi öğretmek için iyi bir yol değil.** Yeni bilgi yavaş öğreniliyor ve halüsinasyonu artırıyor. Bilgi için RAG, davranış ve format için ince ayar (Gekhman vd., 2024; Ovadia vd., 2024).
6. **İyi prompt, uzman modeli geçebilir.** Medprompt ile GPT-4, tıp sınavında uzman modellerin hatasını %27 azalttı (Nori vd., 2023).
7. **Yapay zekayla ödev çözmek öğrenmeyi azaltabilir.** Cevap yerine ipucu veren bir tutor bu zararı azaltıyor (Bastani vd., 2025, PNAS). Ders çalışırken "cevabı söyleme, ipucu ver" de.
8. **Yapay zeka en çok deneyimsiz çalışana yarıyor.** Ortalama verim %15 arttı; uzmanlarda kalite hafifçe düştü (Brynjolfsson vd., 2025).
9. **Model çöküşü.** İnternet yapay zeka metniyle doldukça, bu verilerle eğitilen modeller nadir içeriği unutuyor (Shumailov vd., 2024, Nature).
10. **Yapay zeka yüzleri gerçeklerinden daha güvenilir bulunuyor.** İnsanlar ses deepfake'lerini yalnızca %73 oranında yakalıyor (Nightingale & Farid, 2022; Mai vd., 2023).
11. **Difüzyon modelleri bazı eğitim görüntülerini ezberleyebilir** (Carlini vd., 2023). Telif tartışmasının teknik tarafı bu.
12. **Halüsinasyon ölçülebilir.** Aynı soruya birkaç cevap alıp anlamlarının ne kadar dağıldığına bakmak (semantik entropi) uydurmaları yakalıyor (Farquhar vd., 2024, Nature).
13. **Metinden görüntü üretiminde metin kodlayıcı kritik.** Metin kodlayıcıyı büyütmek, görüntü modelini büyütmekten daha etkili (Saharia vd., 2022).
14. **Seyrek (MoE) modeller enerji tasarrufu sağlar.** Yoğun modellere göre enerjinin onda birinden azını harcayabilirler (Patterson vd., 2021). Mixtral'ın neden önemli olduğu buradan da anlaşılıyor.

---

## B9. Literatürün çelişkili olduğu yerler

- **Rol vermek işe yarıyor mu?** Akıl yürütme testlerinde rol yaptırmak doğruluğu artırdı (Kong vd., 2024). Bilgi sorularında persona eklemek fayda sağlamadı (Zheng vd., 2024).
  - **Pratik sonuç:** Akıl yürütme işlerinde rol vermeyi dene. Bilgi sorularında doğruluğu rol değil, kaynak ve kontrol adımı artırır.
- **"Adım adım düşün" hâlâ gerekli mi?** 2022 çalışmaları büyük kazançlar gösterdi (Wei vd.; Kojima vd.). 2025'te akıl yürüten modellerde kazanç marjinal (Meincke vd.).
  - **Sonuç:** Cevap modele ve tarihe bağlı.
- **Uzman model mi, genel model mi?** Med-PaLM 2 ve BloombergGPT uzmanlaşmanın değerini gösteriyor. Medprompt ve Li vd. (2023) ise iyi kullanılan genel modelin uzmanı geçebildiğini gösteriyor.
  - **Sonuç:** "Her zaman uzman model" demek yanlış; dersteki 80-20 karma yaklaşımı daha güvenli.
- **RAG mı, fine-tuning mi?** Bilgi eklemede RAG daha iyi (Ovadia vd.). İkisi birlikte kullanılınca etkileri toplanıyor (Balaguer vd.).
  - **Sonuç:** Dersteki "çoğu zaman hibrit" yargısı destekleniyor.
- **Model ağırlıkları eserin kopyasını içerir mi?** Getty davasında İngiliz mahkemesi "hayır" dedi. Carlini vd. (2023) ise bazı eğitim görüntülerinin modelden geri çıkarılabildiğini gösterdi.
  - **Sonuç:** Hukuki ve teknik cevap ayrı sorulara veriliyor.

---

## B10. Doğrulayamadıklarım

- **VAE'nin bulanık çıktı vermesi [K]:** Bilinen bir özellik, ama taranan makalelerin özetlerinde geçmiyor.
- **Tamamlayıcılık ve fazlalık terimleri [K]:** Baltrušaitis vd.'nin tam metninde olabilir; özette yok.
- **Uygulama kuralları:** "Tek değişken kuralı", "seed sabitse aynı görsel", "orbit = ürünün etrafında dönme", LoRA için 15–30 görsel, FLUX.2 lisansı, C2PA. Bunlar makale konusu değil, ürün ve uygulama bilgisi.
- **Bilgisayar kullanan ajanlar (computer use):** Bu taramada makalesine bakmadım.
- **Deep Blue ve AlphaGo:** Makalelerinin özetleri veri tabanında yok. Yalnızca künye, atıf sayısı ve haber kaynaklarıyla doğrulandı.

---

## B11. En çok atıf alan 10 makale (taranan kaynaklar arasında)

1. Vaswani vd. (2017). *Attention Is All You Need* — 202.845 atıf
2. Devlin vd. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding* — 125.626 atıf
3. Hochreiter vd. (1997). *Long Short-Term Memory* — 113.935 atıf
4. Dosovitskiy vd. (2020). *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale* — 74.518 atıf
5. Brown vd. (2020). *Language Models are Few-Shot Learners* — 66.586 atıf
6. Radford vd. (2021). *Learning Transferable Visual Models From Natural Language Supervision* — 60.167 atıf
7. Ho vd. (2020). *Denoising Diffusion Probabilistic Models* — 37.829 atıf
8. Mikolov vd. (2013). *Distributed Representations of Words and Phrases and their Compositionality* — 36.747 atıf
9. Mikolov vd. (2013). *Efficient Estimation of Word Representations in Vector Space* — 36.167 atıf
10. Bahdanau vd. (2014). *Neural Machine Translation by Jointly Learning to Align and Translate* — 30.838 atıf

Atıf sayısı bir makalenin ne kadar **etkili** olduğunu gösterir, ne kadar **doğru** olduğunu değil.

---

## B12. Yöntem: bu tarama nasıl yapıldı?

1. **Kaynak seçimi:** Her haftanın konularındaki temel makaleler (ilk ve en çok atıf alan çalışmalar) ile konuyu güncelleyen 2023–2025 çalışmaları seçildi.
2. **Toplu indirme:** 124 makalenin başlığı, yazarları ve özeti arXiv'in açık veri servisinden **tek istekte** indirildi. Gelen başlıklar beklenen başlıklarla otomatik karşılaştırıldı: 124/124 eşleşti, yanlış makale yok.
3. **Yayın yeri ve atıf:** 17 dergi makalesi DOI ile eklendi. Toplam 141 kaydın yayın yeri ve atıf sayısı Semantic Scholar'dan alındı; 139'u bulundu.
4. **Okuma:** Özetlerden sayı ve bulgu içeren cümleler bir betikle çıkarıldı ve okundu. Gerekli olanlarda tam özet okundu. Bir makalenin tam metni de okundu: Patterson vd. (2021), PDF s. 7.
5. **Makale dışı kaynaklar:** Haber, mahkeme kararı ve rapor kaynakları (IEA, Anthropic davası, Arup, Getty, AB yasası) için web araması yapıldı.
6. **Karşılaştırma:** Her ders bilgisi, ilgili makalenin özetindeki iddiayla karşılaştırıldı.

**Sınırlar:**
- Çoğu makalede yalnızca özet okundu. Özetteki iddia makalenin kendi iddiasıdır, bağımsız bir tekrar değildir.
- Sayıların çoğu makalelerin kendi deney koşullarına aittir; başka bir model ya da görevde aynı sonuç çıkmayabilir.
- Yayın yılları yayın yerine göre verildi; arXiv'deki ilk sürümün yılı farklı olabilir.

---

## B13. Kaynakça (atıf sayıları: Semantic Scholar, 14 Kasım 2026)

### Hafta 1 · Yapay zekaya giriş

- D. Silver, A. Huang, Chris J. Maddison vd. (2016). *Mastering the game of Go with deep neural networks and tree search*. Nature. [doi:10.1038/nature16961](https://doi.org/10.1038/nature16961) · 19.669 atıf
- Murray Campbell, A. Hoane, F. Hsu (2002). *Deep Blue*. arXiv ön baskı. [doi:10.1016/S0004-3702(01)00129-1](https://doi.org/10.1016/S0004-3702(01)00129-1) · 12 atıf
- A. Turing (1950). *Computing Machinery and Intelligence*. The Philosophy of Artificial Intelligence. [doi:10.1093/mind/LIX.236.433](https://doi.org/10.1093/mind/LIX.236.433) · 12.436 atıf
- John McCarthy, M. Minsky, N. Rochester vd. (2006). *A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence, August 31, 1955*. The AI Magazine. [doi:10.1609/aimag.v27i4.1904](https://doi.org/10.1609/aimag.v27i4.1904) · 2.062 atıf

### Hafta 2 · Temel kavramlar

- Ashish Vaswani, Noam Shazeer, Niki Parmar vd. (2017). *Attention Is All You Need*. Neural Information Processing Systems. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · 202.845 atıf
- Dzmitry Bahdanau, Kyunghyun Cho, Yoshua Bengio (2014). *Neural Machine Translation by Jointly Learning to Align and Translate*. International Conference on Learning Representations. [arXiv:1409.0473](https://arxiv.org/abs/1409.0473) · 30.838 atıf
- Rico Sennrich, Barry Haddow, Alexandra Birch (2015). *Neural Machine Translation of Rare Words with Subword Units*. Annual Meeting of the Association for Computational Linguistics. [arXiv:1508.07909](https://arxiv.org/abs/1508.07909) · 9.297 atıf
- Yonghui Wu, Mike Schuster, Zhifeng Chen vd. (2016). *Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation*. arXiv ön baskı. [arXiv:1609.08144](https://arxiv.org/abs/1609.08144) · 7.503 atıf
- Taku Kudo, John Richardson (2018). *SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing*. Conference on Empirical Methods in Natural Language Processing. [arXiv:1808.06226](https://arxiv.org/abs/1808.06226) · 4.479 atıf
- Tomas Mikolov, Kai Chen, Greg Corrado vd. (2013). *Efficient Estimation of Word Representations in Vector Space*. International Conference on Learning Representations. [arXiv:1301.3781](https://arxiv.org/abs/1301.3781) · 36.167 atıf
- Tomas Mikolov, Ilya Sutskever, Kai Chen vd. (2013). *Distributed Representations of Words and Phrases and their Compositionality*. Neural Information Processing Systems. [arXiv:1310.4546](https://arxiv.org/abs/1310.4546) · 36.747 atıf
- Razvan Pascanu, Tomas Mikolov, Yoshua Bengio (2012). *On the difficulty of training Recurrent Neural Networks*. International Conference on Machine Learning. [arXiv:1211.5063](https://arxiv.org/abs/1211.5063) · 6.276 atıf
- Matthew E. Peters, Mark Neumann, Mohit Iyyer vd. (2018). *Deep contextualized word representations*. North American Chapter of the Association for Computational Linguistics. [arXiv:1802.05365](https://arxiv.org/abs/1802.05365) · 12.485 atıf
- Jacob Devlin, Ming-Wei Chang, Kenton Lee vd. (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*. North American Chapter of the Association for Computational Linguistics. [arXiv:1810.04805](https://arxiv.org/abs/1810.04805) · 125.626 atıf
- S. Hochreiter, J. Schmidhuber (1997). *Long Short-Term Memory*. Neural Computation. [doi:10.1162/neco.1997.9.8.1735](https://doi.org/10.1162/neco.1997.9.8.1735) · 113.935 atıf

### Hafta 3 · LLM ve prompt engineering

- Tom B. Brown, Benjamin Mann, Nick Ryder vd. (2020). *Language Models are Few-Shot Learners*. Neural Information Processing Systems. [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · 66.586 atıf
- Colin Raffel, Noam Shazeer, Adam Roberts vd. (2019). *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer*. Journal of machine learning research. [arXiv:1910.10683](https://arxiv.org/abs/1910.10683) · 28.411 atıf
- Long Ouyang, Jeff Wu, Xu Jiang vd. (2022). *Training language models to follow instructions with human feedback*. Neural Information Processing Systems. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · 25.963 atıf
- Jared Kaplan, Sam McCandlish, Tom Henighan vd. (2020). *Scaling Laws for Neural Language Models*. arXiv ön baskı. [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · 9.648 atıf
- Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch vd. (2022). *Training Compute-Optimal Large Language Models*. Advances in Neural Information Processing Systems 35. [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · 4.064 atıf
- Ari Holtzman, Jan Buys, Li Du vd. (2019). *The Curious Case of Neural Text Degeneration*. International Conference on Learning Representations. [arXiv:1904.09751](https://arxiv.org/abs/1904.09751) · 4.783 atıf
- Nelson F. Liu, Kevin Lin, John Hewitt vd. (2023). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics. [arXiv:2307.03172](https://arxiv.org/abs/2307.03172) · 6.009 atıf
- Jason Wei, Xuezhi Wang, Dale Schuurmans vd. (2022). *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*. Neural Information Processing Systems. [arXiv:2201.11903](https://arxiv.org/abs/2201.11903) · 23.911 atıf
- Takeshi Kojima, Shixiang Shane Gu, Machel Reid vd. (2022). *Large Language Models are Zero-Shot Reasoners*. Neural Information Processing Systems. [arXiv:2205.11916](https://arxiv.org/abs/2205.11916) · 8.520 atıf
- Xuezhi Wang, Jason Wei, Dale Schuurmans vd. (2022). *Self-Consistency Improves Chain of Thought Reasoning in Language Models*. International Conference on Learning Representations. [arXiv:2203.11171](https://arxiv.org/abs/2203.11171) · 8.273 atıf
- Shunyu Yao, Jeffrey Zhao, Dian Yu vd. (2022). *ReAct: Synergizing Reasoning and Acting in Language Models*. International Conference on Learning Representations. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) · 13.877 atıf
- Shunyu Yao, Dian Yu, Jeffrey Zhao vd. (2023). *Tree of Thoughts: Deliberate Problem Solving with Large Language Models*. Neural Information Processing Systems. [arXiv:2305.10601](https://arxiv.org/abs/2305.10601) · 5.370 atıf
- Denny Zhou, Nathanael Schärli, Le Hou vd. (2022). *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models*. International Conference on Learning Representations. [arXiv:2205.10625](https://arxiv.org/abs/2205.10625) · 2.036 atıf
- Tongshuang Wu, Michael Terry, Carrie J. Cai (2021). *AI Chains: Transparent and Controllable Human-AI Interaction by Chaining Large Language Model Prompts*. International Conference on Human Factors in Computing Systems. [arXiv:2110.01691](https://arxiv.org/abs/2110.01691) · 763 atıf
- Yuntao Bai, Saurav Kadavath, Sandipan Kundu vd. (2022). *Constitutional AI: Harmlessness from AI Feedback*. arXiv ön baskı. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073) · 4.018 atıf
- Mirac Suzgun, Adam Tauman Kalai (2024). *Meta-Prompting: Enhancing Language Models with Task-Agnostic Scaffolding*. arXiv ön baskı. [arXiv:2401.12954](https://arxiv.org/abs/2401.12954) · 161 atıf
- Yongchao Zhou, Andrei Ioan Muresanu, Ziwen Han vd. (2022). *Large Language Models Are Human-Level Prompt Engineers*. International Conference on Learning Representations. [arXiv:2211.01910](https://arxiv.org/abs/2211.01910) · 1.723 atıf
- Chengrun Yang, Xuezhi Wang, Yifeng Lu vd. (2023). *Large Language Models as Optimizers*. International Conference on Learning Representations. [arXiv:2309.03409](https://arxiv.org/abs/2309.03409) · 1.318 atıf
- Simran Arora, Avanika Narayan, Mayee F. Chen vd. (2022). *Ask Me Anything: A simple strategy for prompting language models*. International Conference on Learning Representations. [arXiv:2210.02441](https://arxiv.org/abs/2210.02441) · 288 atıf
- Aobo Kong, Shiwan Zhao, Hao Chen vd. (2023). *Better Zero-Shot Reasoning with Role-Play Prompting*. North American Chapter of the Association for Computational Linguistics. [arXiv:2308.07702](https://arxiv.org/abs/2308.07702) · 511 atıf
- Mingqian Zheng, Jiaxin Pei, Lajanugen Logeswaran vd. (2023). *When "A Helpful Assistant" Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models*. arXiv ön baskı. [arXiv:2311.10054](https://arxiv.org/abs/2311.10054) · 91 atıf
- Sewon Min, Kalpesh Krishna, Xinxi Lyu vd. (2023). *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2305.14251](https://arxiv.org/abs/2305.14251) · 1.992 atıf
- Lei Huang, Weijiang Yu, Weitao Ma vd. (2023). *A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions*. ACM Trans. Inf. Syst.. [arXiv:2311.05232](https://arxiv.org/abs/2311.05232) · 4.288 atıf
- Ziwei Ji, Nayeon Lee, Rita Frieske vd. (2022). *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys. [arXiv:2202.03629](https://arxiv.org/abs/2202.03629) · 6.803 atıf
- Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala vd. (2025). *Why Language Models Hallucinate*. arXiv ön baskı. [arXiv:2509.04664](https://arxiv.org/abs/2509.04664) · 398 atıf
- Patrick Lewis, Ethan Perez, Aleksandra Piktus vd. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Neural Information Processing Systems. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401) · 21.066 atıf
- Jeffrey Zhou, Tianjian Lu, Swaroop Mishra vd. (2023). *Instruction-Following Evaluation for Large Language Models*. arXiv ön baskı. [arXiv:2311.07911](https://arxiv.org/abs/2311.07911) · 1.381 atıf
- Eric Wallace, Kai Xiao, Reimar Leike vd. (2024). *The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*. arXiv ön baskı. [arXiv:2404.13208](https://arxiv.org/abs/2404.13208) · 670 atıf
- Saurav Kadavath, Tom Conerly, Amanda Askell vd. (2022). *Language Models (Mostly) Know What They Know*. arXiv ön baskı. [arXiv:2207.05221](https://arxiv.org/abs/2207.05221) · 2.345 atıf
- Shehzaad Dhuliawala, Mojtaba Komeili, Jing Xu vd. (2023). *Chain-of-Verification Reduces Hallucination in Large Language Models*. Annual Meeting of the Association for Computational Linguistics. [arXiv:2309.11495](https://arxiv.org/abs/2309.11495) · 678 atıf
- Potsawee Manakul, Adian Liusie, Mark J. F. Gales (2023). *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2303.08896](https://arxiv.org/abs/2303.08896) · 1.428 atıf
- Lorenz Kuhn, Yarin Gal, Sebastian Farquhar (2023). *Semantic Uncertainty: Linguistic Invariances for Uncertainty Estimation in Natural Language Generation*. International Conference on Learning Representations. [arXiv:2302.09664](https://arxiv.org/abs/2302.09664) · 1.073 atıf
- Sander Schulhoff, Michael Ilie, Nishant Balepur vd. (2024). *The Prompt Report: A Systematic Survey of Prompt Engineering Techniques*. arXiv ön baskı. [arXiv:2406.06608](https://arxiv.org/abs/2406.06608) · 277 atıf
- Melanie Sclar, Yejin Choi, Yulia Tsvetkov vd. (2023). *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting*. International Conference on Learning Representations. [arXiv:2310.11324](https://arxiv.org/abs/2310.11324) · 1.217 atıf
- Yunfan Gao, Yun Xiong, Xinyu Gao vd. (2023). *Retrieval-Augmented Generation for Large Language Models: A Survey*. arXiv ön baskı. [arXiv:2312.10997](https://arxiv.org/abs/2312.10997) · 4.508 atıf
- Rishabh Agarwal, Avi Singh, Lei M. Zhang vd. (2024). *Many-Shot In-Context Learning*. Neural Information Processing Systems. [arXiv:2404.11018](https://arxiv.org/abs/2404.11018) · 287 atıf
- Tony Z. Zhao, Eric Wallace, Shi Feng vd. (2021). *Calibrate Before Use: Improving Few-Shot Performance of Language Models*. International Conference on Machine Learning. [arXiv:2102.09690](https://arxiv.org/abs/2102.09690) · 2.221 atıf
- Yao Lu, Max Bartolo, Alastair Moore vd. (2021). *Fantastically Ordered Prompts and Where to Find Them: Overcoming Few-Shot Prompt Order Sensitivity*. Annual Meeting of the Association for Computational Linguistics. [arXiv:2104.08786](https://arxiv.org/abs/2104.08786) · 1.798 atıf
- Sewon Min, Xinxi Lyu, Ari Holtzman vd. (2022). *Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2202.12837](https://arxiv.org/abs/2202.12837) · 2.344 atıf
- Lennart Meincke, Ethan Mollick, Lilach Mollick vd. (2025). *Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting*. arXiv ön baskı. [arXiv:2506.07142](https://arxiv.org/abs/2506.07142) · 24 atıf
-  OpenAI, Josh Achiam, Steven Adler vd. (2023). *GPT-4 Technical Report*. arXiv ön baskı. [arXiv:2303.08774](https://arxiv.org/abs/2303.08774) · 28.445 atıf
- Aleksandar Petrov, Emanuele La Malfa, Philip H. S. Torr vd. (2023). *Language Model Tokenizers Introduce Unfairness Between Languages*. Neural Information Processing Systems. [arXiv:2305.15425](https://arxiv.org/abs/2305.15425) · 343 atıf
- Sebastian Farquhar, Jannik Kossen, Lorenz Kuhn vd. (2024). *Detecting hallucinations in large language models using semantic entropy*. Nature. [doi:10.1038/s41586-024-07421-0](https://doi.org/10.1038/s41586-024-07421-0) · 2.051 atıf
- Nelson F. Liu, Kevin Lin, John Hewitt vd. (2023). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics. [doi:10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638) · 6.009 atıf

### Hafta 4 · SLM ve alana özel yapay zeka

- Suriya Gunasekar, Yi Zhang, Jyoti Aneja vd. (2023). *Textbooks Are All You Need*. arXiv ön baskı. [arXiv:2306.11644](https://arxiv.org/abs/2306.11644) · 695 atıf
- Marah Abdin, Jyoti Aneja, Hany Awadalla vd. (2024). *Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone*. arXiv ön baskı. [arXiv:2404.14219](https://arxiv.org/abs/2404.14219) · 2.665 atıf
- Albert Q. Jiang, Alexandre Sablayrolles, Arthur Mensch vd. (2023). *Mistral 7B*. arXiv ön baskı. [arXiv:2310.06825](https://arxiv.org/abs/2310.06825) · 4.197 atıf
- Albert Q. Jiang, Alexandre Sablayrolles, Antoine Roux vd. (2024). *Mixtral of Experts*. arXiv ön baskı. [arXiv:2401.04088](https://arxiv.org/abs/2401.04088) · 2.295 atıf
-  Gemma Team, Thomas Mesnard, Cassidy Hardin vd. (2024). *Gemma: Open Models Based on Gemini Research and Technology*. arXiv ön baskı. [arXiv:2403.08295](https://arxiv.org/abs/2403.08295) · 1.342 atıf
- Geoffrey Hinton, Oriol Vinyals, Jeff Dean (2015). *Distilling the Knowledge in a Neural Network*. arXiv ön baskı. [arXiv:1503.02531](https://arxiv.org/abs/1503.02531) · 27.786 atıf
- Edward J. Hu, Yelong Shen, Phillip Wallis vd. (2021). *LoRA: Low-Rank Adaptation of Large Language Models*. International Conference on Learning Representations. [arXiv:2106.09685](https://arxiv.org/abs/2106.09685) · 25.809 atıf
- Tim Dettmers, Artidoro Pagnoni, Ari Holtzman vd. (2023). *QLoRA: Efficient Finetuning of Quantized LLMs*. Neural Information Processing Systems. [arXiv:2305.14314](https://arxiv.org/abs/2305.14314) · 6.400 atıf
- Oded Ovadia, Menachem Brief, Moshik Mishaeli vd. (2023). *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2312.05934](https://arxiv.org/abs/2312.05934) · 339 atıf
- Angels Balaguer, Vinamra Benara, Renato Luiz de Freitas Cunha vd. (2024). *RAG vs Fine-tuning: Pipelines, Tradeoffs, and a Case Study on Agriculture*. arXiv ön baskı. [arXiv:2401.08406](https://arxiv.org/abs/2401.08406) · 180 atıf
- Yun Luo, Zhen Yang, Fandong Meng vd. (2023). *An Empirical Study of Catastrophic Forgetting in Large Language Models During Continual Fine-tuning*. IEEE Transactions on Audio, Speech, and Language Processing. [arXiv:2308.08747](https://arxiv.org/abs/2308.08747) · 913 atıf
- Zorik Gekhman, Gal Yona, Roee Aharoni vd. (2024). *Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2405.05904](https://arxiv.org/abs/2405.05904) · 358 atıf
- Harsha Nori, Yin Tat Lee, Sheng Zhang vd. (2023). *Can Generalist Foundation Models Outcompete Special-Purpose Tuning? Case Study in Medicine*. arXiv ön baskı. [arXiv:2311.16452](https://arxiv.org/abs/2311.16452) · 602 atıf
- Peter Belcak, Greg Heinrich, Shizhe Diao vd. (2025). *Small Language Models are the Future of Agentic AI*. arXiv ön baskı. [arXiv:2506.02153](https://arxiv.org/abs/2506.02153) · 450 atıf
- Zechun Liu, Changsheng Zhao, Forrest Iandola vd. (2024). *MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases*. International Conference on Machine Learning. [arXiv:2402.14905](https://arxiv.org/abs/2402.14905) · 369 atıf
- Chunting Zhou, Pengfei Liu, Puxin Xu vd. (2023). *LIMA: Less Is More for Alignment*. Neural Information Processing Systems. [arXiv:2305.11206](https://arxiv.org/abs/2305.11206) · 1.572 atıf
- Shijie Wu, Ozan Irsoy, Steven Lu vd. (2023). *BloombergGPT: A Large Language Model for Finance*. arXiv ön baskı. [arXiv:2303.17564](https://arxiv.org/abs/2303.17564) · 1.613 atıf
- Xianzhi Li, Samuel Chan, Xiaodan Zhu vd. (2023). *Are ChatGPT and GPT-4 General-Purpose Solvers for Financial Text Analytics? A Study on Several Typical Tasks*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2305.05862](https://arxiv.org/abs/2305.05862) · 136 atıf
- Karan Singhal, Tao Tu, Juraj Gottweis vd. (2023). *Towards Expert-Level Medical Question Answering with Large Language Models*. arXiv ön baskı. [arXiv:2305.09617](https://arxiv.org/abs/2305.09617) · 842 atıf
- Varun Magesh, Faiz Surani, Matthew Dahl vd. (2024). *Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools*. Journal of Empirical Legal Studies. [arXiv:2405.20362](https://arxiv.org/abs/2405.20362) · 483 atıf
- Matthew Dahl, Varun Magesh, Mirac Suzgun vd. (2024). *Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models*. Journal of Legal Analysis. [arXiv:2401.01301](https://arxiv.org/abs/2401.01301) · 434 atıf
- Erik Brynjolfsson, Danielle Li, Lindsey Raymond (2023). *Generative AI at Work*. Social Science Research Network. [arXiv:2304.11771](https://arxiv.org/abs/2304.11771) · 1.955 atıf
- Hamsa Bastani, Osbert Bastani, Alp Sungu vd. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. Proceedings of the National Academy of Sciences of the United States of America. [doi:10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122) · 466 atıf
- Erik Brynjolfsson, Danielle Li, Lindsey Raymond (2023). *Generative AI at Work*. Social Science Research Network. [doi:10.1093/qje/qjae044](https://doi.org/10.1093/qje/qjae044) · 1.955 atıf
- Legal RAG hallucination (JELS). [doi:10.1111/jels.12413](https://doi.org/10.1111/jels.12413) · Semantic Scholar'da bulunamadı
- Karan Singhal, Tao Tu, Juraj Gottweis vd. (2025). *Toward expert-level medical question answering with large language models*. Nature Medicine. [doi:10.1038/s41591-024-03423-7](https://doi.org/10.1038/s41591-024-03423-7) · 1.396 atıf
- K. Singhal, Shekoofeh Azizi, Tao Tu vd. (2022). *Large language models encode clinical knowledge*. Nature. [doi:10.1038/s41586-023-06291-2](https://doi.org/10.1038/s41586-023-06291-2) · 5.874 atıf
- Matthew Dahl, Varun Magesh, M. Suzgun vd. (2024). *Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models*. Journal of Legal Analysis. [doi:10.1093/jla/laae003](https://doi.org/10.1093/jla/laae003) · 434 atıf

### Hafta 5 · Üretken yapay zeka

- Ian J. Goodfellow, Jean Pouget-Abadie, Mehdi Mirza vd. (2014). *Generative Adversarial Networks*. arXiv ön baskı. [arXiv:1406.2661](https://arxiv.org/abs/1406.2661) · — atıf
- Diederik P Kingma, Max Welling (2013). *Auto-Encoding Variational Bayes*. International Conference on Learning Representations. [arXiv:1312.6114](https://arxiv.org/abs/1312.6114) · 19.056 atıf
- Jonathan Ho, Ajay Jain, Pieter Abbeel (2020). *Denoising Diffusion Probabilistic Models*. Neural Information Processing Systems. [arXiv:2006.11239](https://arxiv.org/abs/2006.11239) · 37.829 atıf
- Robin Rombach, Andreas Blattmann, Dominik Lorenz vd. (2021). *High-Resolution Image Synthesis with Latent Diffusion Models*. Computer Vision and Pattern Recognition. [arXiv:2112.10752](https://arxiv.org/abs/2112.10752) · 29.082 atıf
- William Peebles, Saining Xie (2022). *Scalable Diffusion Models with Transformers*. IEEE International Conference on Computer Vision. [arXiv:2212.09748](https://arxiv.org/abs/2212.09748) · 8.166 atıf
- Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu vd. (2022). *Flow Matching for Generative Modeling*. International Conference on Learning Representations. [arXiv:2210.02747](https://arxiv.org/abs/2210.02747) · 7.709 atıf
- Xingchao Liu, Chengyue Gong, Qiang Liu (2022). *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*. International Conference on Learning Representations. [arXiv:2209.03003](https://arxiv.org/abs/2209.03003) · 4.732 atıf
- Patrick Esser, Sumith Kulal, Andreas Blattmann vd. (2024). *Scaling Rectified Flow Transformers for High-Resolution Image Synthesis*. International Conference on Machine Learning. [arXiv:2403.03206](https://arxiv.org/abs/2403.03206) · 5.291 atıf
- Jonathan Ho, Tim Salimans (2022). *Classifier-Free Diffusion Guidance*. arXiv ön baskı. [arXiv:2207.12598](https://arxiv.org/abs/2207.12598) · 7.798 atıf
- Martin Arjovsky, Soumith Chintala, Léon Bottou (2017). *Wasserstein GAN*. arXiv ön baskı. [arXiv:1701.07875](https://arxiv.org/abs/1701.07875) · 5.351 atıf
- Tero Karras, Samuli Laine, Timo Aila (2018). *A Style-Based Generator Architecture for Generative Adversarial Networks*. Computer Vision and Pattern Recognition. [arXiv:1812.04948](https://arxiv.org/abs/1812.04948) · 14.040 atıf
- Martin Heusel, Hubert Ramsauer, Thomas Unterthiner vd. (2017). *GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium*. arXiv ön baskı. [arXiv:1706.08500](https://arxiv.org/abs/1706.08500) · 532 atıf
- Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao vd. (2023). *The Curse of Recursion: Training on Generated Data Makes Models Forget*. arXiv ön baskı. [arXiv:2305.17493](https://arxiv.org/abs/2305.17493) · 570 atıf
- Emma Strubell, Ananya Ganesh, Andrew McCallum (2019). *Energy and Policy Considerations for Deep Learning in NLP*. Annual Meeting of the Association for Computational Linguistics. [arXiv:1906.02243](https://arxiv.org/abs/1906.02243) · 3.955 atıf
- David Patterson, Joseph Gonzalez, Quoc Le vd. (2021). *Carbon Emissions and Large Neural Network Training*. arXiv ön baskı. [arXiv:2104.10350](https://arxiv.org/abs/2104.10350) · 1.341 atıf
- Alexandra Sasha Luccioni, Yacine Jernite, Emma Strubell (2023). *Power Hungry Processing: Watts Driving the Cost of AI Deployment?*. Conference on Fairness, Accountability and Transparency. [arXiv:2311.16863](https://arxiv.org/abs/2311.16863) · 615 atıf
- Alexandra Sasha Luccioni, Christopher Akiki, Margaret Mitchell vd. (2023). *Stable Bias: Analyzing Societal Representations in Diffusion Models*. Neural Information Processing Systems. [arXiv:2303.11408](https://arxiv.org/abs/2303.11408) · 384 atıf
- John Kirchenbauer, Jonas Geiping, Yuxin Wen vd. (2023). *A Watermark for Large Language Models*. International Conference on Machine Learning. [arXiv:2301.10226](https://arxiv.org/abs/2301.10226) · 1.170 atıf
- Nicholas Carlini, Jamie Hayes, Milad Nasr vd. (2023). *Extracting Training Data from Diffusion Models*. USENIX Security Symposium. [arXiv:2301.13188](https://arxiv.org/abs/2301.13188) · 1.128 atıf
- Gowthami Somepalli, Vasu Singla, Micah Goldblum vd. (2022). *Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models*. Computer Vision and Pattern Recognition. [arXiv:2212.03860](https://arxiv.org/abs/2212.03860) · 588 atıf
- Shen Nie, Fengqi Zhu, Zebin You vd. (2025). *Large Language Diffusion Models*. Neural Information Processing Systems. [arXiv:2502.09992](https://arxiv.org/abs/2502.09992) · 1.096 atıf
- Ilia Shumailov, Zakhar Shumaylov, Yi-Ren Zhao vd. (2024). *AI models collapse when trained on recursively generated data*. Nature. [doi:10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y) · 1.198 atıf
- Sumanth Dathathri, Abigail See, Sumedh Ghaisas vd. (2024). *Scalable watermarking for identifying large language model outputs*. Nature. [doi:10.1038/s41586-024-08025-4](https://doi.org/10.1038/s41586-024-08025-4) · 390 atıf
- Sophie J. Nightingale, Hany Farid (2022). *AI-synthesized faces are indistinguishable from real faces and more trustworthy*. Proceedings of the National Academy of Sciences of the United States of America. [doi:10.1073/pnas.2120481119](https://doi.org/10.1073/pnas.2120481119) · 451 atıf
- Kimberly T. Mai, Sergi D. Bray, Toby O. Davies vd. (2023). *Warning: Humans cannot reliably detect speech deepfakes*. PLoS ONE. [doi:10.1371/journal.pone.0285333](https://doi.org/10.1371/journal.pone.0285333) · 134 atıf

### Hafta 6 · Multimodal yapay zeka

- Tadas Baltrušaitis, Chaitanya Ahuja, Louis-Philippe Morency (2017). *Multimodal Machine Learning: A Survey and Taxonomy*. IEEE Transactions on Pattern Analysis and Machine Intelligence. [arXiv:1705.09406](https://arxiv.org/abs/1705.09406) · 5.187 atıf
- Alec Radford, Jong Wook Kim, Chris Hallacy vd. (2021). *Learning Transferable Visual Models From Natural Language Supervision*. International Conference on Machine Learning. [arXiv:2103.00020](https://arxiv.org/abs/2103.00020) · 60.167 atıf
- Chao Jia, Yinfei Yang, Ye Xia vd. (2021). *Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision*. International Conference on Machine Learning. [arXiv:2102.05918](https://arxiv.org/abs/2102.05918) · 6.278 atıf
- Aaron van den Oord, Yazhe Li, Oriol Vinyals (2018). *Representation Learning with Contrastive Predictive Coding*. arXiv ön baskı. [arXiv:1807.03748](https://arxiv.org/abs/1807.03748) · 15.375 atıf
- Ting Chen, Simon Kornblith, Mohammad Norouzi vd. (2020). *A Simple Framework for Contrastive Learning of Visual Representations*. International Conference on Machine Learning. [arXiv:2002.05709](https://arxiv.org/abs/2002.05709) · 27.438 atıf
- Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov vd. (2020). *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale*. International Conference on Learning Representations. [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) · 74.518 atıf
- Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc vd. (2022). *Flamingo: a Visual Language Model for Few-Shot Learning*. Neural Information Processing Systems. [arXiv:2204.14198](https://arxiv.org/abs/2204.14198) · 7.055 atıf
- Haotian Liu, Chunyuan Li, Qingyang Wu vd. (2023). *Visual Instruction Tuning*. Neural Information Processing Systems. [arXiv:2304.08485](https://arxiv.org/abs/2304.08485) · 11.991 atıf
- Junnan Li, Dongxu Li, Silvio Savarese vd. (2023). *BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models*. International Conference on Machine Learning. [arXiv:2301.12597](https://arxiv.org/abs/2301.12597) · 9.843 atıf
- Alec Radford, Jong Wook Kim, Tao Xu vd. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. International Conference on Machine Learning. [arXiv:2212.04356](https://arxiv.org/abs/2212.04356) · 9.558 atıf
- Ariel Ephrat, Inbar Mosseri, Oran Lang vd. (2018). *Looking to Listen at the Cocktail Party: A Speaker-Independent Audio-Visual Model for Speech Separation*. ACM Transactions on Graphics. [arXiv:1804.03619](https://arxiv.org/abs/1804.03619) · 518 atıf
- Yifan Li, Yifan Du, Kun Zhou vd. (2023). *Evaluating Object Hallucination in Large Vision-Language Models*. Conference on Empirical Methods in Natural Language Processing. [arXiv:2305.10355](https://arxiv.org/abs/2305.10355) · 2.226 atıf
- Kai Greshake, Sahar Abdelnabi, Shailesh Mishra vd. (2023). *Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*. AISec@CCS. [arXiv:2302.12173](https://arxiv.org/abs/2302.12173) · 2.540 atıf
- Anthony Brohan, Noah Brown, Justice Carbajal vd. (2023). *RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control*. Conference on Robot Learning. [arXiv:2307.15818](https://arxiv.org/abs/2307.15818) · 5.139 atıf
- Kevin Black, Noah Brown, Danny Driess vd. (2024). *$π_0$: A Vision-Language-Action Flow Model for General Robot Control*. arXiv ön baskı. [arXiv:2410.24164](https://arxiv.org/abs/2410.24164) · 3.583 atıf
-  OpenAI,  :, Aaron Hurst vd. (2024). *GPT-4o System Card*. arXiv ön baskı. [arXiv:2410.21276](https://arxiv.org/abs/2410.21276) · 5.418 atıf
- Shukang Yin, Chaoyou Fu, Sirui Zhao vd. (2023). *A Survey on Multimodal Large Language Models*. National Science Review. [arXiv:2306.13549](https://arxiv.org/abs/2306.13549) · 1.779 atıf

### Hafta 7 · Görsel üretken yapay zeka

- Aditya Ramesh, Mikhail Pavlov, Gabriel Goh vd. (2021). *Zero-Shot Text-to-Image Generation*. International Conference on Machine Learning. [arXiv:2102.12092](https://arxiv.org/abs/2102.12092) · 6.938 atıf
- Aditya Ramesh, Prafulla Dhariwal, Alex Nichol vd. (2022). *Hierarchical Text-Conditional Image Generation with CLIP Latents*. arXiv ön baskı. [arXiv:2204.06125](https://arxiv.org/abs/2204.06125) · 9.721 atıf
- Chitwan Saharia, William Chan, Saurabh Saxena vd. (2022). *Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding*. Neural Information Processing Systems. [arXiv:2205.11487](https://arxiv.org/abs/2205.11487) · 9.268 atıf
- Lvmin Zhang, Anyi Rao, Maneesh Agrawala (2023). *Adding Conditional Control to Text-to-Image Diffusion Models*. IEEE International Conference on Computer Vision. [arXiv:2302.05543](https://arxiv.org/abs/2302.05543) · 8.286 atıf
- Nataniel Ruiz, Yuanzhen Li, Varun Jampani vd. (2022). *DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation*. Computer Vision and Pattern Recognition. [arXiv:2208.12242](https://arxiv.org/abs/2208.12242) · 4.751 atıf
- Rinon Gal, Yuval Alaluf, Yuval Atzmon vd. (2022). *An Image is Worth One Word: Personalizing Text-to-Image Generation using Textual Inversion*. International Conference on Learning Representations. [arXiv:2208.01618](https://arxiv.org/abs/2208.01618) · 3.046 atıf
- Chenlin Meng, Yutong He, Yang Song vd. (2021). *SDEdit: Guided Image Synthesis and Editing with Stochastic Differential Equations*. International Conference on Learning Representations. [arXiv:2108.01073](https://arxiv.org/abs/2108.01073) · 2.566 atıf
- Jonathan Ho, Tim Salimans, Alexey Gritsenko vd. (2022). *Video Diffusion Models*. Neural Information Processing Systems. [arXiv:2204.03458](https://arxiv.org/abs/2204.03458) · 3.083 atıf
- Adam Polyak, Amit Zohar, Andrew Brown vd. (2024). *Movie Gen: A Cast of Media Foundation Models*. arXiv ön baskı. [arXiv:2410.13720](https://arxiv.org/abs/2410.13720) · 734 atıf
- Andreas Blattmann, Tim Dockhorn, Sumith Kulal vd. (2023). *Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets*. arXiv ön baskı. [arXiv:2311.15127](https://arxiv.org/abs/2311.15127) · 3.140 atıf
- Dustin Podell, Zion English, Kyle Lacey vd. (2023). *SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis*. International Conference on Learning Representations. [arXiv:2307.01952](https://arxiv.org/abs/2307.01952) · 5.797 atıf
- Vivian Liu, Lydia B. Chilton (2021). *Design Guidelines for Prompt Engineering Text-to-Image Generative Models*. International Conference on Human Factors in Computing Systems. [arXiv:2109.06977](https://arxiv.org/abs/2109.06977) · 805 atıf

### Makale dışı kaynaklar (web araması)

- Patterson vd. (2021) tam metin, PDF s. 7 (GPT-3: 552 tCO2e, 1287 MWh) — https://arxiv.org/pdf/2104.10350
- IEA (2025), *Energy and AI*: Energy demand from AI — https://www.iea.org/reports/energy-and-ai/energy-demand-from-ai
- Bartz v. Anthropic, 1,5 milyar $ uzlaşma (Bloomberg Law) — https://news.bloomberglaw.com/bloomberg-government-news/judge-blesses-1-5-billion-anthropic-copyright-deal-with-authors
- Arup deepfake vakası (CFO Dive) — https://www.cfodive.com/news/deepfake-scam-engineering-firm-arup-25-million-fraud-hong-kong-cfo/716501/
- Getty Images v Stability AI, [2025] EWHC 2863 (Ch) (Mayer Brown özeti) — https://www.mayerbrown.com/insights/publications/2025/11/getty-images-v-stability-ai-what-the-high-courts-decision-means-for-rights-holders-and-ai-developers
- AB Yapay Zeka Yasası Madde 5, yasaklı uygulamalar 2 Şubat 2025 (Lewis Silkin) — https://www.lewissilkin.com/insights/2025/01/20/eu-ai-act-are-you-ready-for-2-february-2025-the-ban-on-prohibited-ai-systems-102jut1
- GPT-4 kalibrasyonu, ön eğitim sonrası düşüş (OpenAI GPT-4 araştırma sayfası; ikincil kaynaklarla teyit) — https://openai.com/index/gpt-4-research/


---
