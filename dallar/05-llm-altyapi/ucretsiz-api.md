# Ücretsiz LLM API'leri (kısa liste)

> **Kontrol tarihi: 26 Kasım 2026.** 25 Ocak 2027'den (60 gün) sonra bu tabloyu yeniden doğrulamadan kullanma. Ücretsiz katmanlar ve veri şartları sık değişir.

**Önce kural:** Ücretsiz katmana gizli, kişisel ya da müşteri verisi verme. Bazı sağlayıcılar ücretsiz katmandaki veriyi model geliştirmede kullanır; insan inceleyiciler de okuyabilir.

## Kullanılabilir olanlar

| Sağlayıcı | Ücretsiz olan | Sınır | Verin eğitimde kullanılır mı? |
|---|---|---|---|
| **Google AI Studio** (Gemini API) | Flash ve Flash-Lite ailesi (ör. Gemini 3.8 Flash, 3.5 Flash-Lite). Pro modeller ve Gemini 4'ün büyük modelleri yalnızca ücretli | Modele göre değişir. Proje başına uygulanır; günlük kota gece yarısı (Pasifik saati) sıfırlanır. Güncel sayı AI Studio'da | **Evet.** Ücretsiz katmanın veri satırında "ürünleri geliştirmek için kullanılır: Evet" yazar; insanlar okuyabilir. Ücretli katmanda hayır |
| **OpenRouter** (`:free` modeller) | Adı `:free` ile biten modeller | Dakikada 20 istek. Günde 50 istek; hesapta toplam 10 kredi ve üstü satın alındıysa 1.000 | Modeli sunan sağlayıcıya bağlı. Hesabın gizlilik ayarında "verini eğitimde kullanabilecek sağlayıcılara yönlendirme" kapatılabilir. Ücretli ve ücretsiz modeller için ayrı ayar var |
| **Groq** | Ücretsiz plan [Doğrulanamadı: resmî sayfada ücretsiz plan tablosu bulunamadı] | Kuruluş başına, modele göre. Kesin sayı konsoldaki Limits sayfasında; dokümandaki tablo Developer planı içindir | Veri sayfası eğitimden söz etmiyor [Doğrulanamadı]. Çıkarım istekleri varsayılan olarak saklanmaz; arıza ve kötüye kullanım incelemesi için en fazla 30 gün loglanabilir. Zero Data Retention ayarı tüm müşterilere açık |
| **Mistral** (ücretsiz mod) | Ücretsiz deneme planı | [Doğrulanamadı] | **Varsayılan olarak evet.** Admin → Privacy menüsünden kapatılabilir; API ve Vibe ayarları ayrıdır |
| **Cloudflare Workers AI** | Free ve Paid planlarda ücretsiz pay | Günde 10.000 Neuron | Fiyat sayfası söylemiyor [Doğrulanamadı] |

## Artık ücretsiz değil (eski listelerde hâlâ geçer)

| Sağlayıcı | Durum |
|---|---|
| **Cerebras** | Kalıcı ücretsiz katman yok. Doğrulanmış bir ödeme yöntemi ekleyince 5 $ kredi verir; kredi 30 günde biter |
| **GitHub Models** | 30 Temmuz 2026'da kapatıldı |
| **Hugging Face Inference Providers** | Ücretsiz kullanıcıya aylık kredi yok. PRO hesaba aylık 2 $ kredi |

## Gerçekten ücretsiz: yerel model

ollama/ollama ya da ggml-org/llama.cpp ile veri makineden çıkmaz. Bedeli donanım ve elektrik ([README, Karar 2](README.md)).

## Nasıl seçilir?

- **Deneme, prototip, gizli olmayan veri:** Google AI Studio ya da OpenRouter `:free`.
- **Hız:** Groq.
- **Gizli veri:** Yerel model ya da veriyi eğitimde kullanmayan ücretli bir katman.
- **Ücretsiz kota toplayan araçlardan uzak dur.** tashfeenahmed/freellmapi bu yüzden karantinada: sağlayıcı şartlarına aykırı olabilir.
- **Uzun liste:** [mnfst/awesome-free-llm-apis](./mnfst__awesome-free-llm-apis/KART.md). Bakımı listenin sahibinde; her satırı ayrıca doğrula.

## Kaynaklar (erişim: 26 Kasım 2026)

- Google, Gemini API fiyatları: https://aistudio.google.com/docs/pricing
- Google, Gemini API sınırları: https://ai.google.dev/gemini-api/docs/rate-limits
- Google, Gemini API ek şartları: https://ai.google.dev/gemini-api/terms
- OpenRouter, Limits: https://openrouter.ai/docs/api/reference/limits
- OpenRouter, Logging ve gizlilik: https://openrouter.ai/docs/guides/privacy/logging
- Groq, Rate limits: https://console.groq.com/docs/rate-limits
- Groq, Your data: https://console.groq.com/docs/your-data
- Mistral Yardım Merkezi, eğitim verisi ve opt-out: https://help.mistral.ai/en/articles/323757-do-you-use-my-user-data-to-train-your-artificial-intelligence-models , https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training
- Cloudflare, Workers AI fiyatları: https://developers.cloudflare.com/workers-ai/platform/pricing/
- Cerebras, Rate limits: https://inference-docs.cerebras.ai/support/rate-limits
- GitHub, Prototyping with AI models (kapanış notu): https://docs.github.com/en/github-models/use-github-models/prototyping-with-ai-models
- Hugging Face, Inference Providers fiyatları: https://huggingface.co/docs/inference-providers/pricing
