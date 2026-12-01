# Repo değerlendirmesi: 27 reponun puanları, halkalar ve katmanlar

> **Kaynak:** Bu dosya `YZ_Repo_Katalogu.md` dosyasının 26 Kasım 2026 tarihli kopyasıdır. Asıl dosya ders klasöründe durur ve değiştirilmedi.
> Bazı başlıklar ders haftalarına göre adlandırılmış; içerik geneldir. Metindeki dosya adları ders klasörünü gösterir. Bu repodaki karşılıkları:
> - `YZ_Ana_Rehber.md` Kısım B → [makale-taramasi.md](makale-taramasi.md)
> - Kısım C → [verimli-kullanim.md](verimli-kullanim.md)
> - `YZ_Repo_Katalogu.md` → [repo-degerlendirme.md](repo-degerlendirme.md)


Hazırlanma: 26 Kasım 2026 · Yıldız sayıları, tarihler ve dosya ölçümleri bu tarihte GitHub'dan alındı.

**Kim için:** Sen ve dersi alan arkadaşların. Yapay zekayla çalışırken hangi aracı neden kuracağına (ya da kurmayacağına) karar vermek için.

> **Önce okumanı istediğim üç şey:**
> 1. **Yıldız sayısı kalite değil.** Bu listedeki birçok repo 2026'da açıldı ve aylar içinde 100 binlerce yıldız aldı. Sızdırılmış prompt arşivleri bile listelerin üst sıralarında.
> 2. **Repolar hızla değişir.** Bu dosya bir anlık fotoğraf. Bu yüzden `YZ_Ana_Rehber.md`'den ayrı tutuluyor.
> 3. **Araçları kurmadım, çalıştırmadım.** Bilgisayarına bilinmeyen kod kurmamak için değerlendirme statik. Ama yalnızca README'ye de bakmadım: her repodaki gerçek SKILL.md, CLAUDE.md ve AGENTS.md dosyalarını indirip token'larını ölçtüm.

---

## 0. Kısa sonuç

- **Herkese önerilen:**
  - claude-hud: ne kadar token harcadığını görmek için.
  - context7: kütüphanelerin güncel dokümanı, yani uydurma API'ye karşı.
- **Kod yazıyorsan:**
  - Çalışma yöntemi için superpowers. Dört skill çerçevesinin en hafifi ve en tutarlısı.
  - Kod bağlamı için zaten kurulu olan graphify ya da codegraph; ikisinden birini kullan.
- **Tasarım:** hallmark ya da impeccable; ikisinden yalnızca birini kur.
- **Veri toplama:** scrapy (olgun ve güvenilir) ya da firecrawl (hazır API).
- **SEO:** Sende zaten searchfit-seo eklentisi ve anahtar-kelime-analizi skill'i var. Bunlardan birini ana araç yap; claude-seo ile geo-seo-claude ancak eksik bir yer kalırsa eklenmeli.
- **Dikkatli kullanılacaklar:** ECC (çok ağır; seçerek kullan), Scrapling ve Agent-Reach (bot korumasını atlatma, platform şartları), strix (yalnızca izinli sistemlerde).
- **Önerilmeyen:** freellmapi (sağlayıcı şartları ve veri gizliliği).
- **Altın kural:** Her kategoriden en fazla bir araç kur. Her skill ve eklenti her oturumda token harcar, ve araçların talimatları birbiriyle çelişebilir.

---

## 1. Nasıl değerlendirdim?

1. **Doğrulama:** Senin verdiğin 28 linkin 27'si farklı (graphify iki kez yazılmış). Hepsinin var olduğunu ve aktif olduğunu GitHub API'siyle doğruladım.
2. **Ölçüm:** Her repodaki bütün dosya listesini çektim. SKILL.md dosyalarını (repo başına en fazla 400 tane) ve kökteki CLAUDE.md ve AGENTS.md dosyalarını indirdim, token'larını ölçtüm (tiktoken o200k, yaklaşık değer).
3. **Karşılaştırma:** README iddialarını `YZ_Ana_Rehber.md`'de doğruladığımız ilkelerle karşılaştırdım.
4. **Keşif:** GitHub'da 16 yapay zeka konusunda en çok yıldızlı repoları aradım (162 farklı repo). Bunları bölüm 6'da filtreleyerek listeledim.

**Puan ölçütleri (her biri 0–5):**

| Ölçüt | 5 ne demek | Nasıl puanlandı |
|---|---|---|
| Güven | Kurum ya da tanınmış geliştirici; uzun geçmiş | Elle, gerekçesi bölüm 5'te |
| Bakım | Son 30 günde güncellenmiş | Otomatik: 30 / 90 / 180 / 365 gün eşikleri |
| Lisans | MIT, Apache ya da BSD | Otomatik: AGPL/GPL 3, belirsiz 2, lisanssız 1 |
| Kanıt | İddiası bağımsız test, makale ya da uzun kullanımla destekli | Elle. Üreticinin kendi ölçümü en fazla 3 alır |
| Uyum | Doğruladığımız ilkelerle örtüşüyor (ölç, önce plan, kaynak önceliği, bağlamı sade tut) | Elle |
| Risk | 5 = düşük risk (hukuki, gizlilik, güvenlik) | Elle |
| Token | Her oturuma eklenen yük az | Otomatik: skill açıklamalarının toplamı (600 / 1.500 / 3.500 / 10.000 token eşikleri). Modele bağlam yüklemeyen araçlar 5. MCP sunucuları da 5 aldı ama **ölçülmedi**: araç adları ve sunucu talimatları yer kaplar; kurduktan sonra `/context` ile ölç. |

**Karar:**

| Karar | Koşul |
|---|---|
| Önerilir | Ortalama ≥ 4 ve risk ≥ 4 |
| Seçici kullan | Ortalama ≥ 3,4 ve risk ≥ 3 |
| Dikkatli | Risk ≥ 2 |
| Önerilmez | Geri kalanlar |

**Token neden önemli?** Claude Code'da her oturumun başında bütün skill'lerin adı ve açıklaması modele yüklenir; skill'in gövdesi ancak kullanıldığında yüklenir. Bu yüzden "Token" puanı açıklamaların toplamına göre verildi. Bu bilgi Anthropic'in skill tasarımından; bu oturumda ayrıca doğrulamadım. Kökteki CLAUDE.md ve AGENTS.md dosyaları ise çoğunlukla repoyu geliştirenler içindir ve senin projene yüklenmez. Karpathy'nin dosyası istisna; o zaten bir CLAUDE.md olarak kullanılmak için yazılmış.

