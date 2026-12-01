# 04 · Görev kartları: Ajan ve otomasyon

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k04-1"></a>
## 04.1 · Tekrarlayan bir işi otomatikleştirmek

- **Tetikleyiciler:** otomatikleştir, her gün yapıyorum, her hafta, tekrar eden iş, iş akışı, workflow, zapier, n8n
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: İşin tanımı ve akış tasarımı.
  - Ücretsiz API: Akış içindeki basit LLM adımı (sınıflandırma, kısa özet); veri gizli değilse.
  - Sen: Hesap bağlantıları ve onay adımları.
- **Adımlar:**
  1. İşi yaz: tetikleyici, girdi, adımlar, çıktı ve insan onayı gereken adım.
  2. Sabit adımlarla başla: n8n ya da 30 satırlık bir betik. LLM'i yalnızca gereken adımda çağır.
  3. O adım için ucuz model ya da ücretsiz API yetiyor mu, 10 örnekle dene.
  4. Hata ve yeniden deneme kuralı koy. Geri alınamaz adımlardan (e-posta göndermek, ödeme, silme) önce onay iste.
  5. Bir hafta izle: başarı oranı ve maliyet.
- **Araçlar:** [n8n-io/n8n](./n8n-io__n8n/KART.md) · [langgenius/dify](./langgenius__dify/KART.md) · [langflow-ai/langflow](./langflow-ai__langflow/KART.md)
- **Alternatifler:** [Significant-Gravitas/AutoGPT](./Significant-Gravitas__AutoGPT/KART.md) · [paperclipai/paperclip](./paperclipai__paperclip/KART.md) · [screenpipe/screenpipe](./screenpipe__screenpipe/KART.md) (ekranı kaydeder: gizlilik)
- **Çıktı:** Akış şeması ve çalışan akış ya da betik.
- **Kontrol:** Dışarıdan gelen içerik (e-posta, web sayfası) ile yetkili bir eylem aynı adımda mı? Öyleyse ayır; bu, dolaylı prompt enjeksiyonu riskidir.

<a id="k04-2"></a>
## 04.2 · Tarayıcıda iş yaptırmak

- **Tetikleyiciler:** siteye gir, form doldur, tarayıcıda yap, web'de tıkla, otomatik giriş, ekranda işlem
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Adımların tanımı ve sınırlar.
  - Sen: Hesap ve onay.
- **Adımlar:**
  1. Önce sitenin API'si var mı bak; varsa tarayıcı kullanma.
  2. Ayrı bir tarayıcı profili kullan; giriş yapılmış kişisel hesaplarla çalıştırma.
  3. browser-use ile bir adım sınırı koy.
  4. Her eylemi kaydet. Ödeme ya da gönderme öncesinde dur ve onay iste.
- **Araçlar:** [browser-use/browser-use](./browser-use__browser-use/KART.md) · [bytedance/UI-TARS-desktop](./bytedance__UI-TARS-desktop/KART.md)
- **Çıktı:** Çalışan akış ve eylem kaydı.
- **Kontrol:** Sitenin şartları otomasyona izin veriyor mu?

<a id="k04-3"></a>
## 04.3 · Araç kullanan bir ajan kurmak

- **Tetikleyiciler:** ajan kur, agent yap, araç kullansın, kendi kendine yapsın, çok adımlı ajan, asistan bot
- **Boy:** L
- **Görev dağılımı:**
  - Beyin: Mimari ve güvenlik.
  - Sen: Yetkiler ve onay noktaları.
- **Adımlar:**
  1. Önce şunu sor: sabit bir iş akışı yetmez mi? ([kalıplar](../../00-dusunce-sistemi/baglantilar.md#kaliplar))
  2. langgraph ile durumları ve insan onayı düğümünü çiz.
  3. Araçları en az yetkiyle tanımla.
  4. Adım ve maliyet sınırı koy.
  5. 10 örnekli bir test seti hazırla ([10.2](../10-guvenlik-degerlendirme/GOREVLER.md#k10-2)).
- **Araçlar:** [langchain-ai/langgraph](./langchain-ai__langgraph/KART.md) · [mem0ai/mem0](./mem0ai__mem0/KART.md) · [open-multi-agent/open-multi-agent](./open-multi-agent__open-multi-agent/KART.md)
- **Alternatifler:** [langchain-ai/langchain](./langchain-ai__langchain/KART.md) · [HKUDS/nanobot](./HKUDS__nanobot/KART.md) · [NousResearch/hermes-agent](./NousResearch__hermes-agent/KART.md) · [Q00/ouroboros](./Q00__ouroboros/KART.md) · [kyrolabs/awesome-langchain](./kyrolabs__awesome-langchain/KART.md)
- **Çıktı:** Durum diyagramı, kod ve test sonucu.
- **Kontrol:** Aşırı yetki var mı (OWASP LLM06)? Adım sınırı tanımlı mı?

<a id="k04-4"></a>
## 04.4 · Düzenli rapor üretmek

- **Tetikleyiciler:** düzenli rapor, haftalık rapor, aylık rapor, bülten, rapor otomatik çıksın, her ay aynı rapor
- **Boy:** M
- **Görev dağılımı:**
  - Okuyucu: Kaynak verilerin özetlenmesi.
  - Ücretsiz API: Tekrarlayan bölümlerin taslakları; veri gizli değilse.
  - Beyin: Yorum ve son metin.
- **Adımlar:**
  1. Rapor şablonunu bir kez yaz: bölümler ve her bölümün uzunluğu.
  2. Veriyi topla ([06.2](../06-rag-veri/GOREVLER.md#k06-2)) ya da dosyalardan oku.
  3. Bölümleri ayrı adımlarda üret ([rehber Şablon 5](../../rehber/verimli-kullanim.md), prompt zinciri).
  4. Her sayıyı kaynağıyla karşılaştır.
  5. Raporu düzenli üretmek gerekiyorsa otomatikleştir ([04.1](#k04-1)).
- **Araçlar:** [n8n-io/n8n](./n8n-io__n8n/KART.md) · [rehber Şablon 5](../../rehber/verimli-kullanim.md)
- **Çıktı:** Şablona uygun rapor.
- **Kontrol:** Her sayının kaynağı var mı? Geçen raporla tutarlı mı?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [TauricResearch/TradingAgents](./TauricResearch__TradingAgents/KART.md): finans araştırması ajanı; yatırım kararı K boyundadır ve bu rehberde kartı yok
