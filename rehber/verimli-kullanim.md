# Yapay zekayı verimli kullanma: daha az token, daha iyi çıktı

> **Kaynak:** Bu dosya `YZ_Ana_Rehber.md, Kısım C` dosyasının 26 Kasım 2026 tarihli kopyasıdır. Asıl dosya ders klasöründe durur ve değiştirilmedi.
> Bazı başlıklar ders haftalarına göre adlandırılmış; içerik geneldir. Metindeki dosya adları ders klasörünü gösterir. Bu repodaki karşılıkları:
> - `YZ_Ana_Rehber.md` Kısım B → [makale-taramasi.md](makale-taramasi.md)
> - Kısım C → [verimli-kullanim.md](verimli-kullanim.md)
> - `YZ_Repo_Katalogu.md` → [repo-degerlendirme.md](repo-degerlendirme.md)


Hazırlanma: 14 Kasım 2026 · Fiyatlar ve dokümanlar bu tarihte kontrol edildi.
Kimin için: Yapay zekayı sohbet uygulamasından ya da API'den kullanan öğrenciler ve geliştiriciler.

Bu dosya ders rehberinin ekidir. Önceki dosyalardaki doğrulanmış bilgilere (Kısım A, Kısım B) ve bu dosya için ayrıca kontrol edilen resmi dokümanlara, makalelere ve repolara dayanır.

> **Not:** Bu dosya sınav konusu değil, gerçek kullanım için hazırlandı. Fiyatlar ve model adları hızla değişir; kullanmadan önce sağlayıcının güncel sayfasına bak.

**Kanıt etiketleri:**

| Etiket | Anlamı |
|---|---|
| [Resmi] | Anthropic, OpenAI ya da Google'ın resmi dokümanı, fiyat ya da model sayfası |
| [Makale] | Hakemli makale ya da arXiv makalesinin özeti |
| [Repo] | Resmi ya da test edilmiş GitHub reposu |
| [Ölçüm] | Bilgisayarda OpenAI'nin tokenizer'ıyla (tiktoken) yaptığım ölçüm |
| [Hesap] | Resmi fiyatlarla yapılmış hesap |
| [Öneri] | Kaynaklardan çıkardığım uygulama önerisi; doğrudan bir kaynakta yazmıyor |

---

## İçindekiler

0. 12 altın kural
1. Token maliyeti nereden gelir?
2. Maliyeti düşürmenin 10 yolu
3. Kaliteyi artırmanın yolları
4. Görev türüne göre karar tablosu
5. Sınanmış şablonlar (7 adet)
6. Prompt repoları: test sonuçları ve rehbere eklenenler
7. Kendi promptunu nasıl sınarsın?
8. Kanıt seviyeleri ve sınırlar
9. Kaynaklar

---

## C0. 12 altın kural

