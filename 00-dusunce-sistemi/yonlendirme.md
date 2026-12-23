# Yönlendirme: hangi iş, hangi görev kartı?

> Otomatik üretilir (`python -I araclar/arsivle.py kartlar`, 2026-12-23). Elle düzenleme; kartları `dallar/<dal>/GOREVLER.md` içinde düzenle.

**Nasıl kullanılır?**

1. İstekteki kelimeleri aşağıdaki tetikleyicilerle eşleştir. Birebir eşleşme gerekmez; anlam yakınlığı yeter.
2. Eşleşen kartın bağlantısını aç ve yalnızca o kartı oku.
3. Birden çok kart eşleşiyorsa ana hedefe en yakın olanı seç; diğerlerini ara adım olarak kullan. Çok dallı işler için [baglantilar.md §4](baglantilar.md#receteler).
4. Hiçbiri eşleşmiyorsa [README.md](README.md) §3 karar ağacıyla dalı seç ve o dalın README sayfasını oku.

59 kart · Boy: S küçük, M orta, L büyük, K kritik ([gorev-boyutlandirma.md](gorev-boyutlandirma.md))

## 01 · Öğrenme

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [01.1 · Yeni bir YZ konusunu öğrenmek](../dallar/01-ogrenme/GOREVLER.md#k01-1) | M | öğrenmek istiyorum, nereden başlamalıyım, yol haritası, kurs öner, llm nasıl çalışır, yapay zeka öğren |
| [01.2 · Bir kavramı anlamak (ders çalışma koçu)](../dallar/01-ogrenme/GOREVLER.md#k01-2) | S | anlamadım, açıklar mısın, kavram, ders çalışıyorum, örnekle anlat, sınava çalışıyorum |
| [01.3 · Yeni araç ve teknikleri taramak](../dallar/01-ogrenme/GOREVLER.md#k01-3) | M | yeni ne var, en iyi araçlar, alternatif bul, awesome listesi, hangi araç var, benzer araç |

## 02 · Bilim temelleri

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [02.1 · Bir iddiayı kaynağıyla doğrulamak](../dallar/02-bilim-temelleri/GOREVLER.md#k02-1) | M | doğru mu, kanıtı var mı, makale var mı, kaynak bul, bu iddia, bilimsel olarak |
| [02.2 · Makale kodunu küçük bir örnekle denemek](../dallar/02-bilim-temelleri/GOREVLER.md#k02-2) | L | makaleyi dene, yeniden üret, reproduce, makale kodunu çalıştır, deney |
| [02.3 · Türkçe metnin token maliyetini ölçmek](../dallar/02-bilim-temelleri/GOREVLER.md#k02-3) | S | kaç token, türkçe pahalı mı, token say, maliyet hesapla, tokenizer |
| [02.4 · Kendi verinle küçük bir model eğitmek](../dallar/02-bilim-temelleri/GOREVLER.md#k02-4) | M | model eğit, tahmin modeli kur, sınıflandırıcı eğit, makine öğrenmesi modeli, aykırı değer bul, anomali tespiti |

## 03 · YZ ile yazılım geliştirme

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [03.1 · Yeni bir projeye YZ kurulumu](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-1) | S | yeni proje, claude code kurulumu, proje başlat, claude.md yaz, init, projeye kit kur |
| [03.2 · Özellik eklemek ya da hata düzeltmek](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-2) | M | özellik ekle, bug, hata var, düzelt, çalışmıyor, refactor, kodu değiştir, er diyagramı, veritabanı şeması, şema tasarla, tablo bağlantısı, migration, sql şeması |
| [03.3 · Büyük bir kod tabanını anlamak](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-3) | M | bu proje nasıl çalışıyor, mimari, kod haritası, nereden başlamalıyım, codebase, kodu anlat, bu kodu anla, kod ne yapıyor |
| [03.4 · Kütüphanenin güncel belgesiyle kod yazmak](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-4) | S | son sürüm, api değişti, kütüphane belgesi, deprecated, bu fonksiyon yok, sürüm farkı |
| [03.5 · Claude Code'da token harcamasını düşürmek](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-5) | S | limit doldu, çok token harcıyor, pahalı, bağlam doldu, context doldu, kotam bitti |
| [03.6 · Bir iş için hazır skill, MCP sunucusu ya da eklenti bulmak](../dallar/03-yz-ile-yazilim/GOREVLER.md#k03-6) | S | mcp sunucusu var mı, hazır skill bul, eklenti bul, plugin bul, bunun için araç var mı, skill öner |

## 04 · Ajan ve otomasyon

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [04.1 · Tekrarlayan bir işi otomatikleştirmek](../dallar/04-ajan-otomasyon/GOREVLER.md#k04-1) | M | otomatikleştir, her gün yapıyorum, her hafta, tekrar eden iş, iş akışı, workflow, zapier, n8n |
| [04.2 · Tarayıcıda iş yaptırmak](../dallar/04-ajan-otomasyon/GOREVLER.md#k04-2) | M | siteye gir, form doldur, tarayıcıda yap, web'de tıkla, otomatik giriş, ekranda işlem |
| [04.3 · Araç kullanan bir ajan kurmak](../dallar/04-ajan-otomasyon/GOREVLER.md#k04-3) | L | ajan kur, agent yap, araç kullansın, kendi kendine yapsın, çok adımlı ajan, asistan bot |
| [04.4 · Düzenli rapor üretmek](../dallar/04-ajan-otomasyon/GOREVLER.md#k04-4) | M | düzenli rapor, haftalık rapor, aylık rapor, bülten, rapor otomatik çıksın, her ay aynı rapor |

## 05 · LLM altyapısı

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [05.1 · Hangi modeli ya da servisi kullanacağına karar vermek](../dallar/05-llm-altyapi/GOREVLER.md#k05-1) | S | hangi model, hangi yapay zeka, ucuz model, model seç, gpt mi claude mu, en iyi model, encoder mı decoder mı, gömme modeli seç |
| [05.2 · Modeli kendi bilgisayarında çalıştırmak](../dallar/05-llm-altyapi/GOREVLER.md#k05-2) | S | yerel model, offline, internetsiz, ollama, gizli veriyle çalış, kendi bilgisayarımda |
| [05.3 · Basit toplu işi ücretsiz API'ye devretmek](../dallar/05-llm-altyapi/GOREVLER.md#k05-3) | M | toplu iş, yüzlerce satır, her satır için, toplu etiketleme, yorumları etiketle, duygu analizi, ücretsiz api, bedava model, kotam yetmiyor |
| [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../dallar/05-llm-altyapi/GOREVLER.md#k05-4) | L | fine-tune, ince ayar, kendi modelimi eğit, modeli eğit, lora, qlora |
| [05.5 · LLM çağrılarını izlemek ve maliyeti ölçmek](../dallar/05-llm-altyapi/GOREVLER.md#k05-5) | M | maliyet takibi, log tut, izleme, observability, ne kadar harcadım, llmops |

## 06 · RAG ve veri

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [06.1 · Belgelerimle konuşan bir asistan (RAG)](../dallar/06-rag-veri/GOREVLER.md#k06-1) | L | belgelerime göre cevap versin, pdf'lerle sohbet, kendi verimle, şirket dokümanları, rag, bilgi bankası |
| [06.2 · Web'den veri toplamak](../dallar/06-rag-veri/GOREVLER.md#k06-2) | M | siteden veri çek, scrape, kazı, crawl, rakip sitesini topla, fiyatları topla, sayfaları indir |
| [06.3 · PDF ya da görüntüden metin çıkarmak](../dallar/06-rag-veri/GOREVLER.md#k06-3) | S | pdf'ten metin, ocr, taranmış belge, fotoğraftaki yazı, görüntüden metin, faturayı oku |
| [06.4 · Bir konuyu kaynaklı derin araştırmak](../dallar/06-rag-veri/GOREVLER.md#k06-4) | L | araştır, derin araştırma, kaynaklı rapor, literatür taraması, piyasa araştırması, karşılaştırmalı inceleme |

## 07 · Web, SEO ve pazarlama

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [07.1 · Anahtar kelime analizi](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-1) | M | anahtar kelime, keyword, kelime araştırması, hangi kelimeleri hedefleyelim, içerik planı |
| [07.2 · Teknik SEO denetimi](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-2) | M | seo denetimi, site neden çıkmıyor, teknik seo, site hızı, indekslenmiyor, audit, sıralama düştü |
| [07.3 · SEO içeriği yazmak](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-3) | M | blog yazısı, içerik yaz, makale yaz, sayfa metni, landing metni, ürün açıklaması |
| [07.4 · Yapılandırılmış veri (schema) eklemek](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-4) | S | schema, json-ld, rich snippet, zengin sonuç, yapılandırılmış veri, yerel işletme bilgisi |
| [07.5 · YZ cevap motorlarında görünürlük (GEO)](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-5) | M | chatgpt'de çıkmak, yapay zeka aramasında görünmek, geo, aeo, ai overview, llm görünürlüğü |
| [07.6 · Rakip analizi](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-6) | M | rakip analizi, rakipler ne yapıyor, rakip karşılaştırması, rakip siteleri |
| [07.7 · Kişiselleştirilmiş toplu e-posta (kampanya)](../dallar/07-web-seo-pazarlama/GOREVLER.md#k07-7) | M | kişiselleştirilmiş e-posta, kampanya metni, müşteri listesi, her müşteriye özel, toplu e-posta, mail merge, bülten gönder |

## 08 · Tasarım ve medya

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [08.1 · Arayüz ya da landing page tasarlamak](../dallar/08-tasarim-medya/GOREVLER.md#k08-1) | M | tasarım yap, arayüz, landing page, web sayfası tasarla, ui, güzel görünsün, ana sayfa |
| [08.2 · Görsel üretmek](../dallar/08-tasarim-medya/GOREVLER.md#k08-2) | M | görsel üret, resim oluştur, illüstrasyon, kapak görseli, stable diffusion, logo taslağı |
| [08.3 · Ses kaydını metne çevirmek](../dallar/08-tasarim-medya/GOREVLER.md#k08-3) | S | ses kaydı, transkript, deşifre, toplantı kaydı, kaydı yazıya dök, videoyu yazıya dök, altyazı çıkar |
| [08.4 · Kısa video üretmek](../dallar/08-tasarim-medya/GOREVLER.md#k08-4) | M | video üret, kısa video, reels, shorts, tanıtım videosu, tiktok videosu |
| [08.5 · Görüntüde nesne bulmak ve görüntü işlemek](../dallar/08-tasarim-medya/GOREVLER.md#k08-5) | M | nesne tespiti, nesneleri say, yolo, kamera görüntüsünde nesne, görüntü işleme yap, fotoğrafta nesne bul, opencv, nesne takibi, insan takibi, kişi sayımı videoda |
| [08.6 · Metni sese çevirmek ya da sesli asistan kurmak](../dallar/08-tasarim-medya/GOREVLER.md#k08-6) | M | seslendirme yap, metni sese çevir, tts, sesli asistan, sesli okuma, konuşma sesi üret |
| [08.7 · Görseli anlamak: görsel arama, etiketleme, görsel soru-cevap](../dallar/08-tasarim-medya/GOREVLER.md#k08-7) | M | benzer görselleri bul, benzer fotoğrafları bul, görsel arama, fotoğrafları etiketle, görselde ne var, resmi açıkla, görselleri sınıflandır, ekran görüntüsünü oku, clip |

## 09 · Prompt ve bağlam

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [09.1 · İyi bir prompt yazmak](../dallar/09-prompt-baglam/GOREVLER.md#k09-1) | S | prompt yaz, prompt hazırla, nasıl sorayım, sistem promptu, talimat yaz, yapay zekaya ne yazayım |
| [09.2 · Prompt'u ölçerek iyileştirmek](../dallar/09-prompt-baglam/GOREVLER.md#k09-2) | M | prompt'u iyileştir, daha iyi cevap, tutarsız cevap, prompt optimizasyonu, prompt test et |
| [09.3 · Uzun bir belgeyi ucuza işlemek](../dallar/09-prompt-baglam/GOREVLER.md#k09-3) | M | uzun belge, büyük dosya, aynı belgeye çok soru, bağlam sınırı, kitap özeti, uzun pdf |
| [09.4 · Sohbet arayüzleri için hazır çekirdek](../dallar/09-prompt-baglam/GOREVLER.md#k09-4) | S | chatgpt'ye ne yapıştırayım, claude.ai proje talimatı, gemini talimatı, özel talimat, custom instructions |

## 10 · Güvenlik ve değerlendirme

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [10.1 · Yayından önce doğrulamak (olgu kontrolü)](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-1) | M | doğru mu kontrol et, yayınlamadan önce bak, fact check, hata var mı, kaynakları kontrol et |
| [10.2 · LLM uygulaması için test seti kurmak](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-2) | M | test seti, değerlendirme, eval, kaliteyi ölç, regresyon testi, cevaplar bozuldu mu |
| [10.3 · Prompt enjeksiyonu ve güvenlik taraması](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-3) | L | güvenlik testi, jailbreak, prompt injection, saldırıya dayanıklı mı, red team |
| [10.4 · Bir aracı kurmadan önce güvenlik kontrolü](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-4) | S | bu repo güvenli mi, kurayım mı, skill kur, mcp kur, eklenti kur, bu araç zararlı mı |
| [10.5 · Metindeki kişisel verileri ayıklamak (anonimleştirme)](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-5) | M | kişisel veriyi temizle, anonimleştir, kvkk, isimleri gizle, kişisel bilgileri maskele, kişisel veri, maskele, pii |
| [10.6 · YZ ile üretilen içeriği işaretlemek ya da tespit etmek](../dallar/10-guvenlik-degerlendirme/GOREVLER.md#k10-6) | M | yapay zeka ile mi yazılmış, yapay zeka yazısı mı, yapay zeka tespiti, filigran, watermark, içerik kaynağı, c2pa, yz içeriğini işaretle |

## 11 · Günlük işler

| Kart | Boy | Tetikleyiciler |
|---|---|---|
| [11.1 · E-posta, dilekçe ya da resmî yazı yazmak](../dallar/11-gunluk-isler/GOREVLER.md#k11-1) | S | e-posta, mail, dilekçe, resmi yazı, mesaj taslağı, cevap metni, metni düzelt, daha profesyonel yap |
| [11.2 · Metin çevirmek](../dallar/11-gunluk-isler/GOREVLER.md#k11-2) | S | çevir, tercüme et, ingilizceye çevir, türkçeye çevir, translate, yerelleştir |
| [11.3 · Bir metni ya da belgeyi özetlemek](../dallar/11-gunluk-isler/GOREVLER.md#k11-3) | S | özetle, özet çıkar, raporu özetle, belgeyi özetle, kısaca anlat, ana fikir ne, bu belgede ne var, madde madde |
| [11.4 · Excel ya da CSV verisini analiz etmek](../dallar/11-gunluk-isler/GOREVLER.md#k11-4) | M | excel, csv, tabloyu analiz et, veri analizi, grafik çiz, pivot, satış verisi, ortalama hesapla |
| [11.5 · Sunum hazırlamak](../dallar/11-gunluk-isler/GOREVLER.md#k11-5) | M | sunum hazırla, slayt, powerpoint, pptx, sunum yap, slide |
| [11.6 · Word ya da PDF belgesi hazırlamak](../dallar/11-gunluk-isler/GOREVLER.md#k11-6) | S | word belgesi, docx, pdf hazırla, belge oluştur, form doldur, pdf birleştir, rapor dosyası |
| [11.7 · Küçük bir otomasyon betiği yazmak](../dallar/11-gunluk-isler/GOREVLER.md#k11-7) | S | script yaz, betik yaz, dosyaları yeniden adlandır, excel dosyalarını birleştir, toplu işlem, klasördeki dosyalar, bilgisayarda otomatik yap |
| [11.8 · Kaynaklı kısa cevap ya da karşılaştırma](../dallar/11-gunluk-isler/GOREVLER.md#k11-8) | S | nedir, hangisi daha iyi, karşılaştır, farkı ne, öner, tavsiye, ne almalıyım, güncel bilgi |
| [11.9 · Özgeçmiş (CV) ve iş başvurusu hazırlamak](../dallar/11-gunluk-isler/GOREVLER.md#k11-9) | S | özgeçmiş, cv, iş başvurusu, başvuru mektubu, motivasyon mektubu, cover letter, linkedin profili |
