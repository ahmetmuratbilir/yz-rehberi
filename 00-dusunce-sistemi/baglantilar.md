# Kodlar birbirine nasıl bağlanır?

Bu dosya dört bakış açısı verir:
1. **Uygulama yığını (a16z):** bir YZ uygulamasının katmanları ve her katmanın bu repodaki karşılığı.
2. **İş akışı kalıpları (Anthropic):** hangi kalıp ne zaman kullanılır ve hangi araçla kurulur.
3. **Claude Code içinde:** araçlar hangi sırayla üst üste kurulur.
4. **Uçtan uca reçeteler:** birden çok dalı birleştiren gerçek işler.

Repo adlarının hepsi [KATALOG](../dallar/KATALOG.md)'da. Her birinin `KART.md` dosyası var.

---

<a id="yigin"></a>
## 1. Uygulama yığını (a16z): hangi dal hangi katman?

```mermaid
flowchart LR
    V["Veri kaynakları<br/>06: scrapy, crawl4ai, firecrawl, PaddleOCR"] --> G["Bölme, gömme, vektör indeksi<br/>06: llama_index, ragflow"]
    G --> O["Orkestrasyon<br/>04: langgraph, langchain, n8n, dify"]
    P["Prompt ve bağlam<br/>09: dspy, LLMLingua"] --> O
    O --> M["Model<br/>API ya da 05: ollama, llama.cpp, LocalAI"]
    R["Yönlendirme ve önbellek<br/>05: RouteLLM"] --> M
    M --> L["LLMOps: izleme, maliyet<br/>05: langfuse, opik, phoenix"]
    O --> D["Doğrulama ve güvenlik<br/>10: promptfoo, deepeval, garak"]
    O --> A["Arayüz<br/>08: shadcn-ui · 05: open-webui"]
```

| a16z katmanı | Ne yapar? | Dal | Önce bak (★) | Alternatifler |
|---|---|---|---|---|
| Veri hattı | Web'den, PDF'ten ve görüntüden metin çıkarır | [06](../dallar/06-rag-veri/README.md) | scrapy, firecrawl, PaddleOCR | crawl4ai, tesseract, seatunnel |
| Gömme ve vektör veritabanı | Metni parçalara böler, vektöre çevirir, arar | [06](../dallar/06-rag-veri/README.md) | llama_index | ragflow, WeKnora, SurfSense (hazır platformlar) |
| Orkestrasyon | Adımları, araç çağrılarını ve belleği yönetir | [04](../dallar/04-ajan-otomasyon/README.md) | langgraph, n8n | langchain, dify, langflow, mem0 (bellek) |
| Model API'si ve barındırma | Modeli çalıştırır | [05](../dallar/05-llm-altyapi/README.md) | ollama, llama.cpp, transformers | LocalAI, llamafile, OpenLLM |
| LLMOps | Her çağrının maliyetini, süresini ve hatasını kaydeder | [05](../dallar/05-llm-altyapi/README.md) | langfuse | opik, phoenix, helicone, mlflow |
| Doğrulama | Çıktıyı test eder, saldırıya dayanıklılığı ölçer | [10](../dallar/10-guvenlik-degerlendirme/README.md) | promptfoo, deepeval, garak | openai/evals, giskard |
| Önbellek ve yönlendirme | Tekrarlanan isteği ucuzlatır; kolay soruyu ucuz modele gönderir | [05](../dallar/05-llm-altyapi/README.md), [rehber/verimli-kullanim.md](../rehber/verimli-kullanim.md) | RouteLLM | sağlayıcının prompt caching özelliği |

**Kural:** Her satırdan en fazla bir araç seç. Aynı satırdaki iki aracı birlikte kurmak bakım yükünü ikiye katlar. Çoğu zaman da kaliteyi artırmaz. [Yorum]

---

<a id="kaliplar"></a>
## 2. İş akışı kalıpları (Anthropic): hangi araçla kurulur?

Temel yapı taşı **güçlendirilmiş LLM**'dir. Bu, modele üç şey eklemek demektir:
- **Arama:** bağlam ya da RAG ([06](../dallar/06-rag-veri/README.md))
- **Araçlar:** MCP sunucuları, örneğin context7 ([03](../dallar/03-yz-ile-yazilim/README.md))
- **Bellek:** mem0 ya da claude-mem

Bunun üstüne kalıplar gelir. Liste basitten karmaşığa doğru sıralı:

