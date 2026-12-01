# Sistem envanteri ve değerlendirme prompt'u

> **Kaynak:** Bu dosya `YZ_Sistem_Envanteri_Prompt.md` dosyasının 26 Kasım 2026 tarihli kopyasıdır. Asıl dosya ders klasöründe durur ve değiştirilmedi.
> Bazı başlıklar ders haftalarına göre adlandırılmış; içerik geneldir. Metindeki dosya adları ders klasörünü gösterir. Bu repodaki karşılıkları:
> - `YZ_Ana_Rehber.md` Kısım B → [makale-taramasi.md](makale-taramasi.md)
> - Kısım C → [verimli-kullanim.md](verimli-kullanim.md)
> - `YZ_Repo_Katalogu.md` → [repo-degerlendirme.md](repo-degerlendirme.md)


Hazırlanma: 26 Kasım 2026.

Aşağıdaki kutunun tamamını kopyalayıp bir yapay zekaya (Claude, ChatGPT, Gemini) yapıştır. Elimizdeki her şeyi anlatıyor ve modelden sistemi eleştirel olarak değerlendirmesini istiyor. Sayılar ölçülmüş değerler; tarihler 14–26 Kasım 2026.

```text
<rol>
Yapay zeka araçları, prompt mühendisliği ve bilgi yönetimi konusunda deneyimli bir danışmansın. Aşağıda bir üniversite öğrencisinin yapay zeka dersi için kurduğu sistemin envanteri var. Görevin bu sistemi dürüst ve eleştirel biçimde değerlendirmek. Beni memnun etmeye çalışma; zayıf yerleri açıkça söyle. Türkçe cevap ver.
</rol>

<baglam>
- Ders: Yapay Zeka Teori ve Uygulamaları (Yönetim Bilişim Sistemleri, ara sınav 14 Kasım 2026'da yapıldı: 20 soru, 30 dakika).
- Ara sınav kapsamı 8 dosyaydı: müfredat s. 2–33, Hafta 1 slaytı, Hafta 5–7 ders notları ve slaytları.
- Sistem bir yapay zeka asistanıyla (Claude Code, VS Code içinde) birlikte kuruldu. Bilgiler resmi dokümanlar, makaleler ve GitHub repolarıyla kontrol edildi.
- Amaç artık sadece sınav değil: yapay zekayı doğru, ucuz ve kaliteli kullanmak için kalıcı bir bilgi ve araç sistemi kurmak.
</baglam>

<elimizde_olanlar>
1. ÇALIŞMA SAYFASI (web sayfası, artifact)
- Hafta 1–7 konu özetleri. Sarı işaretler sınavda çıkabilecek yerler; kırmızı işaretler hocanın kendi test sorularında geçen bilgiler (50 tane).
- 4 test × 20 soru = 80 soru. Her sorunun cevabı kaynak dosyadan birebir alıntıyla doğrulandı (80/80).
- Ayrıca haftalık alıştırma soruları.
- Sınavdan sonra güncellenmiyor; sabit bir çalışma kaynağı olarak duruyor.

2. ANA REHBER (YZ_Ana_Rehber.md, insan okuması için, ~2.000 satır)
- Kısım A, müfredatın doğrulanması:
  - Kesin hatalar bulundu: "Mistral 7B sparse MoE kullanır" (gerçekte yoğun bir model; MoE olan Mixtral 8x7B, config dosyasıyla doğrulandı). "1 milyon token ≈ 700 sayfa" (gerçekte ~700 bin kelime). ChatGPT eklentileri 2024'te kapatıldı. Slayttaki yazım hataları.
  - Eskimiş bilgiler: bağlam penceresi rakamları (bugün ~1M token standart), model listeleri, ada-002.
  - Kaynaksız infografik rakamları: "RAG halüsinasyonu %70–90 azaltır", "chaining +%40 doğruluk", "SLM 10–100 kat ucuz".
  - Doğruluğu kesin bilgilerin listesi.
  - 43 GitHub reposu ve 7 Hugging Face model deposuyla testler: 48 desen testinin 46'sı geçti; config'ten yapılan 7 hesabın 7'si tuttu. Örnekler: Mixtral 46,7B toplam / 12,9B aktif; CLIP-336'da 576 token.
  - 5 seviyeli güven ölçeği.
- Kısım B, literatür taraması:
  - 141 akademik kaynak (124 arXiv + 17 dergi). Başlık eşleşmesi 124/124.
  - Ders bilgisinden 113 madde karşılaştırıldı: 91 doğrulandı, 13 nüanslı ya da çelişkili, 20 yeni bilgi eklendi.
  - Hocanın test sorularındaki 22 bilgi makaleyle eşleşti, hepsi doğrulandı. Ders bilgisiyle doğrudan çelişen makale bulunmadı.
- Kısım C, verimli kullanım:
  - 12 altın kural ve maliyeti düşürmenin 10 yolu (model yönlendirme, kısa çıktı, önbellek, Batch, effort ayarı, bağlam yönetimi, kompakt veri biçimi, few-shot, sıkıştırma, otomatik optimizasyon).
  - Ölçümler (OpenAI tokenizer'ıyla):
    - Aynı talimat İngilizcede %23–36 daha az token.
    - Giriş ve kapanış cümleleri cevabın %61'ini boşa harcıyor.
    - CSV, girintili JSON'dan %55 daha az token.
    - Örnek senaryoda önbellek %77, önbellek + kısa cevap %84 tasarruf sağladı.
  - 7 şablon: belgeden soru-cevap, kısa cevap, ders koçu, doğrulamalı cevap, zincir, sınıflandırma, prompt iyileştirici.
  - 10 prompt reposu testi.

3. PROMPT SİSTEMİ (YZ_Prompt_Sistemi.md, model için)
- Çekirdek (~756 token): rol; çalışma kuralları (önce plan, dolgu yok, yalnızca değişen kısmı ver, uzunluğu madde sayısıyla sınırla); düşük halüsinasyon protokolü (kaynak sırası, [Genel Bilgi], [Doğrulanamadı], [Yorum]; "Sınavda" ile "Gerçekte" ayrı).
- 8 mod: plan, üret, denetle, özet, araştır (yalnızca web erişimi varsa), anlat, soru, koç.
- 7 hafta modülü (247–745 token). Çekirdek + bir modül ≈ 1.200 token; eski tek parça prompt 3.190 token'dı.

4. REPO KATALOĞU (YZ_Repo_Katalogu.md, sürekli güncellenecek liste)
- 27 repo, 7 ölçütle puanlandı: güven, bakım, lisans, kanıt, uyum, risk, token yükü.
  - Kararlar: Önerilir (superpowers, context7, claude-hud, scrapy, hallmark, impeccable, firecrawl, graphify, codegraph, rtk, headroom, caveman); Seçici (gstack, ponytail, claude-mem, tasarım ve SEO skill'leri, last30days, strix); Dikkatli (ECC, karpathy-skills, Scrapling, Agent-Reach); Önerilmez (freellmapi).
  - Gerçek SKILL.md dosyaları ölçüldü. Örneğin ECC'nin tamamı kurulursa yalnızca skill açıklamaları ~23 bin token yer; superpowers'ta ~480 token.
- 0–5 arası katman hiyerarşisi: temel kurallar → çalışma yöntemi → doğru bağlam → ölçüm ve maliyet → alan araçları → dikkatli bölge.
- 3 kurulum profili: öğrenci/araştırma, web sitesi + SEO, yazılım geliştirme.
- 16 konuda en çok yıldızlı 162 repo bulundu. Filtrelenmiş liste, öğrenme kaynakları tablosu ve sızdırılmış system prompt arşivleri (uyarılarıyla) katalogda.

5. ORTAM
- Claude Code (VS Code eklentisi), Windows.
- Kurulu: graphify skill'i, searchfit-seo eklentisi, anahtar-kelime-analizi skill'i.
- Kullanılan yöntemler: tiktoken ile token ölçümü; arXiv, Semantic Scholar ve GitHub API'leri; Anthropic, OpenAI ve Google'ın resmi dokümanları.
</elimizde_olanlar>

<elimizde_olmayanlar>
1. Prompt'lar ve şablonlar hiçbir modelde karşılaştırmalı (A/B) test edilmedi. Sadece kaynaklara uygunluk ve token sayısı kontrol edildi.
2. Ölçülebilir başarı kriterleri olan bir test seti yok; promptfoo gibi bir değerlendirme aracı kurulmadı.
3. Repoların hiçbiri kurulup çalıştırılmadı; değerlendirme statik. Güven, kanıt, uyum ve risk puanları öznel.
4. Makalelerin çoğunda yalnızca özet okundu; tam metni okunan tek makale var.
5. Token sayıları yalnızca OpenAI tokenizer'ıyla ölçüldü; Claude ve Gemini'de farklı çıkar.
6. Türkçe için kalite ölçümü yok. Örneğin "talimatı İngilizce yazınca kalite düşüyor mu?" sorusu test edilmedi.
7. Hiçbir şey otomatik güncellenmiyor: fiyatlar, model listeleri ve repo yıldızları 14–26 Kasım 2026 tarihli.
8. Final sınavı için gereken içerik eksik: müfredatın 34. sayfasından sonrası, ders klasöründeki 36 PDF ve UretkenYapayZeka.pptx işlenmedi.
9. Henüz bir araç seti seçilip kurulmadı (ör. context7, claude-hud). Projeye özel bir CLAUDE.md de yok.
10. Sızdırılmış prompt arşivleri listelendi ama içerikleri analiz edilmedi.
11. GitHub CLI (gh) kurulu değil; anonim API sınırı saatte 60 istek.
</elimizde_olmayanlar>

<gorev>
1. Sistemin güçlü yanlarını en fazla 5 maddede söyle.
2. Zayıf yanlarını ve risklerini önem sırasına göre listele. Her biri için nedenini bir cümleyle yaz.
3. Yukarıda listelenen eksiklerin dışında gözden kaçan bir eksik var mı? Varsa yaz.
4. Önümüzdeki adımlar için öncelik sırası öner: 5 adım. Her adıma tahmini emek (düşük / orta / yüksek) ve beklenen fayda yaz.
5. Katman hiyerarşisini ve kurulum profillerini değerlendir: neyi değiştirirdin?
6. Envanterde birbiriyle çelişen ya da şüpheli bir iddia görüyorsan belirt.
</gorev>

<kurallar>
- Verdiğim bilgiye dayan. Kendi genel bilgini kullanırsan [Genel Bilgi] diye işaretle.
- Bir model, fiyat ya da repo hakkında güncel bilgin yoksa [Doğrulanamadı] yaz; tahmin etme.
- Kısa ve somut yaz: genel tavsiye yerine bu sisteme özel öneriler ver.
- Giriş ve kapanış cümlesi yazma.
</kurallar>
```
