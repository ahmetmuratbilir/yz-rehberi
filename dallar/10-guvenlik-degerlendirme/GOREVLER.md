# 10 · Görev kartları: Güvenlik ve değerlendirme

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k10-1"></a>
## 10.1 · Yayından önce doğrulamak (olgu kontrolü)

- **Tetikleyiciler:** doğru mu kontrol et, yayınlamadan önce bak, fact check, hata var mı, kaynakları kontrol et
- **Boy:** M; sağlık, hukuk ya da para söz konusuysa K
- **Görev dağılımı:**
  - Ücretsiz API: Metindeki iddiaları listeleme; metin gizli değilse.
  - Beyin: Her iddiayı kaynakla doğrulama.
- **Adımlar:**
  1. Metindeki iddiaları listele: sayılar, tarihler, isimler, alıntılar.
  2. Her biri için kaynak bul.
  3. Doğrulanamayanı çıkar ya da [Doğrulanamadı] diye işaretle.
  4. Doğrulamalı cevap şablonunu kullan ([rehber Şablon 4](../../rehber/verimli-kullanim.md)).
- **Araçlar:** [potsawee/selfcheckgpt](./potsawee__selfcheckgpt/KART.md) · [rehber Şablon 4](../../rehber/verimli-kullanim.md)
- **Çıktı:** Tablo: iddia | kaynak | durum.
- **Kontrol:** Tüm sayıların kaynağı var mı?

<a id="k10-2"></a>
## 10.2 · LLM uygulaması için test seti kurmak

- **Tetikleyiciler:** test seti, değerlendirme, eval, kaliteyi ölç, regresyon testi, cevaplar bozuldu mu
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Soruların ve ölçütlerin tasarımı.
  - Ücretsiz API: Test setini ucuz modelde çalıştırarak ön deneme.
- **Adımlar:**
  1. 10–20 gerçek soru yaz. İçinde belgede cevabı olmayan 2 soru, birer Türkçe ve İngilizce örnek ve bir enjeksiyon denemesi olsun.
  2. Her soru için beklenen cevabı ya da kuralı yaz: içermeli, içermemeli, en fazla N kelime.
  3. promptfoo ile çalıştır.
  4. Her prompt ya da model değişikliğinde yeniden çalıştır; mümkünse CI'da.
- **Araçlar:** [promptfoo/promptfoo](./promptfoo__promptfoo/KART.md) · [confident-ai/deepeval](./confident-ai__deepeval/KART.md) · [openai/evals](./openai__evals/KART.md)
- **Alternatifler:** [sylinrl/TruthfulQA](./sylinrl__TruthfulQA/KART.md) · [RUCAIBox/POPE](./RUCAIBox__POPE/KART.md) (görsel modeller) · [vectara/hallucination-leaderboard](./vectara__hallucination-leaderboard/KART.md) · [jlko/semantic_uncertainty](./jlko__semantic_uncertainty/KART.md) · [ifixai-ai/iFixAi](./ifixai-ai__iFixAi/KART.md) · [jeinlee1991/chinese-llm-benchmark](./jeinlee1991__chinese-llm-benchmark/KART.md)
- **Çıktı:** Test dosyası ve ilk sonuç tablosu.
- **Kontrol:** Belgede cevabı olmayan soru ve enjeksiyon denemesi sette var mı?

<a id="k10-3"></a>
## 10.3 · Prompt enjeksiyonu ve güvenlik taraması

- **Tetikleyiciler:** güvenlik testi, jailbreak, prompt injection, saldırıya dayanıklı mı, red team
- **Boy:** L
- **Görev dağılımı:**
  - Beyin: Kapsam, tarama ve bulguların önceliklendirilmesi.
  - Sen: Yazılı izin.
- **Adımlar:**
  1. Yalnızca kendi sistemini ya da yazılı izin aldığın sistemi tara.
  2. OWASP LLM Top 10 kontrol listesini geç ([guven-ve-risk.md](../../00-dusunce-sistemi/guven-ve-risk.md)).
  3. garak ile tarama yap.
  4. Bulguları etkiye göre önceliklendir ve düzeltmeleri yeniden test et.
- **Araçlar:** [NVIDIA/garak](./NVIDIA__garak/KART.md) · [OWASP/www-project-top-10-for-large-language-model-applications](./OWASP__www-project-top-10-for-large-language-model-applications/KART.md) · [Giskard-AI/giskard-oss](./Giskard-AI__giskard-oss/KART.md)
- **Alternatifler:** [fr0gger/Awesome-GPT-Agents](./fr0gger__Awesome-GPT-Agents/KART.md) · [usestrix/strix](./usestrix__strix/KART.md) (Karantina: yalnızca kendi ya da izinli sistemde)
- **Çıktı:** Bulgu tablosu: bulgu | OWASP maddesi | etki | düzeltme.
- **Kontrol:** İzin yazılı mı? Düzeltmeden sonra yeniden test edildi mi?