| Kalıp | Ne zaman? | En basit kurulum | Çerçeveyle |
|---|---|---|---|
| **Prompt zinciri** | İş sabit adımlara bölünebiliyorsa. Her adım bir öncekinin çıktısını alır; araya kontrol konur | Kodda art arda iki çağrı; [rehber Şablon 5](../rehber/verimli-kullanim.md) | n8n, langgraph |
| **Yönlendirme** | Girdiler farklı türdense ve her tür ayrı işlem istiyorsa. Kolay soruyu ucuz modele, zor soruyu güçlü modele göndermek de buna girer | Bir sınıflandırma çağrısı ve bir `if` | RouteLLM, langgraph koşullu kenarları |
| **Paralelleştirme** | Bağımsız alt işler varsa (bölme). Aynı işin birkaç denemesinden oylama yapılacaksa | `asyncio` ile eşzamanlı çağrı | langgraph; promptfoo ile çok model karşılaştırması |
| **Orkestratör ve işçiler** | Alt görevler önceden bilinmiyorsa; bir model planlar, diğerleri yapar | Claude Code alt ajanları | langgraph, open-multi-agent |
| **Değerlendirici ve iyileştirici** | Net bir ölçüt varsa; bir model üretir, diğeri puanlar, döngü döner | promptfoo ya da deepeval ile puanlama | dspy, gepa (otomatik prompt iyileştirme) |
| **Otonom ajan** | Adım sayısı öngörülemiyorsa ve ortam her adımda geri bildirim veriyorsa. Örnek: testler, tarayıcı | Kum havuzu, adım sınırı ve insan onayı şart | Claude Code, browser-use, hermes-agent |

Kaynak: Schluntz ve Zhang, *Building effective agents*, Anthropic, 2024. Kalıp adları ve "ne zaman" sütunu bu yazıdan özetlendi. Araç eşleştirmesi bizim [Yorum]umuz.

**Uyarı:** Çerçeveler işi hızlandırır ama altta ne olduğunu gizleyebilir. Anthropic de aynı yazıda önce doğrudan API ile başlamayı öneriyor. Bir çerçeve kullanıyorsan ürettiği prompt'u ve çağrıları bir kez gözle gör (LLMOps izi ya da günlük).

---

<a id="claude-code"></a>
## 3. Claude Code içinde: katmanlar nasıl üst üste biner?

```mermaid
flowchart TB
    K0["Katman 0 · Anayasa ve ölçüm<br/>global/CEKIRDEK.md + claude-hud"] --> K1["Katman 1 · Çalışma motoru<br/>superpowers + context7 + graphify"]
    K1 --> K2["Katman 2 · Proje uzmanlığı<br/>profil + alan skill'leri (SEO, tasarım, akademik)"]
    K2 --> K3["Katman 3 · Sıkıştırma (isteğe bağlı)<br/>rtk ya da headroom; en az bir hafta ölçtükten sonra"]
    K3 --> K4["Katman 4 · Test<br/>promptfoo, modelin bağlamı dışında çalışır"]
    K5["Katman 5 · Karantina<br/>strix, Scrapling, Agent-Reach, sızdırılmış prompt'lar<br/>ayrı ortamda, elle"]
```

- **Halka A**, yani her oturumda yüklenenler: yalnızca katman 0. Bunu `init-ai.ps1 -Global` kurar.
- **Halka B**, yani projeye özel olanlar: katman 1 ve 2. Bunu `init-ai.ps1 -Profil <ad>` kurar.
- **Aynı işi yapanlar:** gstack, ECC, ponytail ve codegraph katman 1'deki araçlarla aynı işi yapar; birlikte kurulmaz.
- **Skill'ler:** Açılışta yalnızca açıklamaları yüklenir; gövdesi iş gelince okunur. MCP araçları ise bağlamda yer tutabilir. İkisini de `/context` ile ölç.

Ayrıntılı puanlar: [rehber/repo-degerlendirme.md](../rehber/repo-degerlendirme.md) bölüm 2–4.

---

<a id="receteler"></a>
## 4. Uçtan uca reçeteler

Her reçete dalları sırasıyla kullanır. Oklar veri akışını gösterir.

### 4.1 Şirket belgeleriyle konuşan asistan (gizli veri)

