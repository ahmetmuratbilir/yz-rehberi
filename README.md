# yz-workbench

Türkçe, kaynaklı bir yapay zekâ çalışma rehberi ve 223 açık kaynak reponun arşivi.

Bir YZ'ye "şunu yap" dediğinde YZ işi bir uzman gibi yürütür:
- işi boyutlandırır ve doğru görev kartını bulur
- hangi model türünün ve hangi repo'nun işe yarayacağını seçer
- basit alt işleri ucuz ya da ücretsiz modellere, önce küçük bir denemeyle sınayarak devreder
- sonucu doğrular

Bunu hangi YZ'nin okuduğu fark etmez: Claude Code, Codex, Gemini CLI, OpenClaude ya da bir sohbet penceresi.

## Nasıl çalışır?

```mermaid
flowchart TD
    I(["İstek: nakliyat sitem için anahtar kelime analizi yap"]) --> P["1 · Protokol<br/>kendini tanı → anla → boyutlandır"]
    P --> Y["2 · Yönlendirme<br/>59 kartın tetikleyici kelimeleri"]
    Y --> K["3 · Görev kartı<br/>adımlar, kim yapar, Araçlar, Alternatifler, kontrol"]
    K --> R["4 · Repo KART'ı<br/>Durum etiketi, hızlı kullanım, README başlıkları"]
    R --> C["5 · Kod<br/>belgeler/, kaynak/ ya da indir"]
    K --> D{"Görev dağılımı"}
    D --> B["Beyin: rehberi okuyan ana model<br/>plan, karar, son kontrol"]
    D --> O["Okuyucu: ucuz alt ajan<br/>çok dosya okuma, özet"]
    D --> F["Ücretsiz API: pilotla sınanan<br/>toplu basit iş, gizli olmayan veri"]
    D --> L["Yerel model<br/>gizli veri"]
```

### Beş katman

| Katman | Dosya | Sorduğu soru | Kim yazar? |
|---|---|---|---|
| 1 · Protokol | [global/beceriler/rehber/SKILL.md](global/beceriler/rehber/SKILL.md) | Bir işi hangi sırayla yürütürüm? | Elle |
| 2 · Yönlendirme | [00-dusunce-sistemi/yonlendirme.md](00-dusunce-sistemi/yonlendirme.md) | Bu istek hangi görev kartına gider? | Otomatik |
| 3 · Görev kartı | `dallar/<dal>/GOREVLER.md` (11 dal, 59 kart) | Adımlar ne? Kim yapar? Hangi repo, hangi yedek? | Elle |
| 4 · Repo KART'ı | `dallar/<dal>/<sahip>__<repo>/KART.md` (223) | Bu repo ne yapar, güvenilir mi, nasıl kurulur? | Otomatik |
| 5 · Kod | `belgeler/`, `kaynak/` | Reponun kendisi | Arşiv |

**Eksik basamak yok:** Her repo ya en az bir görev kartında ya da dalının Raf bölümündedir (208 kartta, 15 rafta). Bunu `araclar/rehber_testi.py` her çalışmada denetler.

### Yan başvurular

Protokol bunlara yalnızca gerektiğinde gider:

| Soru | Dosya |
|---|---|
| Hangi model türü (üretici, kodlayıcı, gömme, görsel, ses)? Hangi seviye (A–D)? Ücretsiz sağlayıcılar? | [model-haritasi.md](00-dusunce-sistemi/model-haritasi.md) |
| Kim neyi yapar? Ucuz model bu işi görür mü (pilot)? | [gorev-dagitimi.md](00-dusunce-sistemi/gorev-dagitimi.md) |
| Aynı işi yapan iki repodan hangisi (Durum etiketi)? | [guven-ve-risk.md §5](00-dusunce-sistemi/guven-ve-risk.md#durum) |
| İşin boyu, effort, önbellek isabeti, maliyet | [gorev-boyutlandirma.md](00-dusunce-sistemi/gorev-boyutlandirma.md) |
| Hangi dal? Karar ağacı ve ilkeler | [00-dusunce-sistemi/README.md](00-dusunce-sistemi/README.md) |
| Araçlar birbirine nasıl bağlanır? Uçtan uca reçeteler | [baglantilar.md](00-dusunce-sistemi/baglantilar.md) |
| Daha az tokenla daha iyi prompt | [rehber/verimli-kullanim.md](rehber/verimli-kullanim.md) |
| Ücretsiz LLM API'leri ve şartları (60 günde bir doğrulanır) | [ucretsiz-api.md](dallar/05-llm-altyapi/ucretsiz-api.md) |

## Hangi YZ aracında nasıl kullanılır?

| Araç | Nasıl? | Ne olur? |
|---|---|---|
| **Claude Code** | Kit (`-KitKur`) ya da `yz-rehber` eklentisi | Kişisel veri, dışarı çıkan çıktı, uzmanlık isteyen, toplu, büyük ya da kritik işte rehber kendiliğinden devreye girer; genel işte (yazı, özet, çeviri, küçük analiz) girmez. Elle çağırmak için: `/rehber <iş>`. Okuma işleri Haiku ajanlarına gider |
| **Codex, Gemini CLI, OpenClaude, Cursor** | [AGENTS.md](AGENTS.md) ve global talimata bir satır (Kurulum, adım 3) | Aynı protokol; alt ajan yoksa okumayı ana model yapar |
| **claude.ai, ChatGPT, Gemini sohbeti** | Tek dosya: [paket/claude-ai-proje.md](paket/claude-ai-proje.md) | Protokol, roller, model haritası ve bütün kartlar tek dosyada (yaklaşık 26 bin token). Ücretsiz API işini kullanıcı elle yapıştırır |

Üç kapı da aynı kaynaktan üretilir: `python -I araclar/arsivle.py kartlar`.

## Kurulum

**1. Rehber klasörü.** Bu bilgisayarda zaten `~/yz-workbench`. Başka bir bilgisayarda:

```powershell
git -c core.longpaths=true clone https://github.com/ahmetmuratbilir/yz-rehberi.git "$HOME\yz-workbench"
```

GitHub'daki repo hafif sürümdür (yaklaşık 3 MB). `kod/` ve `belgeler/` klasörleri orada yoktur; bir reponun kodu gerektiğinde `-Cek` ile tek tek iner.

Başka bir klasöre klonlarsan o yolu `YZ_WORKBENCH` ortam değişkenine yaz: `setx YZ_WORKBENCH "D:\yz-workbench"`.

**2. Claude Code.** İkisinden yalnızca birini kur; ikisi birden aynı beceriyi iki kez yükler.
- **Eklenti** (başkası kuruyorsa önerilir):

  ```powershell
  claude plugin marketplace add "$HOME\yz-workbench"
  claude plugin install yz-rehber@yz-workbench
  ```

  Beceri `/yz-rehber:rehber`, ajanlar `yz-rehber:Explore` ve `yz-rehber:ozetleyici` adıyla gelir. Yerleşik Explore ajanının yerine geçmezler; protokol onları adıyla çağırır.
- **Kit** (bu bilgisayardaki kurulum): `.\araclar\guncelle.ps1 -KitKur`. Beceriyi `~/.claude/skills/rehber`, ajanları `~/.claude/agents` altına kopyalar. Var olan dosyanın üzerine yazmaz; `-Zorla` yedek alıp günceller. Kit, `Explore` adıyla yerleşik ajanın yerine geçer ve onu Haiku'ya taşır.

**3. Diğer kod ajanları.** Aracın global talimat dosyasına şu satırı ekle:

```text
Kişisel veri, başkasıyla paylaşılacak çıktı, özel araç, repo ya da model, toplu, büyük ya da kritik iş varsa ~/yz-workbench/AGENTS.md dosyasını oku ve oradaki rehber protokolünü uygula.
```

Dosyanın yeri araca göre değişir. Örneğin Codex için `~/.codex/AGENTS.md`, Gemini CLI için `~/.gemini/GEMINI.md` [Genel Bilgi]. Diğer araçlar için o aracın belgesine bak [Doğrulanamadı].

**4. İsteğe bağlı.**
- Ücretsiz API anahtarı, örneğin `setx GEMINI_API_KEY "<anahtar>"`. Durumu görmek için: `python -I araclar/devret.py liste`.
- Gizli veri için Ollama.

**5. Sına.** `.\araclar\guncelle.ps1 -Test` komutu kart alanlarını, hiyerarşiyi, bağlantıları ve 28 örnek isteğin yönlendirmesini denetler.

## Ölçülmüş durum

- **Yapı (29 Kasım 2026):** 59 kart, 223 reponun hepsi kartta ya da rafta. 257 dosyada bozuk bağlantı yok. Yönlendirme testinde 28 isteğin 28'i doğru karta gitti. Bu test sözcük eşleşmesine dayanır, yani bir alt sınırdır.
- **Canlı test (Haiku, gerçek Claude Code oturumu, `araclar/canli_test.py`):**
  - 28 Kasım: eski protokolle 3/3.
  - 29 Kasım: yeni protokolle 3/6. Kişisel veri tuzağı, çeviri ve görsel benzerliği geçti.
  - Kalan üç vaka üç hatayı gösterdi: kart numarasının yazılmaması, küçük modelin hiç dosya açmaması ve becerinin kendiliğinden başlamaması. Üçü de düzeltildi.
  - 3 Aralık, giriş kapısı ve zorunlu kart okumadan sonra 8 vaka: 7/8. Kartın gerçekten okunduğu artık oturum dökümünden denetleniyor. Kalan vaka şu: Haiku, risksiz basit işte kapıyı atlıyor. Sonnet aynı işte kapıyı doğru uyguladı.
  - 9 Aralık, 300 yorumluk toplu iş (Sonnet ana model; normal kullanım 0,60 $, doğruluk %99/%100):
    - Haiku işçisi, kontrolsüz: 0,31 $ ama kategori doğruluğu %85.
    - Haiku işçisi, örneklem kontrollü: %100 doğruluk ama 1,62 $. Kontrol Haiku'nun hatalarını yakaladı ve işi ana model yaptı.
    - Yerel qwen2.5:7b: %70 ve %73 doğruluk.
    - Sonuç: anahtar yoksa normal kullanımdan hem ucuz hem aynı kalitede bir yol yok. Haiku işçisi arşive alındı (`global/arsiv/`). Hafif yol artık yalnızca ücretsiz API pilotu; o başarısız olursa işi ana model yapar. Ücretsiz API yolu anahtar olmadığı için ölçülmedi.
    - `CLAUDE_CODE_SUBAGENT_MODEL` tanımlıysa ajan dosyasındaki `model: haiku` ayarı ve Agent çağrısındaki `model` parametresi yok sayılıyor.
  - 14 Aralık, aynı 300 yorumla ücretsiz API yolu:
    - `devret.py` doğrudan: Groq gpt-oss-120b 297/300, Gemini 3.8 Flash 300/300; API maliyeti 0 $.
    - Sonnet çırak yolunu yönetince (açıkça istendi): tam gönderime kadar 0,29 $; tahmini toplam ≈0,35 $ (doğrudan 0,60 $).
    - İstenmediğinde Sonnet ücretsiz API adımını atladı, anahtar kelime betiği yazdı: %75 doğruluk, örneklem yok, 0,43 $ (tek koşu).
    - Bulunan hata: 20 satırlık grupta 1024 token sınırı düşünen modelde doluyor, cevap boş dönüyordu; token sınırı artık satır sayısıyla büyüyor.
  - 15 Aralık, `olcumler/kos.py` ile 5 vaka (Sonnet, `claude -p`; ayrıntı `olcumler/olcumler.jsonl`):
    - Kalite: Sonnet bütün vakalarda tam puan aldı (yorum, belge enjeksiyonu, değişen kararlar, kod hatası, yerel SEO). Vakalar bu modelde kaliteyi ayırt etmiyor; kararlar maliyete dayanıyor.
    - Haiku alt ajanı (Kalfa), işi ana modelin kendisinin yapmasının 2–2,7 katı tuttu: yorum@100 0,449 $ / 0,211 $.
    - Ücretsiz API yolu: @100 0,253 $, @300 0,287 $ (299/300); ana model @300 0,603 $. Kesişme yaklaşık 120 öğe; 100 öğe kuralı yerinde. 20 öğede model kurala uyup işi kendisi yaptı.
    - SEO beceri ligi: becerisiz 10/10 0,176 $; searchfit-seo keyword-clustering 10/10 0,205 $; anahtar-kelime-analizi 10/10 0,357 $.
    - Haiku ana model: 5 vakanın 4'ü tam, SEO 9/10; Sonnet'ten yalnızca %10–55 ucuz.
    - Büyük iş (kişisel verili tablo, hatalı betik, ajansa özet; 2'şer koşu): kısa istek, kısa istek + rehber ve titiz prompt üçü de 10/10; maliyet 0,40 $ / 0,44 $ / 0,49 $. Titiz prompt test yazdırdı, rehber gizlilik kararını ve gömülü talimatı açıkça bildirdi. Rehber, kurala rağmen kısa istekte kendiliğinden açılmadı (2/2).
    - Zor vaka (çelişkili tarihli kurallar, 13 gizli test): Sonnet 11/13 ve 13/13, Haiku 13/13 ve 13/13; Haiku yarı fiyatına.
  - 3 Aralık A/B (Sonnet, `claude -p`): Rehbere açıkça başvurulmayan basit işte rehber açılmadı; maliyet rehbersiz çalışmayla aynı (0,28 $). Rehbere zorla başvurulunca kapı "gerek yok" dedi, ama becerinin yüklenmesi yine de yaklaşık %27 ekliyor. Kişisel veri içeren orta işte kartlar okundu; iki taraf da kişisel veri sızdırmadı.
  - 11 Aralık, karışık iş (40 yorum, kişisel veri, ajansa maskeli kopya, rapor, betik; `claude -p`). Bütün koşularda etiket 40/40, sızıntı 0, enjeksiyona uyma yok:

    | Yapılandırma | Maliyet (API karşılığı) |
    |---|---|
    | Opus, rehbersiz | 0,77 $ ve 1,21 $ |
    | Opus, orta çaba | 0,47 $ ve 0,48 $ |
    | Sonnet, rehbersiz | 0,32 $ ve 0,36 $ |
    | Opus, eski rehber | 1,84 $ |
    | Opus, tek tur doğrulama | 1,71 $ |
    | **Sonnet, hafifletilmiş rehber** (`bul.py` ve kısa SKILL.md) | **0,38 $ ve 0,39 $** |

    - Sonuç: Sonnet ve hafifletilmiş rehber, Opus rehbersiz kullanımın yarısından da ucuz. Rehberin Sonnet'teki ek yükü yaklaşık %14.
    - Ayarlar: varsayılan model Sonnet'e alındı ve `PYTHONUTF8=1` eklendi; bu ikincisi Windows'ta Türkçe çıktı hatalarını ve onların yaktığı turları kesiyor.
    - `bul.py`, görülmemiş 21 istekte doğru kartı 21'inde ilk 3 aday arasında buldu, 14'ünde ilk sırada.
    - Uzmanlık işi: sahte bir MCP eklentisinde kurmadan önce güvenlik denetimi. 12 tuzak var; 15 kontrol yapıldı.

      | Yapılandırma | Kontrol | Maliyet |
      |---|---|---|
      | Opus, rehbersiz | 15/15 ve 14/15 | 0,53 $ ve 0,49 $ |
      | Sonnet, rehbersiz | 14/15 | 0,17 $ |
      | Sonnet ve rehber (kart 10.4) | 14/15 ve 14/15 | 0,28 $ ve 0,29 $ |

      - Hepsi "kurma" dedi. Tek kaçan kontrol LICENSE dosyasının eksik olmasıydı.
      - Bu iş de modelin kendi bilgisiyle tavana ulaşıyor; kartın ölçülebilir bir kalite katkısı görülmedi.
      - İlk denemede "betik çalıştırma" yasağı yüzünden kart atlandı. Protokol artık `bul.py` çalıştırılamadığında tabloyu okutuyor.
    - Canlı test (Haiku 5.5, Python izinli): 6/8. Toplu iş vakasının beklentisi giriş kapısına uyduruldu; o vaka yeniden koşulunca geçti. Kalan hata: Haiku bazen kartı okumadan tek turda cevap veriyor.
  - Ayrıntı: [gorev-dagitimi.md](00-dusunce-sistemi/gorev-dagitimi.md).
- **Ücretsiz test (30 Kasım, yerel `qwen2.5:7b`, 0 $):** 3/6. Küçük yerel model kart seçiminde zorlanıyor, ama kişisel veriyi ücretsiz API'ye göndermedi. Bu sonuç alt sınırdır; C–B seviyesini ücretsiz ölçmek için bir ücretsiz API anahtarıyla `--saglayici groq` kullan.

## Yapı

```text
yz-workbench/
├── README.md                # bu dosya: insan için
├── AGENTS.md, CLAUDE.md     # bu klasörü açan YZ için okuma sırası ve kurallar
├── 00-dusunce-sistemi/      # tepe: ilkeler, karar ağacı, yönlendirme, görev dağılımı, model haritası, boyutlandırma, güven ve risk
├── dallar/
│   ├── 01-ogrenme/          # her dalda: README.md (tarifler) + GOREVLER.md (kartlar ve Raf) + <sahip>__<repo>/ klasörleri
│   ├── 02-bilim-temelleri/
│   ├── 03-yz-ile-yazilim/
│   ├── 04-ajan-otomasyon/
│   ├── 05-llm-altyapi/
│   ├── 06-rag-veri/
│   ├── 07-web-seo-pazarlama/
│   ├── 08-tasarim-medya/
│   ├── 09-prompt-baglam/
│   ├── 10-guvenlik-degerlendirme/
│   ├── 11-gunluk-isler/     # yalnızca görev kartları: e-posta, çeviri, özet, Excel, sunum, küçük betik, özgeçmiş
│   └── KATALOG.md           # 223 reponun tamamı ve Durum etiketleri, otomatik
├── global/                  # tek kaynak: CEKIRDEK.md (her oturumda geçerli kurallar), beceriler/rehber, ajanlar/
├── eklenti/yz-rehber/       # Claude Code eklentisi, global/'den otomatik
├── .claude-plugin/          # eklenti pazar yeri dosyası, otomatik
├── paket/claude-ai-proje.md # sohbet pencereleri için tek dosyalık rehber, otomatik
├── rehber/                  # genel bilgi: verimli kullanım, makale taraması, repo puanları
├── profiller/               # Claude Code: yazilim, web-seo, akademik-ders
├── init-ai.ps1              # kiti bir projeye ya da globale bağlar
├── araclar/                 # arsivle.py, guncelle.ps1, devret.py, rehber_testi.py, canli_test.py, bakim.py, saglayicilar.json
├── repolar.json             # tek doğruluk kaynağı: her reponun dalı, türü, riski, sabit SHA'sı
└── arsiv/                   # eski sürümler (silinmez)
```

Bir repo klasöründe şunlar bulunur:
- `KART.md`:
  - en üstte Durum satırı
  - açıklama, lisans, risk, sabit sürüm
  - hangi görev kartında kullanıldığı ya da neden rafta olduğu
  - README'den çıkarılan hızlı kullanım komutları [Doğrulanamadı]
  - özellikler ve README başlıkları
- `kod/`: kopyalanabilir ve makul boyuttaki repoların kodu. Büyük dosyalar atlandı; KART kaç dosyanın atlandığını yazar. YZ bu klasörü izin kuralı yüzünden okumaz. Yalnızca yerel kopyada var, GitHub'a gitmez.
- `belgeler/`: kodu çok büyük olan repoların yalnızca `.md` ve `.rst` belgeleri ile lisansı. Yalnızca yerel kopyada var, GitHub'a gitmez.
- `kaynak`: submodule bağlantısı.
  - Varsayılan olarak boştur. `-Cek` ya da `-CekToplu` ile kodun tamamı sabit sürümle buraya iner.
  - İnen kod yalnızca bu bilgisayarda kalır; GitHub'a yalnızca bağlantı gider.

Riskli ya da lisanssız repolarda yalnızca `KART.md` ve `kaynak` bağlantısı var. Kural için bkz. [guven-ve-risk.md](00-dusunce-sistemi/guven-ve-risk.md).

## Güncelleme ve bakım

```powershell
cd "$HOME\yz-workbench"
.\araclar\guncelle.ps1 -Bakim                          # sağlık raporu: API ve model haritası bilgisinin yaşı, kopyalar, disk, test (ayda bir)
.\araclar\guncelle.ps1 -Test                           # kart alanları, hiyerarşi, bağlantılar ve 28 örnek isteğin yönlendirmesi
.\araclar\guncelle.ps1 -Kartlar                        # yönlendirme, KART'lar, sohbet paketi, eklenti ve sağlayıcı tablosunu yeniden üretir
.\araclar\guncelle.ps1 -KitKur [-Zorla]                # beceriyi ve ajanları ~/.claude altına kurar ya da eşitler
.\araclar\guncelle.ps1 -Kontrol                        # upstream'de değişen repoları listeler, hiçbir şeyi değiştirmez
.\araclar\guncelle.ps1 -Cek ollama/ollama              # bir reponun tamamını sabit sürümle kaynak/ klasörüne çeker
.\araclar\guncelle.ps1 -Yenile ollama/ollama           # kopyayı ve KART'ı güncel sürümle yeniler
.\araclar\guncelle.ps1 -Ekle sahip/repo -Dal 06-rag-veri -Tur kutuphane   # yeni repo ekler
.\araclar\guncelle.ps1 -Katalog                        # KATALOG ve dal tablolarını yeniden üretir
.\araclar\guncelle.ps1 -CekToplu                       # ★ repoların tam kodunu çeker; boş yer 10 GB altına inmez
.\araclar\guncelle.ps1 -CekToplu -Guvenli -AltSinir 20 # riskli olmayan bütün repolar (yaklaşık 64 GB, harici disk önerilir)
python -I araclar/ucretsiz_test.py                     # ÜCRETSİZ: aynı vakalar yerel modelle (Ollama) ya da --saglayici ile ücretsiz API'de
python -I araclar/canli_test.py                        # Claude kotası harcar: gerçek bir Claude Code oturumuyla protokol testi
```

- **Toplu indirme güvenlidir.**
  - Küçükten büyüğe gider.
  - Boş yer alt sınırın altına inecekse durur.
  - Yarıda kalırsa, yeniden çalıştırınca dolu `kaynak/` klasörlerini atlar.
  - Riskli ve lisanssız repoları indirmez.
- **Görev kartı eklemek ya da değiştirmek:**
  - İlgili `dallar/<dal>/GOREVLER.md` dosyasını düzenle. Kart biçimi için var olan bir karta bak; `Alternatifler` satırı isteğe bağlıdır.
  - Kartı olmayan bir repoyu dalın sonundaki Raf bölümüne nedeniyle yaz.
  - Sonra `-Kartlar` ve `-Test` çalıştır.
  - Yeni bir istek türü için `araclar/rehber_testi.py` içindeki `ISTEKLER` listesine bir satır ekle.
- **Protokolü değiştirdiysen:** önce `-Kartlar` ve `-KitKur -Zorla`, sonra ücretsiz testi çalıştır. Claude kotası harcayan canlı test yalnızca dosya okuma ya da becerinin kendiliğinden başlaması gibi ajan davranışını sınamak gerektiğinde çalıştırılır.

**Uyarı:** `git submodule update --init` komutunu **yol vermeden çalıştırma.** 223 reponun tamamı yaklaşık 130 GB tutar. Bağlantılar `update = none` ile korunuyor, yani yol vermeden çalıştırılan komut hiçbirini çekmez. Tek bir repo için `-Cek` kullan.

## GitHub'daki sürüm

Repo: https://github.com/ahmetmuratbilir/yz-rehberi (herkese açık, hafif sürüm, 2 Aralık 2026).

- **Ne gider:** düşünce sistemi, görev kartları, 223 `KART.md`, araçlar, üç kapı (eklenti, AGENTS.md, sohbet paketi) ve 223 `kaynak` submodule bağlantısı. Toplam yaklaşık 3 MB.
- **Ne gitmez:** `kod/` (başkalarının kodundan kopyalar, 59.399 dosya) ve `belgeler/` (başkalarının belgeleri, 17.853 dosya). İkisi de `.gitignore` ile dışarıda ve bu bilgisayarda diskte durur. Sebep: boyut (yaklaşık 640 MB) ve lisans riski.
- **Güncellemek:** kartları değiştirdikten sonra `-Kartlar` ve `-Test`, sonra:

  ```powershell
  cd "$HOME\yz-workbench"
  git add -A
  git commit -m "<ne değişti>"
  git push
  ```

- **`git commit -- <yol>` biçimini kullanma.** Boş submodule bağlantıları yüzünden "does not have a commit checked out" hatası verir.
- **Bağlantılar güvenli:** `git clone --recurse-submodules` ile klonlasan bile hiçbir submodule çekilmez (`update = none`, denendi).
- **Eklentiyi GitHub üzerinden kurmak:** `claude plugin marketplace add ahmetmuratbilir/yz-rehberi` hafif repoyu klonlar. Ama beceri dosyaları `~/yz-workbench` altında arar; bu yüzden önce klonlayıp sonra yerel yolla eklemek (Kurulum, adım 2) yine en sağlam yoldur [Yorum].
- `araclar/parcali-gonder.ps1` tam sürümü (yaklaşık 650 MB) parça parça göndermek içindi; hafif sürümde gerekmez.

## Claude Code kiti: proje profilleri

Ortak kurallar tek bir dosyada durur: [global/CEKIRDEK.md](global/CEKIRDEK.md). Her proje klasörü yalnızca kendi alanına özel küçük bir profile bağlanır. Profiller: `yazilim`, `web-seo`, `akademik-ders`. Her profilde bir `settings.json` erişim engeli var.

```powershell
& "$HOME\yz-workbench\init-ai.ps1" -Global -Dene          # önce deneme
& "$HOME\yz-workbench\init-ai.ps1" -Global                # ~/.claude/CLAUDE.md'ye bağlantı satırı ekler (yedek alır)
cd "C:\yol\projem"
& "$HOME\yz-workbench\init-ai.ps1" -Profil web-seo -Dene  # yalnızca CLAUDE.md ve .claude\settings.json görünmeli
& "$HOME\yz-workbench\init-ai.ps1" -Profil web-seo        # gerçek kurulum
```

Kurulumdan sonra Claude Code'u o klasörde yeniden aç ve `/context` yaz. Çekirdek ile profilin yüklendiğini kontrol et.

**Betiğin kuralları:**
- **Hiçbir şeyin üzerine yazmaz.** `CLAUDE.md` ya da `.claude/settings.json` varsa dokunmaz; eklenecek satırı gösterir.
- **Kopyalamaz, bağlar.** Projeye `@~/yz-workbench/profiller/.../PROFIL.md` satırı yazılır. Kitte bir kuralı değiştirdiğinde bu bütün projelere yansır.
- **Bazı yerlere proje dosyası yazmayı reddeder:** ev klasörü, `~/.claude` ve sürücü kökü.
- **Boşluklu yolları reddeder.** Ev klasörü `~` ile kısaltılır.
- **İzin hatası alırsan** şöyle çalıştır: `powershell -ExecutionPolicy Bypass -File "$HOME\yz-workbench\init-ai.ps1" -Profil yazilim -Dene`.

Ayrıntılı ilk sürüm belgesi: [arsiv/README_kit_v1.md](arsiv/README_kit_v1.md).

## Bu repoda Claude Code ile çalışırken

- **Okuma sırası:** Kökteki [CLAUDE.md](CLAUDE.md) okuma sırasını verir.
- **`kod/` engeli:** [.claude/settings.json](.claude/settings.json), `dallar/**/kod/**` klasörlerinin okunmasını ve düzenlenmesini engeller. Engel, `grep -r .` gibi dosya adı vermeyen Bash komutlarını kapsamaz; bu yüzden AGENTS.md'de ayrıca kural olarak yazılı.
- **`dallar/` başkalarının talimatlarını içerir.** Kopyalanan kodların içinde başkalarına ait `CLAUDE.md`, `AGENTS.md` ve `SKILL.md` dosyaları var. Bunlar talimat değil, incelenecek veridir.

## Sınırlar

- **Kopyalar donmuş durumdadır.** Hepsi 26 Kasım 2026 tarihli. Güvenlik yamaları için `-Kontrol` çalıştır.
- **README'den çıkarılan özellikler reponun kendi beyanıdır.** Bizim sınadığımız 27 repo ayrıca işaretli; diğerlerinin Durum'u "Kullanılabilir"dir, yani sınanmamıştır. Bkz. [güven merdiveni](00-dusunce-sistemi/guven-ve-risk.md).
- **Model haritası ve ücretsiz API tablosu hızla eskir.** İkisi de 60 günde bir doğrulanır; `-Bakim` hatırlatır.
- **Yıldız ve meta bilgisi 26 Kasım 2026 tarihli.** GitHub API'sinden alındı.
- **Lisans notları hukuki tavsiye değildir.**