1. **Önce kalite, sonra maliyet.** Önce iyi çalışan bir prompt yaz, sonra kısalt ve ucuzlat. Erken kısaltma, en iyi sonucun ne olabileceğini görmeni engeller. [Resmi]
2. **İşe uygun en küçük modeli seç.** Kolay işleri küçük modele, zor işleri büyük modele ver. Örneğin Claude Haiku 5.5 ile Opus 5.5 arasında girdi fiyatı farkı yaklaşık 40 kat. [Resmi] [Makale]
3. **Çıktı en pahalı kısım.** Çıktı token'ı girdi token'ından 5–6 kat pahalı. Kısa ve biçimi belli bir cevap iste. [Resmi]
4. **Uzunluğu cümle ya da paragraf sayısıyla sınırla.** "En fazla 3 cümle" demek, "en fazla 50 kelime" demekten daha etkili. [Resmi]
5. **Giriş ve kapanış cümlesi isteme.** "Doğrudan cevapla; giriş ve kapanış cümlesi yazma" de. [Resmi]
6. **Sabit içerik başa, değişen içerik sona.** Bu hem önbelleğin çalışmasını sağlar hem de kaliteyi artırır (uzun belgede soruyu sona koymak cevabı %30'a kadar iyileştirebiliyor). [Resmi]
7. **Aynı belgeyle çok soru soracaksan önbellek kullan.** Önbellekten okunan girdi, normal fiyatın %5–10'una mal oluyor. [Resmi]
8. **Acil olmayan toplu işlerde Batch API kullan.** %50 indirimli. [Resmi]
9. **Akıl yürüten modellere "adım adım düşün" yazma.** Düşünme miktarını effort ya da reasoning_effort ayarıyla seç. [Resmi] [Makale]
10. **Bütün belgeyi değil, ilgili parçaları ver.** Uzun bağlamda ortadaki bilgi kayboluyor ve her token para ediyor. [Makale]
11. **Yeni konuya yeni sohbetle başla.** API'de her mesajla birlikte bütün sohbet geçmişi yeniden gönderilir. [Resmi]
12. **Promptunu 5–10 test girdisiyle sına.** Formattaki küçük bir değişiklik bile sonucu değiştirebilir. [Makale] [Repo]

---

## C1. Token maliyeti nereden gelir?

### C1.1 Girdi ve çıktı fiyatları (resmi sayfalar, 14 Kasım 2026)

| Model | Girdi ($ / milyon token) | Çıktı ($ / milyon token) | Çıktı / girdi | Önbellekten okuma |
|---|---|---|---|---|
| Claude Opus 5.5 | 4 | 20 | 5 kat | girdinin %5'i |
| Claude Sonnet 5.5 | 2 | 10 | 5 kat | girdinin %5'i |
| Claude Haiku 5.5 | 0,10'dan başlıyor | 0,50'den başlıyor | 5 kat | girdinin %10'u |
| OpenAI GPT-5.5 | 5 | 30 | 6 kat | 0,50 $ (%10) |

[Resmi] Kaynak: Anthropic model ve önbellekleme sayfaları; OpenAI GPT-5.5 model sayfası.

- **Düşünme de token harcar.** Akıl yürüten modellerde düşünme, çıktı sınırına (`max_tokens`) dahil; düşünce metni sana gösterilmese bile. [Resmi]
- **Sohbet geçmişi her istekte yeniden gönderilir.** Anthropic: "Messages API durumsuzdur (stateless); her istekte bütün konuşma geçmişini gönderirsin." Yani 30 mesajlık bir sohbette son mesaj, önceki 29 mesajı da tekrar taşır. [Resmi]

### C1.2 Türkçe mi, İngilizce mi?

Aynı talimatın Türkçe ve İngilizce hâlini ölçtüm (Kısım A'daki system prompt ve onun İngilizce çevirisi). [Ölçüm]

| Sürüm | Karakter | Token (o200k: GPT-4o/GPT-5) | Token (cl100k: GPT-3.5/GPT-4) |
|---|---|---|---|
| Türkçe system prompt (Kısım A, §C1.3) | 2.153 | 752 | 911 |
| Aynı içerik, İngilizce | 2.333 | 578 | 581 |
| **Fark** | | **İngilizce %23 daha az** | **İngilizce %36 daha az** |

Bu promptu Claude Sonnet 5.5 ile (girdi 2 $/milyon token) 1.000 kez gönderirsen, yalnızca bu promptun maliyeti yaklaşık 1,504 $ (Türkçe) ve 1,156 $ (İngilizce) olur. Hesap o200k sayımıyla yapıldı; Claude'un tokenizer'ı farklı olduğu için sayılar yaklaşıktır. [Hesap]

- **Bu ne demek:** Uzun ve her seferinde tekrar gönderilen talimatları (system prompt, şablon) İngilizce yazmak girdi token'ını azaltır. Cevabın Türkçe olmasını yine de isteyebilirsin. [Öneri]
- **Uyarı:** Dilin cevap kalitesine etkisini bu dosyada ölçmedim. İngilizceye geçmeden önce kendi işinde iki sürümü karşılaştır (bkz. bölüm C7).
- **Çıktı tarafı:** Türkçe çıktı her durumda daha fazla token tutar. Bu yüzden Türkçe çalışırken kısa cevap istemek daha da önemli.

---

## C2. Maliyeti düşürmenin 10 yolu

Etkisi en büyükten küçüğe doğru sıralandı.

### C2.1 Doğru modeli seç, gerekirse yönlendir (routing)

- **Fiyat farkı büyük:** Anthropic'in resmi tablosunda Haiku 5.5 girdisi 0,10 $'dan başlıyor, Opus 5.5 ise 4 $; aradaki fark yaklaşık 40 kat. [Resmi]
- **Yönlendirme işe yarıyor:**
  - FrugalGPT: modellerin fiyatları 100 kata kadar farklı. Soruyu önce ucuz modele sorup gerekirse pahalıya aktaran bir "kademe" (cascade), GPT-4 kalitesini %98'e varan maliyet düşüşüyle yakaladı. [Makale]
  - RouteLLM: soruları zorluğuna göre yönlendirmek, bazı testlerde kaliteyi düşürmeden maliyeti 2 kattan fazla azalttı. [Makale] [Repo]
- **Dersteki karşılığı:** Hafta 4'teki 80-20 kuralı; NVIDIA'nın 2025 makalesi de ajanlardaki tekrarlı işler için küçük modelleri öneriyor (Kısım B). [Makale]

### C2.2 Çıktıyı kısalt (en kolay ve en etkili adım)

- **Doğrudan iste.** "Kısa cevap ver" demek işe yarıyor; uzunluğu cümle ya da paragraf sayısıyla sınırla. Kelime sayısıyla sınırlamak daha az etkili, çünkü model kelime değil token sayar. [Resmi]
- **Ayarlar uzunluğu değiştirmiyor.** Effort ayarı cevabın uzunluğunu güvenilir şekilde kısaltmıyor. Uzunluğu prompt ile ayarla. [Resmi]
- **`max_tokens` sert bir kesicidir.** Cevabı cümlenin ortasında keser; yalnızca kısa ve kalıplı cevaplarda güvenli. [Resmi]
- **Kısa akıl yürütme işe yarıyor:**
  - Concise CoT: akıl yürütmeyi kısa yazdırmak cevap uzunluğunu %48,7 azalttı ve çoktan seçmeli sorularda başarıyı neredeyse hiç düşürmedi. [Makale]
  - Ama matematikte GPT-3.5'in başarısı %27,7 düştü. Yani kısaltmanın da bir bedeli olabilir.
  - Chain of Draft: CoT'deki uzun adımlar yerine kısa "taslak" adımlar kullanmak, aynı ya da daha iyi doğruluğu token'ların %7,6'sıyla sağladı. [Makale]

Gereksiz giriş ve kapanış cümlelerinin ne kadar yer kapladığını ölçtüm: [Ölçüm]

| Cevap | Token (o200k) |
|---|---|
| Giriş ve kapanış cümleli cevap | 122 |
| Yalnızca içerik (aynı bilgi) | 48 |
| **Boşa giden** | **74 token (%61)** |

1.000 cevapta bu fark, Claude Sonnet 5.5'in çıktı fiyatıyla (10 $/milyon token) yaklaşık 0,740 $ eder. Tek başına küçük görünse de her cevapta tekrarlanır. [Hesap]

### C2.3 Önbellek (prompt caching) kullan

| | Anthropic (Claude) | OpenAI |
|---|---|---|
| Nasıl açılır | Açıkça işaretlenir (`cache_control`) ya da otomatik mod kullanılır | Varsayılan olarak açık |
| Önbelleğe yazma | Normal girdi fiyatının 1,25 katı (5 dk) ya da 2 katı (1 saat) | Varsayılan modda ayrı bir yazma ücreti belirtilmiyor; 12 saatlik saklama daha yüksek yazma ücretiyle (GPT-5.6 ve sonrası) |
| Önbellekten okuma | Normal girdi fiyatının 0,1'i; Opus 5.5 ve Sonnet 5.5'te 0,05'i | Normal girdi fiyatının 0,1'i (bazı modellerde 0,05'i) |
| En kısa önbelleklenebilir prompt | Güncel modellerde 512 token | GPT-5.6 ve sonrasında 1.024 token |
| Ne kadar süre kalır | 5 dakika; her kullanımda süre yenilenir | En az 30 dakika (GPT-5.6+) |

[Resmi]

- **Önbellek nasıl çalışır?** Yalnızca promptun **birebir aynı başlangıcı** önbellekten okunur.
- **Doğru yapı:** Sabit içeriği (araçlar, system prompt, belge, örnekler) en başa koy. Değişen içeriği (tarih, kullanıcı sorusu) en sona koy. [Resmi]
- **Ek kazanç:** Bu yapı aynı zamanda "belge üstte, soru altta" kuralıyla örtüşüyor, yani kaliteyi de artırıyor (Kısım A, bölüm A5).

Örnek hesap: 10.000 token'lık bir belgeye 20 soru soruluyor; her soru 50, her cevap 300 token. [Hesap]

| Senaryo | Toplam maliyet | Temel duruma göre |
|---|---|---|
| Claude Sonnet 5.5 · önbelleksiz (temel durum) | 0,462 $ | — |
| Claude Sonnet 5.5 · önbellekli | 0,106 $ | %77 ucuz |
| Claude Sonnet 5.5 · önbellekli + kısa cevap (150 token) | 0,076 $ | %84 ucuz |
| Claude Sonnet 5.5 · Batch, önbelleksiz (%50) | 0,231 $ | %50 ucuz |
| Claude Haiku 5.5 · önbellekli + kısa cevap | 0,005 $ | %99 ucuz |
| Claude Opus 5.5 · önbelleksiz | 0,924 $ | 2,0 kat pahalı |
| OpenAI GPT-5.5 · otomatik önbellek | 0,330 $ | %29 ucuz |

Hesap varsayımları: Bütün sorular önbellek süresi içinde soruluyor. Claude'da önbelleğe ilk yazma 1,25 kat fiyatla yapılıyor. Haiku 5.5 için "başlangıç" fiyatı kullanıldı. Sayılar tek bir iş için küçük görünüyor, ama binlerce istekte oranlar aynen korunur. [Hesap]

### C2.4 Acil olmayan işi toplu gönder (Batch)

- Hem Anthropic hem OpenAI'de Batch API **%50 indirimli**. OpenAI'de işler 24 saat içinde tamamlanıyor. [Resmi]
- Uygun işler: yüzlerce belgeyi özetlemek ya da etiketlemek, veri setini temizlemek. Anında cevap gerekmeyen her şey.

### C2.5 Düşünme miktarını ayarla (effort / reasoning_effort)

- **Seviyeler:**
  - Claude'da `effort`: low, medium, high, xhigh, max. Varsayılan çoğu modelde high; Opus 5.5 ve Haiku 5.5'te medium.
  - OpenAI GPT-5.5'te `reasoning.effort`: none, low, medium (varsayılan), high, xhigh. [Resmi]
- **Ne zaman hangisi:**
  - Anthropic: "low: en verimli; ciddi token tasarrufu, yeteneklerde biraz düşüş."
  - Basit işlerde low kullan; zor akıl yürütmede yüksek seviyeleri kullan.
  - Seviyeyi kendi örneklerinde dene; bir modelden diğerine aynen taşıma. [Resmi]
- **Akıl yürüten modellere "adım adım düşün" yazma.** OpenAI'nin rehberine göre bu gereksiz, hatta bazen performansı düşürebiliyor. Wharton'un 2025 raporuna göre de akıl yürüten modellerde kazanç ihmal edilebilir düzeyde, buna karşılık token ve süre artıyor. [Resmi] [Makale]

### C2.6 Bağlamı yönet

- **Bütün belgeyi değil, ilgili parçaları ver (RAG).** Hafta 4'teki 500–1000 token'lık parçalar buna örnek. [Makale]
- **Uzun bağlamda ortadaki bilgi kaybolur** (Lost in the Middle). Gereksiz uzun bağlam hem pahalı hem daha kötü. [Makale]
- **Uzun sohbetleri böl.** Yeni konuya yeni sohbetle başla. Uzun bir sohbete devam etmen gerekiyorsa önce özetini çıkar, yeni sohbete o özetle başla. [Öneri]

### C2.7 Veriyi kompakt biçimde ver

Aynı tabloyu farklı biçimlerde ölçtüm: [Ölçüm]

| Biçim (aynı 7 satırlık tablo) | Token (o200k) | Girintili JSON'a göre |
|---|---|---|
| JSON, girintili (pretty) | 393 | — |
| YAML | 294 | %25 daha az |
| JSON, girintisiz (minified) | 281 | %28 daha az |
| Markdown tablo | 206 | %48 daha az |
| CSV | 177 | %55 daha az |

**Sonuç:** Tablo verisini modele verirken girintili (pretty) JSON yerine CSV ya da Markdown tablo kullan. JSON gerekiyorsa girintisiz (minified) gönder. [Öneri]

### C2.8 Few-shot örneklerini akıllı kullan

- **Sayı:** 3–5 kısa ve birbirinden farklı örnek yeterli. Akıl yürüten modellerde önce örneksiz dene. [Resmi]
- **Ne önemli:** Örneklerde asıl önemli olan format ve etiket kümesi (Min vd. 2022). Bu yüzden örnekler kısa olabilir. [Makale]
- **Maliyet:** Örnek sayısı arttıkça maliyet doğrusal olarak artar (Many-Shot ICL). Örnekleri promptun sabit kısmına koy ki önbellekten okunsun. [Makale] [Öneri]

### C2.9 İleri seviye: prompt sıkıştırma

- **LLMLingua:** Promptu 20 kata kadar sıkıştırıyor ve performans çok az düşüyor. Resmi repodaki örnekte 2.365 token'lık bir prompt 211 token'a indi (11,2 kat). [Makale] [Repo]
- **LongLLMLingua:** Uzun bağlamda yaklaşık 4 kat az token'la sonucu %21,4'e kadar iyileştirdi; bir testte maliyeti %94 azalttı. [Makale]
- **LLMLingua-2:** Önceki sıkıştırma yöntemlerinden 3–6 kat hızlı. [Makale]
- **Kimler için:** Bunlar geliştiriciler içindir; sohbet uygulamasında karşılığı "gereksiz metni ayıklamak".

### C2.10 Promptu otomatik optimize et

- **DSPy:** Promptları elle yazmak yerine programla optimize ediyor. GPT-3.5'te standart few-shot promptlamayı genelde %25'ten fazla geçti. Küçük modellerde bile uzmanların yazdığı prompt zincirleriyle rekabet etti. [Makale] [Repo]

---

## C3. Kaliteyi artırmanın yolları (kanıtlı)

| Yöntem | Ne yapmalı | Kanıt |
|---|---|---|
| Net ol, amacını söyle | Ne istediğini ve **neden** istediğini yaz | [Resmi] |
| Bölümleri ayır | Belge, talimat ve örnekleri XML etiketleri ya da başlıklarla ayır | [Resmi] (Anthropic ve OpenAI) |
| Belge üstte, soru altta | Uzun girdide soruyu sona koymak cevabı %30'a kadar iyileştirebilir | [Resmi] |
| Alıntıya dayandır | Önce birebir alıntıları çıkar, cevabı yalnızca bunlara dayandır | [Resmi] |
| "Bilmiyorum" izni ver | "Emin değilsen söyle" de | [Resmi] [Makale] (Kalai vd. 2025) |
| Kaynak göster ve doğrula | Her iddiaya kaynak iste; kaynağı olmayan iddiayı sil | [Resmi] [Makale] (CoVe) |
| Kendi kendini kontrol ettir | "Bitirmeden önce şu kriterlere göre kontrol et" de | [Resmi] |
| Karmaşık işi zincire böl | Ara çıktıları kontrol edebilmek için | [Makale] (AI Chains) [Resmi] |
| Kritik işte birden fazla cevap al | Birkaç cevabı karşılaştır (Best-of-N, self-consistency). Maliyeti artırır. | [Makale] |
| Rolü yalnızca üslup için kullan | Rol tonu değiştirir; bilgi doğruluğunu artırmaz | [Makale] (çelişkili literatür, Kısım B) |
| Bağırma | "MUTLAKA", "KRİTİK" gibi ifadeler yeni modellerde aşırı tepkiye yol açabiliyor | [Resmi] |
| Formatı test et | Formattaki küçük değişiklikler sonucu 76 puana kadar değiştirebiliyor | [Makale] (Sclar vd.) |

---

## C4. Görev türüne göre karar tablosu

[Öneri] Bu tablo bölüm C2 ve 3'teki kaynaklardan çıkardığım bir sentez; doğrudan bir kaynakta yazmıyor.

| Görev | Model sınıfı | Düşünme (effort) | Teknik | Çıktı biçimi |
|---|---|---|---|---|
| Sınıflandırma, etiketleme, kısa bilgi çıkarma | Küçük (Haiku, mini) | low | 3–5 örnek, yalnızca etiket | Tek kelime ya da JSON |
| Belgeden soru-cevap | Orta | low–medium | Belge üstte, alıntı, önbellek | En fazla 3 cümle + alıntı numarası |
| Özet | Küçük–orta | low | Cümle sınırı | 5 cümle ya da 5 madde |
| Kod, matematik, çok adımlı akıl yürütme | Büyük ya da akıl yürüten | medium–high | "Adım adım" yazma; effort ile ayarla | Kısa açıklama + sonuç |
| Kritik olgusal soru (sağlık, hukuk, para) | Büyük | high | Kaynak, alıntı, doğrulama + insan kontrolü | Kaynaklı cevap |
| Uzun rapor | Karışık (adım başına uygun model) | Adıma göre | Prompt chaining | Bölümlü |
| Toplu, acil olmayan iş | İşe uygun en küçük model | Düşük | Batch (%50) | Kalıplı |

---

## C5. Sınanmış şablonlar

**Sınanma durumu:** Her şablon iki şekilde sınandı:
1. **Kaynak kontrolü:** Her satır bölüm C2–3'teki kaynaklı bir ilkeye dayanıyor.
2. **Token ölçümü:** Her şablonun token sayısı ölçüldü. [Ölçüm]

Şablonları bir modelde çalıştırıp karşılaştırmalı (A/B) test **yapmadım**, çünkü bu oturumda bir model API'sine erişimim yok. Kendi işinde nasıl test edeceğin bölüm C7'de.

Köşeli parantezli yerler ([SORU] gibi) senin dolduracağın kısımlar.

#### Şablon 1: Belgeye dayalı soru-cevap (ucuz ve güvenilir)

```text
<belge>
[BELGE METNİ: her soruda aynı kalsın, en üstte dursun]
</belge>

<talimatlar>
Yalnızca <belge> içindeki bilgiye dayanarak cevap ver.
1. Soruyla ilgili birebir alıntıları <alintilar> içinde numaralayarak yaz. Alıntı yoksa "İlgili alıntı yok" yaz.
2. Cevabı <cevap> içinde en fazla 3 cümleyle ver; her iddianın yanına alıntı numarasını koy.
3. Belge soruyu cevaplamıyorsa "Belgede bu bilgi yok" de; tahmin etme.
</talimatlar>

<soru>[SORU]</soru>
```

Token: ≈ 163 token (o200k), 195 token (cl100k) (belge hariç)

**Neden böyle:**
- Belge üstte ve soru sonda: kalite için, ayrıca sabit kısım önbelleğe girsin diye. [Resmi]
- Önce alıntı, sonra cevap ve "bilmiyorum" izni: halüsinasyonu azaltmak için. [Resmi] [Makale]
- Cümle sınırı: çıktıyı kısa tutmak için. [Resmi]

#### Şablon 2: Kısa ve doğrudan cevap (çıktı tasarrufu)

```text
Soruyu doğrudan cevapla. Giriş cümlesi, tekrar ve kapanış cümlesi yazma.
Biçim: en fazla 3 madde, her madde tek cümle.
Emin değilsen "Emin değilim" yaz ve nedenini tek cümleyle söyle.

Soru: [SORU]
```

Token: ≈ 73 token (o200k), 84 token (cl100k)

**Neden böyle:**
- Çıktı token'ı girdiden 5–6 kat pahalı.
- Anthropic de giriş cümlesi yazdırmamak için "doğrudan cevapla" türü bir talimat öneriyor.
- Sınırı kelimeyle değil cümleyle koymak daha etkili. [Resmi]

#### Şablon 3: Ders çalışma koçu (öğrenmeyi koruyan)

```text
Sen bir ders koçusun. Amacım konuyu gerçekten öğrenmek, cevabı ezberlemek değil.
Kurallar:
- Cevabı doğrudan verme. Önce bir ipucu ver ve benden denememi iste.
- Ben cevap verince doğru mu yanlış mı söyle; yanlışsa bir ipucu daha ver.
- İki denemeden sonra çözümü kısa adımlarla göster.
- Her ipucu en fazla 2 cümle olsun.

Konu ve soru: [KONU / SORU]
```

Token: ≈ 109 token (o200k), 151 token (cl100k)

**Neden böyle:**
- Yapay zekadan doğrudan cevap almak öğrenmeyi azaltabiliyor.
- Cevap yerine ipucu veren bir tutor bu zararı büyük ölçüde gideriyor (Bastani vd. 2025, PNAS). [Makale]
- Dersteki "Sokratik mentor bot" fikriyle aynı.

#### Şablon 4: Doğrulamalı cevap (kritik bilgi için)

```text
<soru>[SORU]</soru>

Cevabı şu sırayla hazırla:
<taslak>Kısa bir taslak cevap.</taslak>
<dogrulama>Taslaktaki her olgusal iddia için bir doğrulama sorusu yaz ve taslağa bakmadan bağımsız olarak cevapla.</dogrulama>
<son_cevap>Çelişen iddiaları düzeltilmiş ya da çıkarılmış son cevap (en fazla 5 cümle) ve hâlâ emin olmadığın noktalar.</son_cevap>
```

Token: ≈ 121 token (o200k), 151 token (cl100k)

**Neden böyle:**
- Modelin kendi doğrulama sorularını sorup cevaplaması (Chain-of-Verification) halüsinasyonu azaltıyor. [Makale]
- Maliyeti daha yüksek; yalnızca kritik sorularda kullan.

#### Şablon 5: Prompt zinciri (uzun ve karmaşık iş)

```text
ADIM 1 · İddiaları çıkar
<belge>[BELGE]</belge>
Belgedeki ana iddiaları <iddialar> içinde madde madde, her biri tek cümle olacak şekilde listele.

ADIM 2 · Kontrol et (Adım 1'in çıktısını yapıştır)
<iddialar>[ADIM 1 ÇIKTISI]</iddialar>
Her iddia için belgeden destekleyen birebir alıntıyı bul; alıntı yoksa iddiayı "desteksiz" diye işaretle.

ADIM 3 · Yaz (Adım 2'nin çıktısını yapıştır)
<kontrol>[ADIM 2 ÇIKTISI]</kontrol>
Yalnızca desteklenen iddialarla en fazla 5 cümlelik bir özet yaz.
```

Token: ≈ 177 token (o200k), 211 token (cl100k) (üç adımın toplamı, belge hariç)

**Neden böyle:**
- Zincirleme kaliteyi, şeffaflığı ve kontrol edilebilirliği artırıyor (AI Chains, CHI 2022). [Makale]
- Anthropic'e göre zincir, ara çıktıları kontrol etmek istediğinde hâlâ yararlı. [Resmi]
- 1. adımı ucuz bir modelle yapabilirsin. [Öneri]

#### Şablon 6: Few-shot sınıflandırma (küçük model için)

```text
Müşteri yorumunu sınıflandır. Yalnızca etiketi yaz: olumlu, olumsuz ya da karışık.

<ornekler>
Yorum: "Kargo hızlıydı, ürün tam beklediğim gibi." → olumlu
Yorum: "Ürün bozuk geldi, iade süreci de çok yavaş." → olumsuz
Yorum: "Kalitesi iyi ama fiyatı yüksek." → karışık
</ornekler>

Yorum: "[YORUM]" →
```

Token: ≈ 110 token (o200k), 135 token (cl100k)

**Neden böyle:**
- Her etiketten bir örnek var, yani örnekler dengeli; format tutarlı. [Makale] (Zhao vd. 2021; Min vd. 2022)
- Çıktı tek kelime, bu yüzden çok ucuz.
- Örnekler sabit kısımda olduğu için önbelleğe girer. [Resmi]

#### Şablon 7: Prompt iyileştirici (meta-prompt)

```text
Aşağıdaki promptu daha net ve daha kısa hâle getir.
Kurallar:
- Anlamı ve kısıtları koru; yeni gereksinim ekleme.
- Görev, bağlam, kısıtlar, çıktı biçimi ve kontrol adımı ayrı XML bölümlerinde olsun.
- Gereksiz nezaket ifadelerini ve tekrarları çıkar.
- Sonunda, yeni promptu sınamak için 5 test girdisi ve her biri için doğrulanabilir bir başarı ölçütü öner.

<prompt>[PROMPTUN]</prompt>
```

Token: ≈ 116 token (o200k), 155 token (cl100k)

**Neden böyle:**
- Modelin yazdığı ya da optimize ettiği promptlar insanınkine eşit ya da daha iyi olabiliyor (APE, OPRO). [Makale]
- Yine de her değişikliği test etmek gerekiyor, çünkü küçük format değişiklikleri sonucu oynatıyor. Test ölçütlerini doğrulanabilir yazmak IFEval'in yaklaşımı. [Makale]

---

## C6. Prompt repoları: test sonuçları ve rehbere eklenenler

Her repoda, rehberdeki bir bilgiyle eşleşmesi gereken ifadeler gerçek dosyada (README, kod, defter) arandı. Popüler bir prompt koleksiyonu ayrıca veri olarak incelendi.

| Repo | Ne işe yarar | ★ | Son güncelleme | Aranan ifade | Sonuç | Rehbere eklendi mi? |
|---|---|---|---|---|---|---|
| [anthropics/courses](https://github.com/anthropics/courses) | Anthropic'in resmi kursları: prompt engineering ve prompt değerlendirme | 23.021 | 2026-08-28 · arşivlenmiş | "prompt evaluations", "prompt engineering" | 2/2 ✓ | Eklendi: öğrenme kaynağı (arşivlenmiş, güncellenmiyor) |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Anthropic'in resmi tarif kitabı (cookbook) | 54.621 | 2026-11-04 | "prompt caching", "citation" | 1/2 (kısmi) | Eklendi: önbellekleme örnekleri |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | OpenAI'nin GPT-5 prompt rehberi | 77.091 | 2026-11-13 | "verbosity", "reasoning_effort" | 2/2 ✓ | Eklendi: verbosity ile çıktı uzunluğu, reasoning_effort ile düşünme miktarı |
| [google-gemini/cookbook](https://github.com/google-gemini/cookbook) | Gemini'nin resmi tarif kitabı | 17.934 | 2026-11-13 | "prompt", "caching" | 1/2 (kısmi) | Yalnızca kaynak olarak; README'de önbellekleme geçmiyor |
| [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua) | Prompt sıkıştırma | 6.822 | 2026-11-09 | "20x" | 1/1 ✓ | Eklendi: bölüm C2.9 |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | Promptları programla optimize etme | 39.037 | 2026-11-13 | "programming—not prompting" | 1/1 ✓ | Eklendi: bölüm C2.10 |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Prompt testi ve red-team aracı | 27.150 | 2026-11-14 | "test", "red team" | 2/2 ✓ | Eklendi: bölüm C7 |
| [openai/evals](https://github.com/openai/evals) | Değerlendirme çerçevesi | 19.741 | 2026-04-14 | "evaluate" | 1/1 ✓ | Eklendi: bölüm C7 |
| [lm-sys/RouteLLM](https://github.com/lm-sys/RouteLLM) | Model yönlendirme | 5.703 | 2024-08-10 | "cost", "route" | 2/2 ✓ | Eklendi: bölüm C2.1 (2024'ten beri güncellenmemiş) |
| [google-research/google-research (IFEval)](https://github.com/google-research/google-research) | Doğrulanabilir talimat testi | 39.169 | 2026-11-13 | "verifiable" | 0/1 (başlık var, kelime yok) | Fikir olarak eklendi; makale Kısım B'de doğrulandı |
| [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) | Topluluk prompt koleksiyonu | — | — | "act as" (rol promptu oranı) | 952/2987 prompt "act as" içeriyor | Olduğu gibi eklenmedi: aşağıya bak |

**awesome-chatgpt-prompts neden olduğu gibi eklenmedi?**

- **Rol promptları:** `prompts.csv` dosyasındaki 2.987 promptun hepsi bir rol başlığıyla (`act` sütunu, ör. "Linux Terminal", "Job Interviewer") kaydedilmiş. Metinlerin 952'si (%32) açıkça "act as" kalıbını kullanıyor; 208'i doğrudan "I want you to act as" ile başlıyor. Yani koleksiyon rol mantığıyla kurulmuş. Rol vermek üslubu değiştirir, ama bilgi doğruluğunu artırdığına dair kanıt yok; literatür bu konuda çelişkili (Kısım B, bölüm B9). [Ölçüm] [Makale]
- **Ölçüm yok:** Dosyanın sütunları (act, prompt, for_devs, type, contributor) arasında bir test ya da başarı ölçümü yok. Promptların sınanıp sınanmadığını bu veriden göremiyoruz.
- **Sonuç:** Fikir ve ilham için bakılabilir. Kullanmadan önce bölüm C5'teki yapıya (görev, bağlam, kısıt, biçim, kontrol) çevir ve bölüm C7'deki gibi sına. [Öneri]

**Maliyet ve kalite makaleleri (arXiv'den tek istekte çekildi; başlıklar 8/8 eşleşti):**

| arXiv | Yıl | Çalışma | Ana bulgu (özetten) | Rehberde |
|---|---|---|---|---|
| [2310.05736](https://arxiv.org/abs/2310.05736) | 2023 | LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models | Promptu kabadan inceye sıkıştırıyor: 20 kata kadar, özette belirtildiği üzere düşük performans kaybıyla. | §C2.9 |
| [2310.06839](https://arxiv.org/abs/2310.06839) | 2023 | LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression | NaturalQuestions'ta ~4 kat az token'la %21,4'e kadar daha iyi sonuç (GPT-3.5-Turbo); LooGLE testinde %94 maliyet düşüşü; ~10 bin token'lık promptta 1,4–2,6 kat hız. | §C2.9 |
| [2403.12968](https://arxiv.org/abs/2403.12968) | 2024 | LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression | Önceki sıkıştırma yöntemlerinden 3–6 kat hızlı; 2–5 kat sıkıştırmada uçtan uca gecikme 1,6–2,9 kat azalıyor. | §C2.9 |
| [2310.03714](https://arxiv.org/abs/2310.03714) | 2023 | DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines | Otomatik derlenen prompt zincirleri standart few-shot promptlamayı GPT-3.5'te genelde %25'ten, llama2-13b-chat'te %65'ten fazla geçti. | §C2.10 |
| [2305.05176](https://arxiv.org/abs/2305.05176) | 2023 | FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance | Modellerin fiyatları 100 kata kadar farklı; kademeli kullanım GPT-4 performansını %98'e varan maliyet düşüşüyle yakaladı ya da aynı maliyetle %4 daha doğru oldu. | §C2.1 |
| [2406.18665](https://arxiv.org/abs/2406.18665) | 2024 | RouteLLM: Learning to Route LLMs with Preference Data | Soruları zorluğuna göre modele yönlendirmek, bazı durumlarda kaliteyi düşürmeden maliyeti 2 kattan fazla azalttı. | §C2.1 |
| [2401.05618](https://arxiv.org/abs/2401.05618) | 2024 | The Benefits of a Concise Chain of Thought on Problem-Solving in Large Language Models | Kısa CoT cevap uzunluğunu %48,7 azalttı ve çoktan seçmelide etkisi ihmal edilebilir düzeyde kaldı; ama matematikte GPT-3.5'in başarısı %27,7 düştü. | §C2.2 |
| [2502.18600](https://arxiv.org/abs/2502.18600) | 2025 | Chain of Draft: Thinking Faster by Writing Less | Kısa "taslak" akıl yürütme, CoT doğruluğunu yakaladı ya da geçti; token'ların %7,6'sına kadar düşük kullanımla. | §C2.2 |

---

## C7. Kendi promptunu nasıl sınarsın?

1. **Test seti hazırla.** 5–10 gerçek girdi topla; kolay, zor ve "tuzaklı" örnekler olsun.
2. **Ölçütleri doğrulanabilir yaz.** Bu, IFEval'in yaklaşımı. [Makale]
   - "En fazla 3 madde mi?"
   - "JSON geçerli mi?"
   - "Her iddianın yanında alıntı numarası var mı?"
   - "Belgede olmayan bilgi var mı?"
3. **İki sürümü karşılaştır.** Eski ve yeni prompt (ya da Türkçe ve İngilizce, ya da küçük ve büyük model) aynı test setinde çalışsın.
4. **Token'ı da kaydet.** Kaliteyle birlikte girdi ve çıktı token'ını kaydet. API cevapları bu sayıları zaten döndürüyor. [Resmi]
5. **Araç kullan:**
   - promptfoo: promptları test etmek ve güvenlik açıklarını (red team) taramak için.
   - openai/evals: değerlendirme çerçevesi.
   - Anthropic'in kursları: prompt değerlendirme dersi dahil. [Repo]
6. **Kural:** Bir ayarı (model, effort, format) değiştirdikten sonra mutlaka yeniden test et. Formattaki küçük değişiklikler bile sonucu değiştirebiliyor. [Makale]

---

## C8. Kanıt seviyeleri ve sınırlar

- **En güvenilir:** [Resmi] ve [Hesap] etiketli bilgiler. Fiyatlar ve parametreler 14 Kasım 2026'da resmi sayfalardan alındı; değişebilir.
- **[Makale] etiketli sayılar:** O makalenin kendi deney koşullarına ait (model, test seti, yıl). Senin işinde aynı oran çıkmayabilir; özellikle eski modellerle (GPT-3.5, GPT-4) yapılan çalışmalar.
- **[Ölçüm] etiketli sayılar:** OpenAI'nin tokenizer'ıyla ölçüldü. Claude'un tokenizer'ı farklı; oranlar benzer, sayılar birebir aynı değil.
- **[Öneri] etiketli maddeler:** Benim sentezim. Doğrudan bir kaynakta yazmıyor; kendi testinle doğrula.
- **Bu dosyayı da bir yapay zeka hazırladı.** Şablonlar bir modelde A/B testinden geçmedi. Önemli bir işte kullanmadan önce bölüm C7'deki gibi sına.

---

## C9. Kaynaklar (erişim: 14 Kasım 2026)

**Resmi dokümanlar:**
- Anthropic, Models overview (fiyatlar, bağlam penceresi) — https://platform.claude.com/docs/en/models/overview
- Anthropic, Prompt caching — https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Anthropic, Effort — https://platform.claude.com/docs/en/build-with-claude/effort
- Anthropic, Reducing latency — https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency
- Anthropic, Using the Messages API (durumsuz API) — https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- Anthropic, Prompting best practices — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Anthropic, Reduce hallucinations — https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
- OpenAI, GPT-5.5 model sayfası — https://developers.openai.com/api/docs/models/gpt-5.5
- OpenAI, Prompt caching — https://developers.openai.com/api/docs/guides/prompt-caching
- OpenAI, Batch API — https://developers.openai.com/api/docs/guides/batch
- OpenAI, Reasoning best practices — https://developers.openai.com/api/docs/guides/reasoning-best-practices

**Makaleler:** Bölüm 6'daki tablo. Önceki dosyalarda doğrulananların (Lost in the Middle, CoVe, Min vd., Zhao vd., Sclar vd., Wharton raporu, Bastani vd., APE, OPRO, IFEval, AI Chains, Many-Shot ICL) tam künyesi Kısım B'nin kaynakçasında.

**Repolar:** Bölüm 6'daki tablo. Kısım A, bölüm A7'deki repolar da geçerli.