1. **06** PaddleOCR ile taranmış PDF'leri metne çevir → llama_index ile parçala ve indeksle.
2. **05** ollama ile yerel model. Veri makineden çıkmaz.
3. **04** Basit tutmak için önce tek çağrı + arama kullan. Soru türleri çoksa langgraph ile yönlendirme ekle.
4. **10** promptfoo ile 20–50 soruluk test seti hazırla. İki şeyi ölç: kaynağa sadakat (cevap getirilen metinde var mı?) ve "bilmiyorum" deme oranı. deepeval'ın RAG ölçütleri de kullanılabilir.
5. **05** langfuse ile her cevabın hangi parçalardan geldiğini ve süresini izle.

Dikkat: Lost in the Middle bulgusuna göre (Liu ve ark., 2024) uzun bağlamın ortasındaki bilgi daha az kullanılır. En ilgili parçaları başa koy, parça sayısını sınırla.

### 4.2 SEO içerik hattı

1. **07** Anahtar kelime ve niyet analizi yap (anahtar-kelime-analizi skill'i, searchfit-seo).
2. **06** firecrawl ya da scrapy ile rakip sayfaların başlık ve yapısını çıkar. robots.txt'e ve site şartlarına uy.
3. **09** İçerik özetini şablona dök ([rehber Şablon 1 ve 4](../rehber/verimli-kullanim.md)).
4. **07** marketingskills ya da claude-seo ile taslak ve teknik SEO denetimi. İkisinden yalnızca biri.
5. **10** Sayıları, tarihleri ve iddiaları kaynağına karşı kontrol et. [Doğrulanamadı] etiketi kalan cümleyi yayımlama.
6. **08** Sayfa tasarımı için hallmark ya da impeccable kullan. Sonra Search Console ile ölç.

### 4.3 Yeni bir yazılım projesi

1. Kiti bağla: `init-ai.ps1 -Profil yazilim` (çekirdek + profil + `.env` erişim engeli).
2. **03** superpowers ile önce tasarım ve plan, sonra test-önce geliştirme. context7 ile kütüphanenin güncel belgesini çek. graphify ile kod haritası çıkar.
3. **03** claude-hud ile bir hafta token ölç. Gerekirse rtk ekle.
4. Uygulamada LLM özelliği varsa **10** promptfoo ile regresyon testi ekle. CI'da her prompt değişikliğinde çalışsın.
5. **10** strix ile güvenlik testi, yalnızca kendi uygulamanda.

### 4.4 Kendi verinle ince ayar (önce gerçekten gerekli mi?)

1. **09** Önce iyi prompt ve birkaç örnek (few-shot) dene. Sonra **06** RAG dene. Çoğu iş burada çözülür. [Genel Bilgi]
2. Hâlâ yetmiyorsa **05**:
   - easy-dataset ya da Kiln ile veri seti hazırla.
   - unsloth ya da LlamaFactory ile LoRA veya QLoRA ince ayarı yap.
3. **10** Eğitimde kullanılmamış ayrı bir test setiyle karşılaştır: temel model ve ince ayarlı model.
4. **05** Sonucu GGUF'a çevirip ollama ya da llama.cpp ile servis et.

### 4.5 Kısa video ya da sesli içerik

1. **08** Senaryo ve video hattı için MoneyPrinterTurbo ya da OpenMontage. Altyazı için whisper, seslendirme için CosyVoice.
2. Telif ve rıza: Başkasının sesini, yüzünü ya da videosunu kopyalayan araçlar karantinada (⚠). Yalnızca izinli malzeme kullan.
3. Köken: **10** C2PA ile içerik kökeni bilgisini ekleme seçeneğine bak.

---

## Kaynaklar

- Schluntz, E. ve Zhang, B. (2024). *Building effective agents.* Anthropic. https://www.anthropic.com/engineering/building-effective-agents
- Bornstein, M. ve Radovanovic, R. (2023). *Emerging Architectures for LLM Applications.* a16z. https://a16z.com/emerging-architectures-for-llm-applications/
- Liu, N. F. ve ark. (2024). Lost in the Middle: How Language Models Use Long Contexts. *TACL*, 12. Kodu: [nelson-liu/lost-in-the-middle](../dallar/02-bilim-temelleri/nelson-liu__lost-in-the-middle/KART.md)
- Hu, E. J. ve ark. (2022). LoRA: Low-Rank Adaptation of Large Language Models. *ICLR*. · Dettmers, T. ve ark. (2023). QLoRA. *NeurIPS*.
