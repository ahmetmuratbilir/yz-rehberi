# 09 · Görev kartları: Prompt ve bağlam

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k09-1"></a>
## 09.1 · İyi bir prompt yazmak

- **Tetikleyiciler:** prompt yaz, prompt hazırla, nasıl sorayım, sistem promptu, talimat yaz, yapay zekaya ne yazayım
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Prompt yazma ve deneme.
- **Adımlar:**
  1. Dört şeyi yaz: hedef, okur, çıktı biçimi, uzunluk.
  2. Sabit kısmı üste koy: rol, kurallar, belge, örnekler. Soruyu en alta koy.
  3. Parçaları etiketle ayır (`<belge>`, `<soru>`).
  4. Gerekirse 1–3 örnek ekle (few-shot).
  5. 5 soruyla dene ve sonucu gözden geçir.
- **Araçlar:** [rehber C5 şablonları](../../rehber/verimli-kullanim.md) · Şablon 7 (meta-prompt) · [dair-ai/Prompt-Engineering-Guide](./dair-ai__Prompt-Engineering-Guide/KART.md) · resmî örnekler: [anthropics/claude-cookbooks](./anthropics__claude-cookbooks/KART.md), [openai/openai-cookbook](./openai__openai-cookbook/KART.md)
- **Alternatifler:** [anthropics/prompt-eng-interactive-tutorial](./anthropics__prompt-eng-interactive-tutorial/KART.md) · [anthropics/courses](./anthropics__courses/KART.md) · [google-gemini/cookbook](./google-gemini__cookbook/KART.md) · [f/prompts.chat](./f__prompts.chat/KART.md) · [ai-boost/awesome-prompts](./ai-boost__awesome-prompts/KART.md)
- **Çıktı:** Kopyalanmaya hazır prompt.
- **Kontrol:** Çıktı biçimi ve uzunluk açıkça yazılı mı?

<a id="k09-2"></a>
## 09.2 · Prompt'u ölçerek iyileştirmek

- **Tetikleyiciler:** prompt'u iyileştir, daha iyi cevap, tutarsız cevap, prompt optimizasyonu, prompt test et
- **Boy:** M
- **Görev dağılımı:**
  - Ücretsiz API: Aday prompt'ları test setinde çalıştırarak ucuz ön eleme.
  - Beyin: Değerlendirme ve son seçim.
- **Adımlar:**
  1. 10–20 soruluk bir test seti hazırla.
  2. promptfoo ile iki prompt'u aynı sette karşılaştır.
  3. Otomatik iyileştirmeye (dspy, gepa) yalnızca ölçülebilir bir ölçüt varsa geç.
  4. Kazananı seç ve kaydet.
- **Araçlar:** [promptfoo/promptfoo](../10-guvenlik-degerlendirme/promptfoo__promptfoo/KART.md) · [stanfordnlp/dspy](./stanfordnlp__dspy/KART.md) · [gepa-ai/gepa](./gepa-ai__gepa/KART.md) · [linshenkx/prompt-optimizer](./linshenkx__prompt-optimizer/KART.md)
- **Alternatifler:** [microsoft/promptbase](./microsoft__promptbase/KART.md)
- **Çıktı:** Karşılaştırma tablosu ve seçilen prompt.
- **Kontrol:** Her prompt aynı test setiyle mi karşılaştırıldı?

<a id="k09-3"></a>
## 09.3 · Uzun bir belgeyi ucuza işlemek

- **Tetikleyiciler:** uzun belge, büyük dosya, aynı belgeye çok soru, bağlam sınırı, kitap özeti, uzun pdf
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Yöntem seçimi.
  - Okuyucu: Belge çok uzunsa bölüm bölüm özet.
- **Adımlar:**
  1. Aynı belgeye çok soru sorulacaksa önbellek kullan; belge sabit kısımda, başta dursun.
  2. Belge bağlam penceresinden büyükse parçala ya da RAG kur ([06.1](../06-rag-veri/GOREVLER.md#k06-1)).
  3. Sıkıştırma (LLMLingua) kullanacaksan kalite kaybını test setiyle ölç.
  4. Çıktıyı kısa tut.
- **Araçlar:** [microsoft/LLMLingua](./microsoft__LLMLingua/KART.md) · [gorev-boyutlandirma.md §4](../../00-dusunce-sistemi/gorev-boyutlandirma.md)
- **Çıktı:** Cevaplar ve maliyet notu.
- **Kontrol:** API'de önbellek isabeti `usage` alanında görünüyor mu?

<a id="k09-4"></a>
## 09.4 · Sohbet arayüzleri için hazır çekirdek

- **Tetikleyiciler:** chatgpt'ye ne yapıştırayım, claude.ai proje talimatı, gemini talimatı, özel talimat, custom instructions
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Çekirdeği alana göre uyarlama.
- **Adımlar:**
  1. [rehber/sohbet-cekirdegi.md](../../rehber/sohbet-cekirdegi.md) dosyasındaki metni kopyala.
  2. Alanına göre 2–3 satır ekle.
  3. claude.ai'de Proje talimatına, ChatGPT'de özel talimatlara yapıştır.
- **Araçlar:** [rehber/sohbet-cekirdegi.md](../../rehber/sohbet-cekirdegi.md)
- **Çıktı:** Yapıştırılmaya hazır talimat metni.
- **Kontrol:** Metin gereksiz uzun mu? Her mesajda token harcar.

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [asgeirtj/system_prompts_leaks](./asgeirtj__system_prompts_leaks/KART.md): Karantina: sızdırılmış şirket prompt'ları; gerçekliği doğrulanamaz, telif riski. Prompt yazmak için 09.1
- [elder-plinius/CL4R1T4S](./elder-plinius__CL4R1T4S/KART.md): Karantina: sızdırılmış şirket prompt'ları (AGPL); gerçekliği doğrulanamaz. Prompt yazmak için 09.1
