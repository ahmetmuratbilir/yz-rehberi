# 01 · Görev kartları: Öğrenme

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k01-1"></a>
## 01.1 · Yeni bir YZ konusunu öğrenmek

- **Tetikleyiciler:** öğrenmek istiyorum, nereden başlamalıyım, yol haritası, kurs öner, llm nasıl çalışır, yapay zeka öğren
- **Boy:** M
- **Girdi:** Konu, mevcut seviye, haftada ayrılabilecek süre, hedef (iş, sınav ya da proje).
- **Görev dağılımı:**
  - Beyin: Seviye tespiti ve öğrenme planı.
  - Okuyucu: Seçilen kursun içindekiler bölümünü özetleme.
  - Ücretsiz API: Terim sözlüğü ve tekrar kartı taslakları.
  - Sen: Her hafta sonunda kısa sınavı çözme.
- **Adımlar:**
  1. Seviyeyi 3 soruyla belirle: Python biliyor mu, ML temeli var mı, hedef ne?
  2. [Dal README'sindeki](README.md) öğrenme yolundan 1–2 basamak seç; hepsini birden değil.
  3. Seçilen kursun yapısını KART'taki README başlıklarından çıkar. Yetmezse Okuyucu'ya belgeleri özetlet.
  4. Haftalık plan yaz: her hafta tek hedef, bir uygulama ve bir tekrar.
  5. Her hafta sonunda 5 soruluk kısa sınav yap. Cevabı hemen verme; ipucu ver ([rehber Şablon 3](../../rehber/verimli-kullanim.md)).
- **Araçlar:** [microsoft/generative-ai-for-beginners](./microsoft__generative-ai-for-beginners/KART.md) · [mlabonne/llm-course](./mlabonne__llm-course/KART.md) · [rasbt/LLMs-from-scratch](./rasbt__LLMs-from-scratch/KART.md) · [microsoft/ai-agents-for-beginners](./microsoft__ai-agents-for-beginners/KART.md)
- **Alternatifler:** Kurs: [microsoft/ML-For-Beginners](./microsoft__ML-For-Beginners/KART.md) · [microsoft/AI-For-Beginners](./microsoft__AI-For-Beginners/KART.md) · [rohitg00/ai-engineering-from-scratch](./rohitg00__ai-engineering-from-scratch/KART.md) · [ed-donner/llm_engineering](./ed-donner__llm_engineering/KART.md) · [DataTalksClub/llm-zoomcamp](./DataTalksClub__llm-zoomcamp/KART.md) · [Developer-Y/cs-video-courses](./Developer-Y__cs-video-courses/KART.md); Çince: [d2l-ai/d2l-zh](./d2l-ai__d2l-zh/KART.md) · [datawhalechina/hello-agents](./datawhalechina__hello-agents/KART.md) · [bojieli/ai-agent-book](./bojieli__ai-agent-book/KART.md) · [WenyuChiou/awesome-agentic-ai-zh](./WenyuChiou__awesome-agentic-ai-zh/KART.md)
- **Çıktı:** Tablo: hafta | hedef | kaynak bölümü | uygulama | kontrol sorusu.
- **Kontrol:** Kaynak 2023 öncesiyse model adları ve fiyatlar eskimiş olabilir. Plan haftalık süreyi aşıyor mu?

<a id="k01-2"></a>
## 01.2 · Bir kavramı anlamak (ders çalışma koçu)

- **Tetikleyiciler:** anlamadım, açıklar mısın, kavram, ders çalışıyorum, örnekle anlat, sınava çalışıyorum
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Açıklama ve kontrol soruları. Başka role gerek yok.
- **Adımlar:**
  1. Kullanıcının konuyu ne kadar bildiğini tek bir soruyla öğren.
  2. Kavramı bir benzetme, bir somut örnek ve bir yaygın yanlışla anlat; en fazla 8 cümle.
  3. Kullanıcıya 2 kontrol sorusu sor; cevabı kendisi versin.
  4. Cevap hatalıysa ipucu ver, doğrudan çözme. Gerekçe: korumalı bir eğitmen, cevabı hazır vermenin yol açtığı öğrenme kaybını azaltır ([rehber/makale-taramasi.md](../../rehber/makale-taramasi.md), Bastani vd. 2025).
  5. Kaynak gerekiyorsa ilgili kursun ya da kitabın bölümünü göster.
- **Araçlar:** [rehber Şablon 3](../../rehber/verimli-kullanim.md) · [d2l-ai/d2l-en](./d2l-ai__d2l-en/KART.md) · [rasbt/LLMs-from-scratch](./rasbt__LLMs-from-scratch/KART.md)
- **Alternatifler:** [HKUDS/DeepTutor](./HKUDS__DeepTutor/KART.md)
- **Çıktı:** Kısa açıklama ve 2 soru.
- **Kontrol:** Tanım bir kaynaktan mı geliyor? Kaynak yoksa [Genel Bilgi] etiketi var mı?

<a id="k01-3"></a>
## 01.3 · Yeni araç ve teknikleri taramak

- **Tetikleyiciler:** yeni ne var, en iyi araçlar, alternatif bul, awesome listesi, hangi araç var, benzer araç
- **Boy:** M
- **Görev dağılımı:**
  - Okuyucu: Derleme listelerde arama.
  - Ücretsiz API: Aday listesini kategoriye göre toplu etiketleme.
  - Beyin: Kısa liste ve güven değerlendirmesi.
- **Adımlar:**
  1. İhtiyacı tek cümleyle yaz: araç hangi işi çözecek?
  2. Önce [dallar/KATALOG.md](../KATALOG.md)'de ara; arşivde zaten olabilir.
  3. Yoksa derleme listelerin KART'larında ve belgelerinde Okuyucu ile ara.
  4. Adayları [güven merdivenine](../../00-dusunce-sistemi/guven-ve-risk.md) göre ele: lisans, son commit tarihi. Yıldız sayısı tek başına ölçüt değildir.
  5. En fazla 3 aday öner. Arşive eklemek için komutu ver: `.\araclar\guncelle.ps1 -Ekle sahip/repo -Dal <dal> -Tur <tür>`.
- **Araçlar:** [steven2358/awesome-generative-ai](./steven2358__awesome-generative-ai/KART.md) · [dipakkr/awesome-ai-engineering](./dipakkr__awesome-ai-engineering/KART.md) · [Shubhamsaboo/awesome-llm-apps](./Shubhamsaboo__awesome-llm-apps/KART.md) · [ikaijua/Awesome-AITools](./ikaijua__Awesome-AITools/KART.md)
- **Alternatifler:** [Arindam200/awesome-ai-apps](./Arindam200__awesome-ai-apps/KART.md) · [WangRongsheng/awesome-LLM-resources](./WangRongsheng__awesome-LLM-resources/KART.md) · [hijkzzz/Awesome-LLM-Strawberry](./hijkzzz__Awesome-LLM-Strawberry/KART.md) · [BradyFU/Awesome-Multimodal-Large-Language-Models](./BradyFU__Awesome-Multimodal-Large-Language-Models/KART.md) · [AiHubCN/Awesome-Chinese-LLM](./AiHubCN__Awesome-Chinese-LLM/KART.md) · [a16z-infra/llm-app-stack](./a16z-infra__llm-app-stack/KART.md)
- **Çıktı:** Tablo: aday | ne yapar | lisans | son güncelleme | neden önerildi.
- **Kontrol:** Her adayın bağlantısı açılıyor mu? Lisansı yazılı mı?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [Snailclimb/JavaGuide](./Snailclimb__JavaGuide/KART.md): Java mülakat ve arka uç rehberi (Çince); YZ işine doğrudan bağlı değil
- [binhnguyennus/awesome-scalability](./binhnguyennus__awesome-scalability/KART.md): büyük ölçekli sistem tasarımı okuma listesi; YZ'ye özgü değil