---

## 2. Hiyerarşi: çemberler ve katmanlar

Güncelleme (26 Kasım 2026): Bu bölüm, ilk sürümdeki tek katman tablosunun yerine geldi.
- **Çember**, bir aracın nerede yüklendiğini söyler.
- **Katman**, hangi sırayla kurulacağını söyler.
- Kurulum için `yz-workbench/` kiti kullanılır (README'sine bak).

### 2.1 Üç çember: nerede yüklenir?

| Çember | Ne girer | Token yükü | Nasıl kullanılır |
|---|---|---|---|
| A · Global (her oturumda) | yz-workbench çekirdeği (`~/.claude/CLAUDE.md`'ye bağlanır, ≈389 token) + claude-hud | Düşük; claude-hud'un durum satırı modele gönderilmez | En fazla 4–5 şey. Her eklemeden önce `/context` ile ölç |
| B · Proje profili (yalnızca o klasörde) | Yazılım: superpowers, context7, graphify · Web/SEO: searchfit-seo, anahtar-kelime-analizi, hallmark · Ders: akademik profil + `YZ_Prompt_Sistemi.md` modülleri | Yalnızca o projede | `init-ai.ps1` ile bağlanır. Not: searchfit-seo şu an global kurulu; `/plugin` ile globalde kapatıp sadece SEO projelerinde açman gerekir |
| C · Referans rafı (hiç yüklenmez) | scrapy, firecrawl, promptfoo, LLMLingua, kurslar, 162 keşif reposu, sızdırılmış prompt arşivleri | Sıfır | Okunur ya da kodda paket olarak kullanılır |

### 2.2 Katmanlar: hangi sırayla kurulur?

| Katman | Rol | Ne | Kural |
|---|---|---|---|
| 0 · Anayasa ve ölçüm | Temel davranış ve görünürlük | yz-workbench çekirdeği + **claude-hud** | İlk kurulacak ikili: araç eklemeden önce harcamayı gör |
| 1 · Çalışma motoru | Plan, test, doğru bağlam | **superpowers** + **context7** + **graphify** (zaten kurulu) | gstack, ECC, ponytail ve codegraph bunlarla birlikte kurulmaz; aynı işi yaparlar |
| 2 · Proje uzmanlığı | Alana özel yetenek | Web/SEO: searchfit-seo + hallmark · Ders: akademik profil | Global değil, yalnızca proje klasöründe |
| 3 · Sıkıştırma (isteğe bağlı) | Token kesme | rtk (kod) ya da headroom (log, JSON, RAG); caveman yalnızca terminal işinde | claude-hud ile en az bir hafta ölçmeden kurma |
| 4 · Kalite ve test | Prompt'ları gerçekten ölçmek | promptfoo: dışarıdan çalışır, modelin bağlamına girmez | Ücretsiz katmanı olan bir API'yle 10 soruluk Türkçe–İngilizce çekirdek testi. Sağlayıcının güncel şartlarını kontrol et |
| 5 · Karantina | Hukuki ya da güvenlik riski | strix, Scrapling, Agent-Reach, claude-mem · **freellmapi elenir** | Yalnızca izinli ve ayrı bir ortamda, elle |

---

## 3. Kurulum profilleri

**Öğrenci / araştırma** (kod yazmadan yapay zeka kullanan)
- `YZ_Prompt_Sistemi.md` (çekirdek + ilgili hafta modülü).
- Öğrenme kaynakları (bölüm 7): generative-ai-for-beginners, LLMs-from-scratch, Prompt-Engineering-Guide.
- Claude Code kullanıyorsan: claude-hud.
- Gündem araştırması için last30days. Unutma, kaynakları sosyal medya.

**Web sitesi + SEO**
- SEO: mevcut searchfit-seo eklentisi ve anahtar-kelime-analizi skill'i. Eksik kalırsa claude-seo ya da geo-seo-claude'dan yalnızca biri.
- Rakip ve içerik verisi: firecrawl ya da scrapy, robots.txt kurallarına uyarak.
- Tasarım: hallmark.
- Ölçüm: claude-hud.

**Yazılım geliştirme**
- Yöntem: superpowers.
- Bağlam: context7 ve graphify (ya da codegraph).
- Maliyet: claude-hud ve rtk.
- Test: promptfoo (`YZ_Ana_Rehber.md`, Kısım C7).
- Güvenlik: strix, yalnızca kendi uygulamanda.

---

## 4. Puan tablosu (27 repo)

| Kategori | Repo | Tür | Güven | Bakım | Lisans | Kanıt | Uyum | Risk | Token | **Ort.** | Karar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 Çalışma yöntemi | [obra/superpowers](https://github.com/obra/superpowers) | Skill | 4 | 5 | 5 | 3 | 5 | 5 | 5 | **4.6** | Önerilir |
| 1 Çalışma yöntemi | [garrytan/gstack](https://github.com/garrytan/gstack) | Skill | 4 | 5 | 5 | 3 | 3 | 4 | 3 | **3.9** | Seçici kullan |
| 1 Çalışma yöntemi | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Skill | 2 | 5 | 5 | 2 | 4 | 4 | 4 | **3.7** | Seçici kullan |
| 1 Çalışma yöntemi | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Skill | 3 | 5 | 5 | 3 | 2 | 3 | 1 | **3.1** | Dikkatli |
| 1 Çalışma yöntemi | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | CLAUDE.md | 2 | 2 | 1 | 2 | 5 | 3 | 5 | **2.9** | Dikkatli |
| 2 Token ve maliyet | [jarrodwatts/claude-hud](https://github.com/jarrodwatts/claude-hud) | Araç | 3 | 5 | 5 | 4 | 5 | 5 | 5 | **4.6** | Önerilir |
| 2 Token ve maliyet | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | Araç | 3 | 5 | 5 | 3 | 4 | 4 | 5 | **4.1** | Önerilir |
| 2 Token ve maliyet | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Araç | 3 | 5 | 5 | 3 | 3 | 4 | 5 | **4.0** | Seçici kullan* |
| 2 Token ve maliyet | [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | Araç | 3 | 5 | 5 | 2 | 4 | 4 | 5 | **4.0** | Önerilir |
| 3 Doğru bağlam | [upstash/context7](https://github.com/upstash/context7) | MCP | 5 | 5 | 5 | 3 | 5 | 4 | 5 | **4.6** | Önerilir |
| 3 Doğru bağlam | [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | MCP | 3 | 5 | 5 | 3 | 4 | 4 | 5 | **4.1** | Önerilir |
| 3 Doğru bağlam | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Skill | 3 | 5 | 5 | 3 | 4 | 4 | 5 | **4.1** | Önerilir |
| 3 Doğru bağlam | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Araç | 3 | 5 | 5 | 2 | 2 | 3 | 5 | **3.6** | Seçici kullan |
| 4 Tasarım | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Skill | 4 | 5 | 5 | 3 | 4 | 5 | 5 | **4.4** | Önerilir |
| 4 Tasarım | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Skill | 4 | 5 | 5 | 3 | 4 | 5 | 3 | **4.1** | Önerilir |
| 4 Tasarım | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Skill | 3 | 5 | 5 | 2 | 3 | 5 | 4 | **3.9** | Seçici kullan |
| 4 Tasarım | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Skill | 2 | 5 | 5 | 2 | 3 | 5 | 5 | **3.9** | Seçici kullan |
| 5 Araştırma ve veri | [scrapy/scrapy](https://github.com/scrapy/scrapy) | Kütüphane | 5 | 5 | 5 | 5 | 4 | 4 | 5 | **4.7** | Önerilir |
| 5 Araştırma ve veri | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | API | 4 | 5 | 3 | 4 | 4 | 4 | 5 | **4.1** | Önerilir |
| 5 Araştırma ve veri | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Skill | 3 | 5 | 5 | 2 | 3 | 4 | 5 | **3.9** | Seçici kullan |
| 5 Araştırma ve veri | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | Kütüphane | 3 | 5 | 5 | 3 | 3 | 2 | 5 | **3.7** | Dikkatli |
| 5 Araştırma ve veri | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Araç | 2 | 5 | 5 | 2 | 2 | 2 | 5 | **3.3** | Dikkatli |
| 6 Pazarlama ve SEO | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Skill | 3 | 5 | 5 | 2 | 3 | 5 | 3 | **3.7** | Seçici kullan |
| 6 Pazarlama ve SEO | [zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) | Skill | 2 | 5 | 5 | 2 | 3 | 5 | 4 | **3.7** | Seçici kullan |
| 6 Pazarlama ve SEO | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Skill | 3 | 5 | 5 | 2 | 3 | 5 | 2 | **3.6** | Seçici kullan |
| 7 Güvenlik | [usestrix/strix](https://github.com/usestrix/strix) | Araç | 4 | 5 | 5 | 3 | 3 | 3 | 5 | **4.0** | Seçici kullan |
| 8 Model erişimi | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | API | 2 | 5 | 5 | 2 | 2 | 1 | 5 | **3.1** | Önerilmez |

---

## 5. Repo repo değerlendirme

### 1 Çalışma yöntemi

**[obra/superpowers](https://github.com/obra/superpowers)** · Önerilir (4.6) · ★326.595 · son güncelleme 2026-11-24 · lisans MIT · 14 skill, açıklamalar ≈479 token
- Ne yapar: Ajana yazılım geliştirme yöntemi kazandırır: beyin fırtınası, plan, test önce (TDD), inceleme. 14 skill.
- Değerlendirme: Hafif (açıklamalar ≈480 token). Plan ve test disiplini, doğruladığımız ilkelerle örtüşüyor. Katman 1 için ilk tercih.

**[garrytan/gstack](https://github.com/garrytan/gstack)** · Seçici kullan (3.9) · ★142.663 · son güncelleme 2026-11-25 · lisans MIT · 75 skill, açıklamalar ≈3.046 token
- Ne yapar: Claude Code'u sanal bir mühendislik ekibine çevirir: CEO, tasarımcı, QA, güvenlik rolleri. 75 skill.
- Değerlendirme: Skill gövdeleri ağır (medyan ≈5.800 token). Büyük projeler için; superpowers ile birlikte kurma.

**[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)** · Seçici kullan (3.7) · ★198.714 · son güncelleme 2026-11-22 · lisans MIT · 13 skill, açıklamalar ≈769 token
- Ne yapar: "En az kodu yazan kıdemli geliştirici" tarzı: gereksiz kod yazdırmaz. 13 skill.
- Değerlendirme: Haziran 2026'da açılıp 198 bin yıldız alması olağandışı. "−%45 token" iddiası kendi testi.

**[affaan-m/ECC](https://github.com/affaan-m/ECC)** · Dikkatli (3.1) · ★310.724 · son güncelleme 2026-11-23 · lisans MIT · 400 skill, açıklamalar ≈22.938 token
- Ne yapar: Dev bir paket: 400'den fazla skill, 454 komut, 311 ajan, bellek ve güvenlik.
- Değerlendirme: Hepsi kurulursa yalnızca skill açıklamaları ≈23.000 token yer. README sahte kopyalara karşı uyarıyor: yalnızca resmi repodan kur. Tamamını değil, seçerek kullan.

**[multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)** · Dikkatli (2.9) · ★235.709 · son güncelleme 2026-04-20 · lisans yok · 1 skill, açıklamalar ≈46 token
- Ne yapar: Karpathy'nin LLM kodlama hatalarına dair gözlemlerinden tek bir CLAUDE.md (≈520 token).
- Değerlendirme: Lisansı yok: metni kopyalamak hukuken belirsiz. Fikirlerini kendi cümlelerinle çekirdeğe ekle. 7 aydır güncellenmiyor.

### 2 Token ve maliyet

**[jarrodwatts/claude-hud](https://github.com/jarrodwatts/claude-hud)** · Önerilir (4.6) · ★29.301 · son güncelleme 2026-11-23 · lisans MIT · 1 skill, açıklamalar ≈64 token
- Ne yapar: Claude Code'un durum satırında bağlam kullanımını, limitleri, aktif araçları ve ajanları gösterir.
- Değerlendirme: Durum satırı modele gönderilmez. "Önce ölç" ilkesinin aracı. Herkese önerilir.

**[headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom)** · Önerilir (4.1) · ★80.866 · son güncelleme 2026-11-25 · lisans Apache-2.0 · 2 skill, açıklamalar ≈154 token
- Ne yapar: Araç çıktısı, log, JSON ve RAG parçalarını LLM'e gitmeden sıkıştırır.
- Değerlendirme: Kısım C2.9'daki LLMLingua tarzı sıkıştırmanın ürünleşmiş hâli. "Proof" bölümü var ama bağımsız test değil.

**[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)** · Seçici kullan (formül 4,0 veriyor ama elle düşürüldü: "kısa ama tam cümle" ilkemizle çelişiyor; yalnızca kod ve terminal işinde kullan) · ★122.858 · son güncelleme 2026-11-24 · lisans Apache-2.0 · 28 skill, açıklamalar ≈1.412 token
- Ne yapar: Cevapları ve araç çıktılarını kısaltan bir skill ve yerel proxy.
- Değerlendirme: Açık bir test (Terminal-Bench) kullanıyor ama ölçümü kendisi yapmış. Çıktı kısaltma en büyük kaldıraç; "mağara adamı dili" ise öğrenme metninde okunurluğu düşürür.

**[rtk-ai/rtk](https://github.com/rtk-ai/rtk)** · Önerilir (4.0) · ★87.840 · son güncelleme 2026-11-25 · lisans Apache-2.0 · 12 skill, açıklamalar ≈656 token
- Ne yapar: Terminal komutlarının çıktısını modele gitmeden sıkıştıran tek dosyalık bir proxy.
- Değerlendirme: "%60–90 tasarruf" iddiası kendi ölçümü. Kodlama ajanlarında anlamlı.

### 3 Doğru bağlam

**[upstash/context7](https://github.com/upstash/context7)** · Önerilir (4.6) · ★65.471 · son güncelleme 2026-11-25 · lisans MIT · 10 skill, açıklamalar ≈976 token
- Ne yapar: Kütüphanelerin güncel dokümanını ajana getiren MCP sunucusu.
- Değerlendirme: Uydurma API ve eski kod örneği sorununa doğrudan çözüm. Sorgular Upstash'in servisine gider.

**[colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)** · Önerilir (4.1) · ★78.706 · son güncelleme 2026-11-23 · lisans MIT · 2 skill, açıklamalar ≈144 token
- Ne yapar: Kodu önceden indeksleyen ve kod değiştikçe güncellenen anlamsal kod grafiği.
- Değerlendirme: Ajanın sadece ilgili kodu okumasını sağlar, yani bağlamı küçültür. graphify ile aynı işi yapar; birini seç.

**[Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)** · Önerilir (4.1) · ★153.376 · son güncelleme 2026-11-25 · lisans Apache-2.0
- Ne yapar: Kodu, dokümanları, SQL şemalarını ve PDF'leri sorgulanabilir bir bilgi grafiğine çevirir.
- Değerlendirme: Sende zaten kurulu. Yalnızca kod değil, PDF ve dokümanlar için de kullanılabilir.

**[thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)** · Seçici kullan (3.6) · ★119.764 · son güncelleme 2026-11-25 · lisans Apache-2.0 · 47 skill, açıklamalar ≈2.857 token
- Ne yapar: Oturumlar arası bellek: ajanın yaptığı her şeyi kaydeder, yapay zekayla sıkıştırır, sonraki oturumlara ekler.
- Değerlendirme: Her şeyi kaydettiği için gizlilik riski var. Otomatik eklenen bağlam modeli gereksiz bilgiyle doldurabilir; sıkıştırma da ek model çağrısı demek.

### 4 Tasarım

**[Nutlope/hallmark](https://github.com/Nutlope/hallmark)** · Önerilir (4.4) · ★61.086 · son güncelleme 2026-11-11 · lisans MIT · 1 skill, açıklamalar ≈59 token
- Ne yapar: "Yapay zeka yapımı gibi görünmeyen" tasarım skill'i; sonucu gerçek tarayıcıda kontrol eder.
- Değerlendirme: Together AI yapımı. Çok hafif (açıklama ≈60 token). Tasarım için ilk tercih.

**[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** · Önerilir (4.1) · ★116.884 · son güncelleme 2026-11-25 · lisans Apache-2.0 · 27 skill, açıklamalar ≈2.847 token
- Ne yapar: Tasarım kelime dağarcığı: polish, bolder, critique ve audit komutları (27 skill).
- Değerlendirme: Deneyimli bir geliştiricinin (Paul Bakaus) projesi; inceleme komutları iyi.

**[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** · Seçici kullan (3.9) · ★154.202 · son güncelleme 2026-11-25 · lisans MIT · 13 skill, açıklamalar ≈1.038 token
- Ne yapar: Çok platformlu UI/UX tasarım bilgisi veren skill paketi (13 skill).
- Değerlendirme: Kapsamlı ama ağır; diğer tasarım skill'leriyle çakışır.

**[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)** · Seçici kullan (3.9) · ★121.556 · son güncelleme 2026-11-25 · lisans MIT · 1 skill, açıklamalar ≈238 token
- Ne yapar: Sanat yönetimi, referans görsel ve tarayıcı kontrolüyle "jenerik olmayan" sayfa üretir.
- Değerlendirme: Tek skill ama gövdesi ≈8.200 token. "Zevk" ölçülemez; sonuç öznel.

### 5 Araştırma ve veri

**[scrapy/scrapy](https://github.com/scrapy/scrapy)** · Önerilir (4.7) · ★65.623 · son güncelleme 2026-11-25 · lisans BSD-3-Clause
- Ne yapar: 2010'dan beri gelişen olgun Python tarama ve kazıma çatısı.
- Değerlendirme: En güvenilir temel. robots.txt kurallarına ve site şartlarına uy.

**[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)** · Önerilir (4.1) · ★210.011 · son güncelleme 2026-11-25 · lisans AGPL-3.0 · 5 skill, açıklamalar ≈415 token
- Ne yapar: Web'de arama, sayfa kazıma ve 550'den fazla veri sağlayıcısı için tek API.
- Değerlendirme: AGPL lisanslı: kendi sunucunda servis olarak sunarsan kaynak kodu paylaşma yükümlülüğü doğar. Site kurallarına uy.

**[mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)** · Seçici kullan (3.9) · ★75.088 · son güncelleme 2026-11-25 · lisans MIT · 1 skill, açıklamalar ≈18 token
- Ne yapar: Bir konuyu son 30 günde Reddit, X, YouTube, HN ve Polymarket üzerinden araştırıp özetler.
- Değerlendirme: "Gündemde ne konuşuluyor" sorusu için iyi. Doğrulama için değil, çünkü kaynakları sosyal medya.

**[D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling)** · Dikkatli (3.7) · ★105.787 · son güncelleme 2026-11-25 · lisans BSD-3-Clause · 1 skill, açıklamalar ≈76 token
- Ne yapar: Hızlı istek, gizli (stealth) tarayıcı ve proxy rotasyonuyla web kazıma.
- Değerlendirme: Bot korumasını atlatma özellikleri hukuki risk ve site şartlarına aykırılık demek. Yalnızca izinli kaynaklarda kullan.

**[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)** · Dikkatli (3.3) · ★114.724 · son güncelleme 2026-11-24 · lisans MIT · 1 skill, açıklamalar ≈207 token
- Ne yapar: X, Reddit, YouTube ve Xiaohongshu'yu API ücreti olmadan okur.
- Değerlendirme: Platform şartlarına takılabilir; oturum çerezi gerektirebilir. Bizim kaynak sıralamamızda sosyal medya en zayıf kanıt.

### 6 Pazarlama ve SEO

**[AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)** · Seçici kullan (3.7) · ★32.422 · son güncelleme 2026-11-25 · lisans MIT · 40 skill, açıklamalar ≈3.035 token
- Ne yapar: Teknik SEO, E-E-A-T, şema ve GEO/AEO denetimi (40 skill, 24 ajan).
- Değerlendirme: Sende zaten searchfit-seo eklentisi ve anahtar-kelime-analizi skill'i var; çakışır. Birini seç.

**[zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude)** · Seçici kullan (3.7) · ★11.859 · son güncelleme 2026-11-25 · lisans MIT · 16 skill, açıklamalar ≈961 token
- Ne yapar: Yapay zeka aramaları (ChatGPT, Perplexity, AI Overviews) için GEO odaklı SEO (16 skill).
- Değerlendirme: "AI aramada görünürlük" iddiaları ölçülmesi zor bir alan.

**[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)** · Seçici kullan (3.6) · ★62.647 · son güncelleme 2026-11-25 · lisans MIT · 53 skill, açıklamalar ≈4.442 token
- Ne yapar: Dönüşüm optimizasyonu, metin yazarlığı, SEO ve analitik skill'leri (53 skill).
- Değerlendirme: Açıklamalar ≈4.400 token; sadece gereken skill'leri kur.

### 7 Güvenlik

**[usestrix/strix](https://github.com/usestrix/strix)** · Seçici kullan (4.0) · ★77.596 · son güncelleme 2026-11-25 · lisans Apache-2.0 · 9 skill, açıklamalar ≈1.211 token
- Ne yapar: Uygulamandaki açıkları bulan otonom yapay zeka sızma testi aracı.
- Değerlendirme: Yalnızca kendi ya da yazılı izin aldığın sistemlerde kullan.

### 8 Model erişimi

**[tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi)** · Önerilmez (3.1) · ★58.362 · son güncelleme 2026-11-25 · lisans MIT
- Ne yapar: 87 sağlayıcının ücretsiz kotalarını tek bir uç noktada toplar.
- Değerlendirme: Sağlayıcı şartlarına aykırı olabilir. Verin, eğitim için kullanabilecek ücretsiz servislere gider. Önerilmez; sağlayıcıların resmi ücretsiz katmanlarını tek tek kullan.


---

## 6. Yapay zekanın her alanından popüler repolar

**Nasıl seçildi:**
- GitHub'da 16 konu etiketinde (llm, ai-agents, rag, mcp, claude-code, machine-learning, fine-tuning, stable-diffusion, llm-evaluation vb.) 5.000'den fazla yıldızı olan repolar yıldıza göre arandı.
- Tekrar edenler, bölüm 4'teki 27 repo, arşivlenmiş ya da 12 aydır güncellenmeyenler ve aşağıdaki hariç tutulanlar çıkarıldı. Her konudan en fazla 8 repo kaldı.
- **Bu listedeki repolar puanlanmadı.** Kurmadan önce bölüm 1'deki ölçütlerle kendin değerlendir.

**Genel LLM ve çalıştırma**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 266.120 | MIT | The agent that grows with you |  |
| [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | 188.195 | NOASSERTION | AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to  | Lisans karışık (NOASSERTION) |
| [ollama/ollama](https://github.com/ollama/ollama) | 188.136 | MIT | Get up and running with Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. |  |
| [f/prompts.chat](https://github.com/f/prompts.chat) | 178.523 | NOASSERTION | f.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free a | Rol odaklı topluluk promptları; ölçüm yok (Kısım C6) |
| [huggingface/transformers](https://github.com/huggingface/transformers) | 169.329 | Apache-2.0 | 🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in  |  |
| [langgenius/dify](https://github.com/langgenius/dify) | 161.907 | NOASSERTION | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborativ |  |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | 159.568 | NOASSERTION | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) |  |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 149.996 | MIT | The agent engineering platform. |  |

**Prompt**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 124.217 | MIT | 21 Lessons, Get Started Building with Generative AI  |  |
| [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 80.372 | MIT | 🐙 Guides, papers, lessons, notebooks and resources for prompt engineering, context engineering, |  |
| [blader/humanizer](https://github.com/blader/humanizer) | 73.583 | MIT | Agent skill that removes signs of AI-generated writing from text |  |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 58.555 | NOASSERTION | Academic Research Skills for Claude Code: research → write → review → revise → finalize |  |
| [linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer) | 42.501 | NOASSERTION | An AI prompt optimizer for writing better prompts and getting better AI results. |  |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 41.564 | MIT | Community-contributed instructions, agents, skills, and configurations to help you make the mos |  |
| [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | 39.029 | MIT | 你想蒸馏的下一个员工，何必是同事。蒸馏任何人的思维方式——心智模型、决策启发式、表达DNA。Distill how anyone thinks. |  |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 37.851 | NOASSERTION | 🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill |  |

**Ajanlar**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 287.059 | MIT | DeepSeek Harness: Everything is a Plugin. |  |
| [stablyai/orca](https://github.com/stablyai/orca) | 137.954 | MIT | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Code | Dikkat: abonelikle bot filosu, abonelik şartlarına takılabilir |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 122.072 | MIT | Open-source Python library for AI browser agents, plus Browser Use Cloud: stealth browsers and  |  |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 117.047 | MIT | The open-source app everyone uses to manage agents at work |  |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 109.117 | Apache-2.0 | An open-source AI agent that brings the power of Gemini directly into your terminal. |  |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 99.911 | Apache-2.0 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram typ |  |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 94.712 | Apache-2.0 | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew in |  |

**RAG ve belge**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 145.710 | Apache-2.0 | 100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source. |  |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 93.216 | Apache-2.0 | Turn any PDF or image document into structured data for your AI. A powerful, lightweight OCR to |  |
| [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) | 87.951 | NOASSERTION | 📚 《从零开始构建智能体》——从零开始的智能体原理与实践教程 | Çince |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 87.907 | Apache-2.0 | Official Crawl4AI Cloud: a hosted web scraping, extraction, and search API for AI agents. Free  |  |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 69.477 | Apache-2.0 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context  |  |
| [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 68.644 | MIT | Stop renting your intelligence. Own it with AnythingLLM. Everything you need for a powerful loc |  |
| [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 62.769 | Apache-2.0 | DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/. |  |
| [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book) | 59.939 | Apache-2.0 | 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码 | Çince |

**MCP ve otomasyon**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [morluto/rea](https://github.com/morluto/rea) | 478.452 | MIT | Reverse engineer anything with agents, from app behavior down to native binaries. | Dikkat: tersine mühendislik aracı (çift kullanımlı); yıldız sayısı olağandışı |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 212.138 | NOASSERTION | Fair-code workflow automation platform with native AI capabilities. Combine visual building wit | Fair-code lisans: ticari kullanımda sınırlar var |
| [farion1231/cc-switch](https://github.com/farion1231/cc-switch) | 157.161 | MIT | A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness |  |
| [ruvnet/RuView](https://github.com/ruvnet/RuView) | 105.186 | MIT | π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitorin |  |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 98.509 | MIT | A collection of MCP servers. |  |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | 91.189 | AGPL-3.0 | Real-time global intelligence dashboard. AI-powered news aggregation, geopolitical monitoring,  |  |

**Claude Code**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 120.427 | MIT | Production-grade engineering skills for AI coding agents. |  |

**Makine öğrenmesi**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 201.829 | Apache-2.0 | An Open Source Machine Learning Framework for Everyone |  |
| [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | 109.052 | NOASSERTION | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step |  |
| [pytorch/pytorch](https://github.com/pytorch/pytorch) | 105.757 | NOASSERTION | Tensors and Dynamic neural networks in Python with strong GPU acceleration |  |
| [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 92.484 | MIT | 12 weeks, 26 lessons, 52 quizzes, classic Machine Learning for all |  |
| [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85.234 | Apache-2.0 | Course to get into Large Language Models (LLMs) with roadmaps and Colab notebooks. |  |
| [Developer-Y/cs-video-courses](https://github.com/Developer-Y/cs-video-courses) | 84.991 | — | List of Computer Science courses with video lectures. |  |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 80.128 | MIT | Learn AI Engineering! Learn it. Build it. Ship it for others. |  |
| [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) | 77.662 | Apache-2.0 | Tesseract Open Source OCR Engine (main repository) |  |

**Derin öğrenme**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | 165.389 | AGPL-3.0 | Stable Diffusion web UI |  |
| [opencv/opencv](https://github.com/opencv/opencv) | 91.733 | Apache-2.0 | Open Source Computer Vision Library |  |
| [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations) | 67.796 | MIT | 🧑‍🏫 60+ Implementations/tutorials of deep learning papers with side-by-side notes 📝; including  |  |
| [keras-team/keras](https://github.com/keras-team/keras) | 64.452 | Apache-2.0 | Deep Learning for humans |  |
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 63.751 | AGPL-3.0 | Ultralytics YOLO27, YOLO26, YOLO11, YOLOv8 — object detection, instance segmentation, semantic  |  |
| [CorentinJ/Real-Time-Voice-Cloning](https://github.com/CorentinJ/Real-Time-Voice-Cloning) | 60.253 | NOASSERTION | Clone a voice in 5 seconds to generate arbitrary speech in real-time |  |

**Üretken YZ**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | 156.947 | MIT | Langflow is a powerful tool for building and deploying AI-powered agents and workflows. |  |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 129.092 | MIT | Composable, accessible components with thoughtful defaults. Build your own component library wi | YZ değil; arayüz bileşenleri, tasarım skill'leriyle sık kullanılır |
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 80.978 | MIT | 18 Lessons to Get Started Building AI Agents |  |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 45.420 | MIT | Build resilient agents. |  |
| [lyogavin/airllm](https://github.com/lyogavin/airllm) | 43.427 | Apache-2.0 | AirLLM 2.8T LLM inference with single 4GB GPU |  |
| [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | 38.218 | NOASSERTION | Open-source LLM knowledge platform: turn raw documents into a queryable RAG, an autonomous reas |  |
| [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) | 36.302 | MIT | Uncensored AI Image & Video Generator — Free AI image & video generation studio with 800+ model |  |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 35.796 | MIT | Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the off |  |

**Görüntü ve video üretimi**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 148.618 | GPL-3.0 | The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface |  |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 83.336 | AGPL-3.0 | World's first open-source, agentic video production system. 12 production pipelines, 100+ tools |  |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | 80.252 | Apache-2.0 | Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1 |  |
| [mudler/LocalAI](https://github.com/mudler/LocalAI) | 50.544 | MIT | LocalAI is the open-source AI engine. Run any model - LLMs, vision, voice, image, video - on an |  |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | 34.976 | Apache-2.0 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and audio generation in PyTorc |  |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | 29.161 | Apache-2.0 | Invoke is a leading creative engine that uses image and video generation models to empower prof |  |
| [camenduru/stable-diffusion-webui-colab](https://github.com/camenduru/stable-diffusion-webui-colab) | 15.880 | Unlicense | stable diffusion webui colab |  |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | 12.650 | Apache-2.0 | OpenVINO™ is an open source toolkit for optimizing and deploying AI inference |  |

**Multimodal**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [screenpipe/screenpipe](https://github.com/screenpipe/screenpipe) | 22.549 | NOASSERTION | YC (S26) / Screenpipe finds the work worth automating / Continuously record computer work local |  |
| [microsoft/unilm](https://github.com/microsoft/unilm) | 22.252 | MIT | Large-scale Self-supervised Pre-training Across Tasks, Languages, and Modalities |  |
| [modelscope/ms-swift](https://github.com/modelscope/ms-swift) | 16.172 | Apache-2.0 | Use PEFT or Full-parameter to CPT/SFT/DPO/GRPO 600+ LLMs (Qwen3.8, DeepSeek-V4, GLM-5.1, Intern |  |
| [datawhalechina/all-in-rag](https://github.com/datawhalechina/all-in-rag) | 13.349 | — | 🔍大模型应用开发实战一：RAG 技术全栈指南，在线阅读地址：https://datawhalechina.github.io/all-in-rag/ | Çince |
| [rerun-io/rerun](https://github.com/rerun-io/rerun) | 11.867 | Apache-2.0 | Visualize, query, and stream to train on multimodal robotics data. |  |
| [StarTrail-org/PixelRAG](https://github.com/StarTrail-org/PixelRAG) | 10.978 | Apache-2.0 | https://arxiv.org/abs/2606.28344. The end of web parsing. The beginning of scalable pixel-nativ |  |
| [RunanywhereAI/runanywhere-sdks](https://github.com/RunanywhereAI/runanywhere-sdks) | 10.354 | NOASSERTION | Production ready toolkit to run AI locally |  |
| [yzhao062/pyod](https://github.com/yzhao062/pyod) | 10.101 | BSD-2-Clause | A Python library for anomaly detection across tabular, time series, graph, text, image, and aud |  |

**Değerlendirme ve güvenlik**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [ifixai-ai/iFixAi](https://github.com/ifixai-ai/iFixAi) | 47.347 | Apache-2.0 | Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial |  |
| [mlflow/mlflow](https://github.com/mlflow/mlflow) | 28.969 | Apache-2.0 | The open source AI engineering platform for agents, LLMs, and ML models. MLflow enables teams o |  |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | 27.686 | MIT | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Comp |  |
| [comet-ml/opik](https://github.com/comet-ml/opik) | 23.516 | Apache-2.0 | Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with com |  |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | 19.667 | Apache-2.0 | The LLM Evaluation Framework |  |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | 12.426 | NOASSERTION | AI Observability & Evaluation |  |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | 10.183 | Apache-2.0 | the LLM vulnerability scanner |  |
| [oumi-ai/oumi](https://github.com/oumi-ai/oumi) | 9.442 | Apache-2.0 | Easily fine-tune (SFT/RL), evaluate, and deploy Qwen, Gemma, or any open agentic LLM/VLM! |  |

**İnce ayar**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | 76.283 | Apache-2.0 | Unified Efficient Fine-Tuning of 100+ LLMs & VLMs (ACL 2024) |  |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53.009 | MIT | LlamaIndex is the document processing platform for AI |  |
| [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | 24.507 | Apache-2.0 | Multi-lingual large voice generation model, providing inference, training and deployment full-s |  |
| [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering) | 22.639 | MIT | 🚀 A curated collection of AI engineering resources, roadmaps, tools, and projects covering LLMs |  |
| [huggingface/peft](https://github.com/huggingface/peft) | 21.920 | Apache-2.0 | 🤗 PEFT: State-of-the-art Parameter-Efficient Fine-Tuning. |  |
| [ConardLi/easy-dataset](https://github.com/ConardLi/easy-dataset) | 15.142 | NOASSERTION | A powerful tool for creating datasets for LLM fine-tuning 、RAG and Eval |  |
| [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | 12.751 | Apache-2.0 | Go ahead and axolotl questions |  |
| [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) | 12.618 | Apache-2.0 | Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the  |  |

**Yerel LLM**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [HKUDS/nanobot](https://github.com/HKUDS/nanobot) | 50.330 | MIT | Your lightweight open-source personal agent. |  |
| [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale) | 41.210 | MIT | Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MC |  |
| [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile) | 26.723 | NOASSERTION | Distribute and run LLMs with a single file. |  |
| [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense) | 16.954 | Apache-2.0 | Air-gapped, private AI for confidential documents. Open-source NotebookLM alternative that runs |  |
| [LearningCircuit/local-deep-research](https://github.com/LearningCircuit/local-deep-research) | 9.654 | MIT |  ~95% on SimpleQA (e.g. Qwen3.6-27B on a 3090). Supports all local and cloud LLMs (llama.cpp, O |  |
| [open-multi-agent/open-multi-agent](https://github.com/open-multi-agent/open-multi-agent) | 7.080 | MIT | Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, |  |
| [dograh-hq/dograh](https://github.com/dograh-hq/dograh) | 6.270 | BSD-2-Clause | Open source voice AI platform. Self-hosted alternative to Vapi and Retell. On Prem, BYOK across |  |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | 5.848 | Apache-2.0 | Local-first healthcare AI: clinical NER and HIPAA PII de-identification on hardware you control |  |

**Kurslar**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering) | 8.061 | MIT | Repo to accompany my mastering LLM engineering course |  |
| [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | 7.751 | — | LLM Zoomcamp - a free online course about real-life applications of LLMs. In 10 weeks you will  |  |

**Derleme (awesome) listeler**

| Repo | ★ | Lisans | GitHub açıklaması | Not |
|---|---|---|---|---|
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 58.808 | NOASSERTION | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code |  |
| [AiHubCN/Awesome-Chinese-LLM](https://github.com/AiHubCN/Awesome-Chinese-LLM) | 22.781 | — | 整理开源的中文大语言模型，以规模较小、可私有化部署、训练成本较低的模型为主，包括底座模型，垂直领域微调及应用，数据集与教程等。 | Çince |
| [composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills) | 17.434 | — | A curated list of practical Codex skills for automating workflows across the Codex CLI and API. |  |
| [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps) | 17.124 | MIT | A collection of projects showcasing RAG, agents, workflows, and other AI use cases |  |
| [mnfst/awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) | 14.192 | CC0-1.0 | List of Permanent Free LLM API  (API Keys) | Her sağlayıcının şartlarını ayrıca kontrol et |
| [steven2358/awesome-generative-ai](https://github.com/steven2358/awesome-generative-ai) | 12.866 | CC0-1.0 | A curated list of modern Generative Artificial Intelligence projects and services |  |
| [kyrolabs/awesome-langchain](https://github.com/kyrolabs/awesome-langchain) | 9.603 | CC0-1.0 | 😎 Awesome list of tools and projects with the awesome LangChain framework |  |
| [ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts) | 9.321 | GPL-3.0 | Curated prompts, frameworks and papers for LLMs and agents, with an engineering bias. Prompt en |  |


**Listeye alınmayanlar:**

- Snailclimb/JavaGuide: Java mülakat rehberi, konu dışı
- d2l-ai/d2l-zh: son güncelleme 2024-07-30
- Sanster/IOPaint: arşivlenmiş
- divamgupta/diffusionbee-stable-diffusion-ui: son güncelleme 2024-10-30
- hua1995116/awesome-ai-painting: son güncelleme 2024-08-14
- Baiyuetribe/paper2gui: son güncelleme 2024-09-20
- bytedance/UI-TARS-desktop: arşivlenmiş
- haotian-liu/LLaVA: son güncelleme 2024-08-12
- jina-ai/serve: son güncelleme 2025-03-24
- deepseek-ai/Janus: son güncelleme 2025-02-01
- cloneofsimo/lora: son güncelleme 2024-03-22
- fr0gger/Awesome-GPT-Agents: son güncelleme 2024-07-21

### 6.1 Sızdırılmış system prompt arşivleri

Büyük şirketlerin yapay zeka ürünlerinin iç talimatları (system prompt'ları). Herkese açık GitHub repolarında duruyorlar. Profesyonel prompt'ların nasıl kurulduğunu görmek için en zengin kaynak bunlar.

| Repo | ★ | Lisans | İçerik (26 Kasım 2026) | Karar |
|---|---|---|---|---|
| [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks) | 72.650 | CC0-1.0 | 2.264 dosya. En çok Anthropic (799), Meta (713), OpenAI (437), GLM (90), Google (85) ve xAI (76); ayrıca Cursor, Perplexity, Microsoft, Mistral, DeepSeek | Seçici kullan, öğrenme amaçlı |
| [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | 53.827 | AGPL-3.0 | 82 dosya. OpenAI, Anthropic ve xAI'nin yanında kodlama ajanları: Cursor, Devin, Windsurf, Replit, Lovable, Bolt, Cline | Seçici kullan, öğrenme amaçlı |

**Ne işe yarar:**
- Gerçek ürünlerin talimatlarını nasıl bölümlediğini görmek (rol, araç kullanımı, biçim, güvenlik ve red kuralları).
- Kendi çekirdek prompt'unu yazarken yapı ve ifade fikri almak.
- OWASP LLM07'nin (system prompt sızıntısı) neden önemli olduğunu görmek. System prompt gizli değildir; içine şifre ya da kurala dayalı güvenlik koyma.

**Dikkat edilecekler:**
1. **Gerçeklik doğrulanamaz.** Dosyaların bir kısmı eksik, eski ya da uydurma olabilir. Resmi kaynak değiller.
2. **Hızla eskir.** Şirketler prompt'larını sık değiştiriyor; bir dosya artık kullanılmayan bir sürüme ait olabilir.
3. **Olduğu gibi kopyalama.** Metinler şirketlerin izni olmadan yayımlanmış. Kendi ürününe kelimesi kelimesine almak telif ve kullanım şartları açısından riskli. Yapıyı öğren, kendi cümlelerinle yaz.
4. **Lisans:** CL4R1T4S AGPL lisanslı. Oradan aldığın metni bir yazılıma koyup dağıtırsan AGPL yükümlülükleri doğabilir.
5. **Uzun ve token ağır.** Bu prompt'lar binlerce token olabiliyor; ürünler bunu önbellek ve büyük bütçeyle karşılıyor. Bizim ilkemiz yine aynı: kendi çekirdeğini sabit ve kısa tut (`YZ_Prompt_Sistemi.md`).
6. **Amaç öğrenmek olmalı.** Bu arşivleri modellerin güvenlik kurallarını atlatmak için kullanma.

---

## 7. Öğrenmek için en iyi kaynaklar (derse göre)

| Hafta / konu | Repo | Ne var |
|---|---|---|
| Genel giriş | [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 21 ders: prompt, RAG, ince ayar, SLM, görüntü üretimi, güvenlik (Kısım A7'de test edildi) |
| Hafta 1–2 | [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 12 hafta, 26 ders: klasik makine öğrenmesi |
| Hafta 2 | [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en) | Etkileşimli ders kitabı: LSTM, attention, Transformer (Kısım A7'de test edildi) |
| Hafta 2–3 | [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Sıfırdan GPT: tokenization, attention, ön eğitim, ince ayar |
| Hafta 3 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) · [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) | Prompt teknikleri; Anthropic'in 9 bölümlük etkileşimli eğitimi |
| Hafta 3–4 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | LLM temelleri, ince ayar, nicemleme, RAG, ajanlar |
| Hafta 4 | [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 18 derste yapay zeka ajanları |
| Mühendislik | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) · [ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering) · [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | Uygulamalı kurslar |
| Video dersler | [Developer-Y/cs-video-courses](https://github.com/Developer-Y/cs-video-courses) | Üniversitelerin video derslerinin listesi |

---

## 8. Güvenli kurulum kuralları

1. **Yalnızca resmi repodan kur.** ECC'nin README'si sahte kopyalara karşı uyarıyor; popüler araçların taklitleri yayılıyor.
2. **Kurmadan önce SKILL.md ve CLAUDE.md'yi oku.** Skill'ler ajana talimat verir. Kötü niyetli bir talimat, prompt injection (OWASP LLM01) demektir.
3. **Her kategoriden bir araç kur.** Fazlası token harcar ve talimatlar çakışır.
4. **Kurduktan sonra ölç.** claude-hud ile bağlam kullanımına bak; fayda görmüyorsan kaldır.
5. **İzinleri kısıtla.** Komut çalıştıran araçların (proxy'ler, MCP sunucuları) neye erişebildiğini sınırla.
6. **Veri toplarken kurallara uy.** robots.txt'e, site şartlarına ve KVKK'ya uy; kişisel veri toplama.
7. **Ücretsiz API toplayıcılara gizli veri verme.** Ücretsiz servisler veriyi eğitimde kullanabilir.

---

## 9. Sınırlar

- **Statik değerlendirme:** Araçlar kurulup çalıştırılmadı. Puanlar dosya ölçümüne, README iddialarına ve doğruladığımız ilkelere dayanıyor.
- **Elle verilen puanlar:** "Güven", "Kanıt", "Uyum" ve "Risk" puanları benim değerlendirmem; gerekçeleri bölüm 5'te. "Bakım", "Lisans" ve "Token" puanları veriden otomatik hesaplandı.
- **Token sayıları:** OpenAI'nin tokenizer'ıyla ölçüldü, yaklaşıktır. Repo başına en fazla 400 skill okundu; ECC'de gerçek sayı daha yüksek.
- **Hız:** Bu alan çok hızlı değişiyor. Bir ay sonra bu tablonun bir kısmı eskimiş olabilir.
