# Görev boyutlandırma, model seçimi ve önbellek

**Bu dosya ne zaman okunur?** Kullanıcı açıkça LLM modeli seçimini, LLM maliyetini, prompt önbelleğini ya da ücretsiz LLM API'lerini sorduğunda. Global çekirdekteki tek satır buraya yönlendirir; başka işlerde okunmaz.

**Etiketler:**
- **[Resmi]:** Sağlayıcının kendi dokümanı.
- **[Öneri]:** Bizim sentezimiz. Kendi testinle doğrula.
- **[Genel Bilgi]** ve **[Doğrulanamadı]:** Kaynağı bu dosyada yok.

Kontrol tarihi: 26 Kasım 2026.

## 1. Önce işi boyutlandır

| Boy | Nasıl anlarsın? | Model | Effort | Kalıp | Alt ajan |
|---|---|---|---|---|---|
| **S** · küçük | Tek soru ya da tek dosya; yol belli; hata kolay düzelir | Oturumdaysan mevcut model (değiştirme). API'de küçük model (Haiku) | low | Tek çağrı | Hayır. Doğrudan Read ya da Grep daha ucuz |
| **M** · orta | 2–10 dosya; adımlar önceden belli | Orta model (Sonnet) | medium | Sabit adımlı zincir | Yalnızca çok dosya okunacaksa |
| **L** · büyük | Adım sayısı belirsiz; çok dosya; mimari karar | Büyük model (Opus) | high | Önce 3–5 maddelik plan ve onay; sonra orkestratör ve işçiler | Okuma ağırlıklı alt işler Haiku ajanına |
| **K** · kritik | Sağlık, hukuk, para, güvenlik ya da geri alınamaz bir işlem | Büyük model | high | Kaynaklı cevap, doğrulama ve insan onayı | — |

[Öneri] Bu tablo iki kaynağın birleşimi: [rehber C4](../rehber/verimli-kullanim.md) ve Anthropic'in "en basit çözümle başla" ilkesi ([baglantilar.md §2](baglantilar.md#kaliplar)).

**Üç kural:**
- **Önce effort'u düşür, sonra model değiştir.** [Öneri; Anthropic'in maliyet rehberiyle uyumlu]
  - Aynı güçlü modeli düşük effort ile denemek çoğu zaman daha zayıf bir modele geçmekten iyidir.
  - Tek model tek önbellek demektir. Modeller arasında kademe kurarsan önbellek paylaşımını kaybedersin.
- **Maliyeti istek başına değil, biten iş başına ölç.** Ucuz bir istek daha çok tur ya da tekrar gerektiriyorsa ucuz değildir. [Öneri]
- **Effort'u API'de açıkça yaz.** Varsayılanlar modele göre değişir: Opus 5.5 ve Haiku 5.5'te `medium`, Sonnet 5.5'te `high`. Effort'u istekten isteğe değiştirmek mesaj önbelleğini bozar; bu yüzden her iş türü için sabitle. [Resmi]

## 2. Modeli kim seçebilir?

Hangi model **türünün** (üretici, gömme, görsel, ses) ve hangi **seviyenin** (A–D) işe yeteceği: [model-haritasi.md](model-haritasi.md). Bu bölüm yalnızca seçimi kimin ve nasıl yapabileceğini anlatır.

| Ortam | Model nasıl seçilir? | Sınır |
|---|---|---|
| Sohbet arayüzü (Claude, ChatGPT, Gemini) | Sen seçersin | YZ kendi modelini değiştiremez; yalnızca önerebilir [Genel Bilgi] |
| Claude Code | Ana model `/model` ile seçilir. Ucuz alt işler `model: haiku` tanımlı alt ajana verilir | Oturum ortasında `/model` önbelleği sıfırlar (§4.2) |
| Kendi uygulaman (API) | Kodda bir sınıflandırma çağrısı ve bir `if`, ya da RouteLLM ([05](../dallar/05-llm-altyapi/README.md)) | Her modelin önbelleği ayrıdır. Kaliteyi kendi test setinde ölç |

## 3. Alt ajan ne zaman açılır?

Alt ajan kendi bağlam penceresinde, kendi sistem promptuyla sıfırdan başlar. Ana oturumun önbelleğini okumaz, ama onu bozmaz da: ana tarafa yalnızca çağrı ve özet eklenir. [Resmi: Claude Code "Subagents" ve "Prompt caching" sayfaları]

