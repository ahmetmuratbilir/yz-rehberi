# Yapay zekayı doğru kullanma rehberi

> **Kaynak:** Bu dosya `YZ_Ana_Rehber.md, A5 ve A8` dosyasının 26 Kasım 2026 tarihli kopyasıdır. Asıl dosya ders klasöründe durur ve değiştirilmedi.
> Bazı başlıklar ders haftalarına göre adlandırılmış; içerik geneldir. Metindeki dosya adları ders klasörünü gösterir. Bu repodaki karşılıkları:
> - `YZ_Ana_Rehber.md` Kısım B → [makale-taramasi.md](makale-taramasi.md)
> - Kısım C → [verimli-kullanim.md](verimli-kullanim.md)
> - `YZ_Repo_Katalogu.md` → [repo-degerlendirme.md](repo-degerlendirme.md)

## A5. Yapay zekayı doğru kullanma rehberi

### A5.1 İyi bir promptun 7 parçası

1. **Rol:** Bir cümle yeter, ör. "Sen bir istatistik öğretmenisin." Tonu ayarlar, doğruluğu garanti etmez.
2. **Bağlam ve amaç:** Kim için, ne için, neden? Ör. "Yarın sınavım var, bu kavramı anlamam lazım." Anthropic: talimatın nedenini söylemek daha hedefli cevap getirir.
3. **Görev:** Tek ve net bir fiil: "özetle", "karşılaştır", "10 soru hazırla".
4. **Kısıtlar:** Uzunluk, dil, kaynak ("yalnızca verdiğim metne dayan") ve yapılmayacaklar.
5. **Çıktı formatı:** Tablo mu, madde mi, JSON mu, kaç kelime?
6. **Örnek:** Belirli bir format istiyorsan 3–5 çeşitli örnek ver. Akıl yürüten modellerde önce örneksiz dene.
7. **Kontrol adımı:** Ör. "Bitirmeden önce her iddianın kaynağını kontrol et, kaynağını bulamadığın iddiayı sil."

Ek ipuçları:
- **Uzun metin:** Uzun belgeyi en üste, soruyu en sona koy.
- **Ayırma:** Parçaları etiket veya başlıkla ayır: `<belge>…</belge>`, `<talimat>…</talimat>`.
- **Bağırma:** "MUTLAKA", "ASLA" gibi büyük harfli uyarılar kullanma. Anthropic'e göre yeni modeller talimatlara daha duyarlı ve böyle bir dile aşırı tepki verebiliyor; sakin ve net yaz.
- **Somutluk:** "Daha iyi yap" yerine neyin nasıl daha iyi olacağını söyle.

### A5.2 Halüsinasyona karşı 7 alışkanlık

1. "Emin değilsen 'bilmiyorum' de" iznini açıkça ver.
2. Belgeyle çalışıyorsan önce birebir alıntıları çıkarmasını iste; cevabı yalnızca bu alıntılara dayandırsın.
3. Her iddia için kaynak iste; kaynağını bulamadığı iddiayı silmesini söyle.
4. Aynı soruyu 2–3 kez ya da farklı bir modele sor. Cevaplar tutmuyorsa şüphelen (Best-of-N, self-consistency).
5. Verdiği linkleri gerçekten aç. Kaynaktan bilgi çeken (RAG) profesyonel araçlar bile %17–33 oranında hata yapabiliyor.
6. En riskli yerlere dikkat et: sayılar, tarihler, isimler, alıntılar, kaynakçalar, kanun maddeleri.
7. Kritik kararlarda (sağlık, hukuk, para) son söz insanda: "AI öneri sunar, kararı uzman verir."

### A5.3 Hangi teknik, ne zaman?

| Durum | Kullan |
|---|---|
| Basit, net bir iş | Zero-shot: açık bir talimat |
| Belirli bir format veya üslup | Few-shot: 3–5 örnek |
| Zor akıl yürütme (matematik, mantık, kod) | Düşünme özelliği olan bir model; "adım adım düşün" demeye çoğu zaman gerek yok |
| Çok aşamalı iş, ara sonuçları kontrol etmek istiyorsan | Prompt chaining |
| Güncel ya da sana özel bilgi | RAG: belgeni ver ya da web araması açık bir model kullan |
| Kalıcı üslup veya davranış değişikliği (geliştirici işi) | Fine-tuning |
| Gizlilik, çevrimdışı kullanım, düşük maliyet | Cihazda çalışan küçük model (SLM) |

### A5.4 Ayarlar: 2026 gerçeği

- **Temperature her modelde ayarlanamıyor:** Claude Opus 5.5'te bu ayar yok; OpenAI'de akıl yürütme açıkken gönderilemiyor. Davranışı prompt ile yönlendir.
- **0 garanti değil:** Temperature 0 bile aynı cevabı garanti etmez. Tekrarlanabilirlik gerekiyorsa çıktıyı kaydet.
- **Uygulamalarda görünmüyor:** ChatGPT, Claude ve Gemini uygulamalarında bu ayarları genelde göremezsin. Oradaki asıl kontrol aracın prompt.