<a id="k10-4"></a>
## 10.4 · Bir aracı kurmadan önce güvenlik kontrolü

- **Tetikleyiciler:** bu repo güvenli mi, kurayım mı, skill kur, mcp kur, eklenti kur, bu araç zararlı mı
- **Boy:** S
- **Görev dağılımı:**
  - Okuyucu: Kurulum betiklerinin ve hook'ların taranması.
  - Beyin: Karar.
- **Adımlar:**
  1. KART'a bak: lisans, risk notu, son push tarihi.
  2. Kurulum betiklerini ve hook'ları oku. `curl ... | sh` gibi boruyla kabuğa veren komutlarda önce betiği indir ve oku.
  3. Skill ya da MCP ise AI-Infra-Guard ile tara.
  4. Önce ayrı bir klasörde dene.
- **Araçlar:** [Tencent/AI-Infra-Guard](./Tencent__AI-Infra-Guard/KART.md) · [guven-ve-risk.md](../../00-dusunce-sistemi/guven-ve-risk.md)
- **Çıktı:** Kur ya da kurma kararı ve gerekçesi.
- **Kontrol:** Hook'lar ve kurulum betikleri gerçekten okundu mu?

<a id="k10-5"></a>
## 10.5 · Metindeki kişisel verileri ayıklamak (anonimleştirme)

- **Tetikleyiciler:** kişisel veriyi temizle, anonimleştir, kvkk, isimleri gizle, kişisel bilgileri maskele, kişisel veri, maskele, pii
- **Boy:** M
- **Girdi:** Kişisel veri içeren metin ya da tablo.
- **Görev dağılımı:**
  - Yerel: Ayıklama ve maskeleme. Veri bilgisayardan çıkmaz.
  - Beyin: Kuralları yazmak ve örneklemle kontrol etmek.
  - Sen: Hangi verinin kişisel sayılacağına ve saklama süresine karar. Hukuki kapsam (KVKK) için uzmana danış.
- **Adımlar:**
  1. Kişisel veri türlerini listele: ad, e-posta, telefon, T.C. kimlik numarası, IBAN, adres.
  2. Kalıbı belli olanları bir betikle maskele: e-posta, telefon, IBAN, kimlik numarası. `devret.py` içindeki gizli veri kalıpları başlangıç olabilir.
  3. Adlar ve adresler için yerel bir varlık tanıma modeli kullan (openmed; sağlık metninde özellikle).
  4. Her bulguyu `{AD_1}` gibi bir yer tutucuyla değiştir. Eşleme tablosunu yalnızca bilgisayarda sakla.
  5. 20 satırı gözle kontrol et; kaçan veri varsa kuralı genişlet.
  6. Kontrol temizse maskelenmiş metin ücretsiz bir API'ye gidebilir. Dönen çıktıda yer tutucuları bilgisayarda geri yerleştir.
- **Araçlar:** [maziyarpanahi/openmed](../05-llm-altyapi/maziyarpanahi__openmed/KART.md) · [araclar/devret.py](../../araclar/devret.py) (gizli veri kalıpları)
- **Çıktı:** Maskelenmiş metin ve bilgisayarda kalan eşleme tablosu.
- **Kontrol:** Örneklemde kaçan kişisel veri var mı? Eşleme tablosu hiçbir modele gönderilmedi mi?

<a id="k10-6"></a>
## 10.6 · YZ ile üretilen içeriği işaretlemek ya da tespit etmek

- **Tetikleyiciler:** yapay zeka ile mi yazılmış, yapay zeka yazısı mı, yapay zeka tespiti, filigran, watermark, içerik kaynağı, c2pa, yz içeriğini işaretle
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Yöntemi seçmek ve sınırlarını açıklamak.
  - Sen: Yayın politikası.
- **Adımlar:**
  1. Amacı ayır: kendi ürettiğin içeriği mi işaretleyeceksin, başkasının içeriğini mi sınayacaksın?
  2. Kendi metnini işaretlemek: üretim sırasında filigran (SynthID Text). Bunun için modelin üretim adımına erişim gerekir.
  3. Görsel ve video için kaynak bilgisi: C2PA içerik kimliği.
  4. Başkasının metnini sınamak: filigran yoksa güvenilir bir tespit yöntemi yoktur [Genel Bilgi]. "YZ dedektörü" sonucunu yalnızca zayıf bir işaret say.
- **Araçlar:** [google-deepmind/synthid-text](./google-deepmind__synthid-text/KART.md) · [contentauth/c2pa-rs](./contentauth__c2pa-rs/KART.md)
- **Alternatifler:** [jwkirchenbauer/lm-watermarking](./jwkirchenbauer__lm-watermarking/KART.md)
- **Çıktı:** Seçilen yöntem ve sınırları; tek paragraf.
- **Kontrol:** Tespit sonucu tek başına bir kişiyi suçlamak için kullanılmıyor mu?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [morluto/rea](./morluto__rea/KART.md): Karantina: tersine mühendislik aracı; çift kullanımlı