- **Aç:** Çıktısı ana bağlamı dolduracak işlerde. Örnekler: çok dosyada arama, uzun log, test çıktısı, büyük belge özeti.
- **Açma:** Tek dosya, kısa soru ya da yolu belli bir arama için. Alt ajan baştan yükleme maliyeti ve gecikme ekler.
- **Fork istisnası:** Ana konuşmayı miras alan "fork" ana önbelleği okur. Konuşmanın bağlamı gerekiyorsa fork kullan. Gerekmiyorsa ucuz modelle taze bir ajan aç.

**Kitteki hazır ajanlar.** Kaynak dosyalar `global/ajanlar/` klasöründe; kopyaları `~/.claude/agents/` altında.

| Ajan | Model | Ne zaman? |
|---|---|---|
| `Explore` | Haiku, salt okunur | Yerleşik Explore'un yerine geçer. Yerleşik Explore normalde ana modelin kendisiyle çalışır; aynı adla tanımlanan bu ajan aramayı Haiku'ya taşır [Resmi] |
| `ozetleyici` | Haiku, salt okunur | Uzun içerikten en fazla 7 maddelik özet çıkarır |

Yerleşik Explore'a dönmek için `~/.claude/agents/Explore.md` dosyasını sil.

`CLAUDE_CODE_SUBAGENT_MODEL` ayarını bilerek koymadık. Bu ayar, tanımında model olmayan alt ajanları (genel amaçlı ajan dahil) ucuz modele düşürür. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` eklenirse Explore ve Plan dahil hepsini düşürür. [Resmi]

## 4. Önbellek: isabet ve ıska

### 4.1 API'de (kendi uygulaman)

**Tek kural:** Önbellek, promptun birebir aynı başlangıcını okur. Başlangıçta tek bir bayt değişirse ondan sonrası ıskalanır. Sıra şöyledir: araçlar → sistem promptu → mesajlar. Sabit olanı başa, değişeni sona koy. [Resmi]

| Ayar | Claude | Not |
|---|---|---|
| En kısa önbelleklenebilir başlangıç | Güncel modellerde 512 token; bazı eski modellerde 1.024–4.096 | Altında kalırsa hata vermez, sessizce önbelleğe almaz |
| Yazma | 5 dakikalık saklama 1,25×, 1 saatlik saklama 2× | — |
| Okuma | Normal girdi fiyatının 0,1'i; Opus 5.5 ve Sonnet 5.5'te 0,05'i | Her okuma süreyi yeniler |
| Hangi süre? | İstekler 5 dakikadan sık geliyorsa 5 dakika. 5–60 dakika arayla geliyorsa 1 saat. Daha seyrekse ikisi de işe yaramaz | Süre, isteğin başladığı andan sayılır |
| İşaret sayısı | En fazla 4 `cache_control` | Otomatik mod: isteğe tek bir `cache_control` eklenir, son bloğa kendisi yerleşir |

[Resmi] Fiyat tablosu ve örnek hesap: [rehber C2.3](../rehber/verimli-kullanim.md).

**Sessiz ıska sebepleri.** Hata vermezler, yalnızca fatura büyür. [Resmi]
- Sistem promptunda saat ya da tarih (`datetime.now()`)
- Başta istek kimliği ya da rastgele bir ID
- Sırası sabit olmayan JSON (örneğin `sort_keys` yok)
- Sistem promptunda kullanıcı kimliği ya da koşula göre eklenen bölümler
- Kullanıcıya göre değişen araç listesi
- Konuşma ortasında model, araç tanımı, `thinking` ya da `effort` değiştirmek

**Neyi değiştirince ne bozulur?** [Resmi]

| Değişiklik | Araç önbelleği | Sistem önbelleği | Mesaj önbelleği |
|---|---|---|---|
| Araç tanımı eklemek, silmek, sırasını değiştirmek; model değiştirmek | bozulur | bozulur | bozulur |
| Sistem promptunu değiştirmek | kalır | bozulur | bozulur |
| `tool_choice` ya da görsel | kalır | kalır | bozulur |
| `thinking` ya da `effort` | modele göre | modele göre | bozulur |
| Mesaj içeriği | kalır | kalır | değişen noktadan sonrası bozulur |

**İsabeti ölç.** Yanıttaki `usage` alanları tek gerçek kaynaktır. [Resmi]

| Alan | Anlamı |
|---|---|
| `cache_read_input_tokens` | Önbellekten okunan token (isabet) |
| `cache_creation_input_tokens` | Önbelleğe yazılan token (ıska ve yazma) |
| `input_tokens` | Önbelleğe girmeyen kalan kısım |

- **Toplam ve oran:** Toplam girdi bu üç alanın toplamıdır. İsabet oranı, okunanın toplama bölümüdür.
- **Okunan hep 0 ise:** Aynı başlangıçla tekrarlanan isteklerde `cache_read_input_tokens` hep 0 çıkıyorsa sessiz bir sebep var. İki isteğin gövdesini karşılaştır; ilk farklı nokta sebeptir.
- **Sağlıklı sohbet döngüsü:** Okunan miktar her turda büyür. Yazılan yalnızca son turun eklediği kadardır.
- **Her değişiklikten sonra kontrol et:** Prompt kodunu her değiştirdiğinde yeniden bak. Testte "ikinci aynı istekte okunan 0'dan büyük" kontrolü tut.
- **OpenAI'de:** Karşılığı `usage.prompt_tokens_details.cached_tokens` alanıdır. [Genel Bilgi]

### 4.2 Claude Code'da

Claude Code önbelleği kendisi yönetir; senin işin onu bozmamak. [Resmi: Claude Code "Prompt caching" ve "Manage costs" sayfaları]
- **Oturum ortasında `/model` değiştirme.** Her modelin ayrı bir önbelleği var. Model değişince sonraki istek bütün geçmişi önbelleksiz okur. Ucuz bir iş için modeli değiştirme; alt ajan kullan (§3).
- **CLAUDE.md'yi oturum ortasında düzenlemek önbelleği bozmaz.** Dosya oturum başında okunur. Yeni hâli `/clear` ya da `/compact` çalıştırınca veya Claude Code yeniden başlayınca yüklenir.
- **Araç seti değişirse önbellek bozulur.** MCP ayarındaki bir değişiklik ancak yeniden başlatınca etkili olur.
- **`/compact` de büyük bir istektir**, çünkü özetlemek için bütün konuşmayı okur. Süreklilik gerekmiyorsa `/clear` hiçbir şeye mal olmaz.
- **Uzun bir aradan sonraki ilk istek pahalıdır.** [Yorum] Önbellek süresi dolmuş olur. Claude Code'un hangi saklama süresini kullandığı plana göre değişebilir. [Doğrulanamadı]

## 5. Prompt'u modelin okuyacağı biçimde kur

- **Sabit kısım üstte, değişken kısım altta.** Rol, kurallar, belge ve örnekler başa; soru ve tarih sona gelir. Bu hem önbelleğe hem kaliteye yarar. [Resmi]
- **Parçaları etiketle ayır.** Örnek: `<belge>`, `<ornekler>`, `<soru>`. [Genel Bilgi]
- **Çıktının biçimini ve uzunluğunu açıkça yaz.** En ucuz tasarruf budur ([rehber C2.2](../rehber/verimli-kullanim.md)).
- **Örnekleri sabit kısma koy** ki önbellekten okunsunlar ([rehber C2.8](../rehber/verimli-kullanim.md)).
- **Değişikliği ölç.** Aynı 10–20 soruluk setle önce ve sonra dene ([rehber C7](../rehber/verimli-kullanim.md)). Hazır şablonlar [rehber C5](../rehber/verimli-kullanim.md)'te.

## 6. Ücretsiz API'ler

Kısa ve tarihli liste: [dallar/05-llm-altyapi/ucretsiz-api.md](../dallar/05-llm-altyapi/ucretsiz-api.md). Kontrol tarihinden 60 gün sonra yeniden doğrulanmalı.

## Kaynaklar (erişim: 26 Kasım 2026)

- Anthropic, Prompt caching: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Claude Code, Prompt caching: https://code.claude.com/docs/en/prompt-caching
- Claude Code, Manage costs: https://code.claude.com/docs/en/costs
- Claude Code, Subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code, Model configuration: https://code.claude.com/docs/en/model-config
- Claude Code, Permissions: https://code.claude.com/docs/en/permissions
- Schluntz, E. ve Zhang, B. (2024). Building effective agents. Anthropic.
- Ong, I. ve ark. (2024). RouteLLM: Learning to Route LLMs with Preference Data. arXiv.