### A5.5 Türkçe kullanırken

- Türkçe metin kelime başına ~2–3 token tutuyor, İngilizcede ~1,3. Uzun Türkçe belgelerde maliyeti ve bağlam sınırını buna göre hesapla.
- Teknik terimlerin İngilizcesini de yaz ("temperature", "context window"). Bu, kaynak aramayı ve doğrulamayı kolaylaştırır.

### A5.6 Güvenlik ve gizlilik

- **Hassas veri:** Kişisel ve hassas veriyi (kimlik numarası, sağlık bilgisi, şirket sırrı) yapıştırmadan önce düşün. Kurumunun kurallarına ve KVKK'ya dikkat et.
- **System prompt gizli değildir:** İçine şifre veya API anahtarı koyma (OWASP LLM07: System Prompt Leakage).
- **Prompt injection:** Modelin okuduğu web sayfasına, e-postaya veya PDF'e gizli talimat yerleştirilebilir (OWASP LLM01; Hafta 6'daki "PDF'deki gizli talimat" örneği). E-posta, dosya veya ödeme yetkisi olan ajanlara sınırsız erişim verme.

### A5.7 Ders çalışırken

- Notlarını ver ve "bu notlardan 10 soru sor, her cevabı notlardan birebir alıntıyla göster" de. Çalışma sayfasındaki testler de bu yöntemle hazırlandı.
- "Konuyu bana anlat, sonra ben sana anlatayım, eksiklerimi söyle" de (Feynman yöntemi).
- Modelin cevabı kaynak değildir. Sınavda hocanın kaynağı esastır.
- Okulunun ve dersin yapay zeka kullanım kurallarına uy.

---


## A8. Bu veriler ne kadar "saf"?

**Kısa cevap: Hayır, "saf" (hatasız, mutlak doğru) değil. Ama izlenebilir ve büyük ölçüde doğrulanmış.** Her bilginin yanında kaynağı var; şüphelendiğinde kendin kontrol edebilirsin.

| Güven seviyesi | Ne demek | Örnek | Ne kadar güvenebilirsin |
|---|---|---|---|
| 1. Kod ya da config ile doğrulandı | Resmi dosyada satır birebir bulundu ya da sayı oradan hesaplandı | Mixtral 46,7B / 12,9B; CLIP 576 token; DDPM T = 1000; "a photo of a {c}" | Çok yüksek. Dosya bugün böyle; ileride değişebilir. |
| 2. Birincil kaynakta birebir | Makalenin özeti ya da tam metni aynı şeyi söylüyor | GAN'da 1/2; GPT-3'te 552 tCO₂e; beş temel sorun | Yüksek. Ama bu "makale böyle diyor" demek, bağımsız bir tekrar değil. |
| 3. Birincil kaynakla uyumlu | Kaynak aynı yönde, sayılar deneye özgü | Self-consistency +%17,9; ToT %4 → %74 | Yüksek, ama başka model ya da görevde değişebilir. |
| 4. İkincil kaynak | Haber, hukuk bürosu yorumu, üçüncü taraf listeler | Abonelik fiyatları, güncel SLM listesi, AB yasası ayrıntıları | Orta. Zamanla değişir. |
| 5. Doğrulanamadı | Kaynakta bulunamadı | VAE'nin bulanık çıktısı, uygulama kuralları | Düşük ya da bilinmiyor. |

**Neden "saf" değil?**
1. **Sadece özet okundu.** Makalelerin çoğunda yalnızca özet okundu; tam metni okunan tek makale Patterson vd. (2021).
2. **Makale ≠ evrensel gerçek.** Bir makalenin bulduğu, her durumda doğru demek değil; sonuçlar deney koşullarına ve test setine bağlı.
3. **Literatür çelişkili olabiliyor.** Rol vermek, CoT'nin değeri, uzman ya da genel model gibi konularda çalışmalar birbirini tutmuyor (Kısım B, bölüm B9).
4. **Kaynaklar değişiyor.** Repolar ve dokümanlar güncelleniyor. Örneğin google-research/bert ve mistralai/mistral-inference arşivlenmiş; fiyatlar ve model listeleri hızla eskiyor.
5. **Bu dosyaları bir yapay zeka hazırladı.** Özetleme hatası riski var. Otomatik kontroller bu riski azaltıyor ama sıfırlamıyor:
   - 124 makalenin başlığı beklenenle eşleşti.
   - Test sorularındaki alıntılar kaynakta bulundu.
   - Repo desen testleri yapıldı ve config'lerden hesaplar çıkarıldı.
6. **Halüsinasyon dersinin kendisi bunu söylüyor:** Kaynağa bakmadan hiçbir çıktıya tamamen güvenme. Bu dosyalar da buna dahil.

**Pratik kural:**
- Sınav için müfredat esas.
- Gerçek hayatta seviye 1–2 bilgilere güvenebilirsin.
- Seviye 3–4 bilgileri kullanmadan önce kaynağından kontrol et.

---
