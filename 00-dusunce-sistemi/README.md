# 00 · Düşünce sistemi

Bu klasör repo ağacının tepesidir. Bir iş geldiğinde üç soruyu burada cevaplarsın:
- Hangi dala gideceğim?
- Aracı nereye kuracağım?
- Hangi kaynağa ne kadar güveneceğim?

Aynı klasördeki dosyalar ayrıntıyı verir:
- [yonlendirme.md](yonlendirme.md): bir istek hangi görev kartına gider? Bütün kartların tetikleyici kelimeleri. Otomatik üretilir. Kabuk varsa aynı eşleştirmeyi `araclar/bul.py` tablosuz yapar.
- [protokol-ayrinti.md](protokol-ayrinti.md): rehber protokolünün yalnızca gerektiğinde açılan bölümleri (kart bulunamazsa, görev dağıtımı ve devir, repo seçimi ve edinme merdiveni).
- [gorev-dagitimi.md](gorev-dagitimi.md): Beyin, Okuyucu, Ücretsiz API, Yerel ve Sen rolleri; ortama göre roller; ucuz modelin işi görüp görmeyeceği (pilot); `devret.py` ve devir paketi.
- [model-haritasi.md](model-haritasi.md): model türleri (üretici, kodlayıcı, gömme, görsel, ses), A–D seviyeleri, hangi işe hangi tür ve seviye, ücretsiz sağlayıcılar, güncel sıralama kaynakları.
- [gorev-boyutlandirma.md](gorev-boyutlandirma.md): işi boyutlandırma, model ve effort seçimi, alt ajan kuralı, önbellek isabeti ve ölçümü.
- [baglantilar.md](baglantilar.md): kodlar ve araçlar birbirine nasıl bağlanır? Uçtan uca örnek reçeteler de orada.
- [guven-ve-risk.md](guven-ve-risk.md): güven merdiveni, lisanslar, karantina kuralları ve repo Durum etiketi (§5).

**Hiyerarşi:** `rehber` protokolü → yönlendirme → dalın görev kartı (Araçlar, Alternatifler) → repo KART'ı (Durum) → kod (`belgeler/`, `kaynak/`). Kartı olmayan repolar dalın Raf bölümündedir.

Bu belgeler insan okuması için yazıldı. Modelin her oturumda okuduğu kurallar ayrı ve kısa tutuldu: [global/CEKIRDEK.md](../global/CEKIRDEK.md).

---

## 1. Neye göre kuruldu?

| Dayanak | Ondan ne aldık | Bu repoda nerede |
|---|---|---|
| **Diátaxis** (Procida): belgeleri dört türe ayırır: öğretici, nasıl yapılır, başvuru, açıklama | Her belge türü ayrı yerde durur | Öğretici: [01-ogrenme](../dallar/01-ogrenme/README.md) · Nasıl yapılır: her dalın README'sindeki tarifler · Başvuru: her repo için `KART.md` ve [KATALOG](../dallar/KATALOG.md) · Açıklama: bu klasör ve [rehber/](../rehber/README.md) |
| **Anthropic, "Building effective agents"** (Aralık 2024): en basit çözümle başla. Karmaşıklığı ancak ölçülebilir fayda varsa ekle. Beş iş akışı kalıbı ve otonom ajan | Basamak kuralı (ilke 1), kalıplar | [baglantilar.md §2](baglantilar.md#kaliplar), [04-ajan-otomasyon](../dallar/04-ajan-otomasyon/README.md) |
| **a16z, "Emerging Architectures for LLM Applications"** (Haziran 2023) ve `a16z-infra/llm-app-stack` reposu. Uygulama yığını: veri hattı, gömme, vektör veritabanı, orkestrasyon, model API'si ve barındırma, LLMOps, doğrulama, önbellek | Uygulama geliştiren dalların sırası (06 → 04 → 05 → 10) | [baglantilar.md §1](baglantilar.md#yigin) |
| **Kendi testlerimiz:** 27 reponun 7 ölçütlü puanlaması, 3 halka + 6 katman, doğruluk etiketleri, 141 kaynaklı makale taraması | Halka ve katman alanları, güven merdiveni | [rehber/repo-degerlendirme.md](../rehber/repo-degerlendirme.md), [rehber/makale-taramasi.md](../rehber/makale-taramasi.md) |

---

## 2. Beş ilke

1. **En basitinden başla.** Sıra şöyle:
   - tek iyi prompt
   - prompt + belge (bağlam ya da RAG)
   - sabit adımlı iş akışı
   - otonom ajan

   Bir üst basamağa ancak alttaki ölçülerek yetmediğinde çık. [Anthropic, 2024]
2. **Ölçmeden ekleme.** Her araç token, süre ya da risk getirir. Ölçme araçları:
   - Claude Code'da: `/context` ve claude-hud
   - Uygulamada: LLMOps araçları ([05](../dallar/05-llm-altyapi/README.md)) ve testler ([10](../dallar/10-guvenlik-degerlendirme/README.md))
3. **Aynı işi yapan iki aracı birlikte kurma.** Her dalın README'si alternatifleri gruplar; her gruptan bir tane seç.
4. **Kaynağın kadar güven.** Güven sırası:
   - resmî belge ve hakemli makale
   - bizim sınadığımız repo
   - yıldızı çok olan repo
   - README beyanı

   Ayrıntı: [guven-ve-risk.md](guven-ve-risk.md).
5. **Riskli olan ayrı durur.** Hukuki ya da güvenlik riski olan repolar kopyalanmaz. Onlardan yalnızca bir bağlantı (submodule) ve bir `KART.md` tutulur. Bunlar katman 5'te, yani karantinadadır.

---

## 3. Karar ağacı: hangi dala gidiyorum?

```mermaid
flowchart TD
    S([Ne yapmak istiyorum?]) --> G{Günlük bir iş mi? Yazı, çeviri, özet, tablo, sunum, küçük betik}
    G -->|Evet| D11[11 Günlük işler]
    G -->|Hayır| O{Öğrenmek mi, üretmek mi?}
    O -->|Bir konuyu öğrenmek| D1[01 Öğrenme]
    O -->|Bir iddiayı kaynağından doğrulamak| D2[02 Bilim temelleri]
    O -->|Bir şey üretmek| U{Ne üretiyorum?}
    U -->|Kod, yazılım| D3[03 YZ ile yazılım]
    U -->|Tekrarlayan iş, ajan| D4[04 Ajan ve otomasyon]
    U -->|Yerel model, ince ayar, maliyet izleme| D5[05 LLM altyapısı]
    U -->|Belgelerimle konuşan sistem, veri toplama| D6[06 RAG ve veri]
    U -->|Web sitesi, SEO, pazarlama| D7[07 Web, SEO, pazarlama]
    U -->|Arayüz, görsel, video, ses| D8[08 Tasarım ve medya]
    U -->|Daha iyi prompt, daha az token| D9[09 Prompt ve bağlam]
    D3 & D4 & D5 & D6 & D7 & D8 & D9 --> T[10 Güvenlik ve değerlendirme: yayına almadan önce]
```

Çoğu gerçek iş birden fazla dala dokunur. Örneğin "belgelerimle konuşan asistan" işi 06, 05, 04 ve 10'u birlikte kullanır. Bu birleşimler [baglantilar.md §4](baglantilar.md#receteler)'te reçete olarak yazılı.

---

## 4. Her repo beş eksende tanımlı

| Eksen | Sorduğu soru | Değerler |
|---|---|---|
| **Dal** | Hangi iş için? | 01–10 (bkz. karar ağacı) |
| **Tür** | Nasıl kullanılır? | Okunur: `liste`, `kurs`, `makale`, `olcut`, `prompt` · Kurulur ya da çağrılır: `skill`, `arac`, `kutuphane`, `platform` |
| **Halka** | Nerede yüklenir? | **A** her oturumda (global) · **B** yalnızca o projede · **C** raf: okunur, kurulmaz |
| **Katman** | Hangi sırayla kurulur? (Claude Code araçları için) | 0 ölçüm · 1 çalışma motoru · 2 proje uzmanlığı · 3 sıkıştırma · 4 test · 5 karantina |
| **Arşiv** | Elimizde ne var? | `tam` kodun tamamı · `belge` yalnızca belgeler · `submodul` yalnızca bağlantı |

**Kural:** A halkasında en fazla 4–5 şey olsun. Her eklemeden önce ve sonra `/context` ile ölç.

Bu alanların hepsi [repolar.json](../repolar.json) dosyasında. Bir repoyu başka dala taşımak ya da türünü değiştirmek için orayı düzenle, sonra `.\araclar\guncelle.ps1 -Katalog` çalıştır.

---

## 5. Her iş için genel tarif

1. **Tanımla.** Üç şeyi yaz:
   - Hedef: ne üretilecek?
   - Ölçüt: işin iyi olduğunu neyle anlayacağım?
   - Kısıt: bütçe, gizlilik, lisans ve süre.
2. **Dalı seç** (karar ağacı) ve o dalın README'sindeki tarifi izle.
3. **★ çekirdek repolardan başla.** Kurmadan önce `KART.md` dosyasında üç şeye bak: lisans, son push tarihi, risk.
4. **En basit sürümü kur ve ölç.** Ölçüt sağlanıyorsa dur.
5. **Yetmezse ilerle.** Önce aynı gruptaki alternatife bak, sonra bir üst basamağa çık (ilke 1).
6. **Yayına almadan önce** [10](../dallar/10-guvenlik-degerlendirme/README.md) dalındaki test ve güvenlik adımlarını uygula.
7. **Öğrendiğini yaz.** Yer: repo `KART.md` dosyasının "Değerlendirmemiz" bölümü ya da `rehber/`. Böylece bir sonraki iş sıfırdan başlamaz.

---

## Kaynaklar

- Procida, D. *Diátaxis: a systematic approach to technical documentation authoring.* https://diataxis.fr/
- Schluntz, E. ve Zhang, B. (19 Aralık 2024). *Building effective agents.* Anthropic. https://www.anthropic.com/engineering/building-effective-agents
- Bornstein, M. ve Radovanovic, R. (Haziran 2023). *Emerging Architectures for LLM Applications.* Andreessen Horowitz. https://a16z.com/emerging-architectures-for-llm-applications/ · Repo: https://github.com/a16z-infra/llm-app-stack
- Bu repodaki değerlendirme ve makale taraması: [rehber/](../rehber/README.md)
