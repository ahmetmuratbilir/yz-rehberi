# 08 · Görev kartları: Tasarım ve medya

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k08-1"></a>
## 08.1 · Arayüz ya da landing page tasarlamak

- **Tetikleyiciler:** tasarım yap, arayüz, landing page, web sayfası tasarla, ui, güzel görünsün, ana sayfa
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Yapı ve kod.
  - Sen: Marka renkleri ve beğendiğin örnek siteler.
- **Adımlar:**
  1. Sayfanın amacını ve tek ana eylemini yaz (ör. "teklif al").
  2. Bölüm sırasını çıkar: başlık, fayda, kanıt, eylem.
  3. shadcn/ui bileşenleriyle kur. En fazla iki tasarım skill'i kullan; kuralları çatışabilir.
  4. Mobilde kontrol et.
  5. Erişilebilirliği kontrol et: kontrast ve klavye odağı.
- **Araçlar:** [shadcn-ui/ui](./shadcn-ui__ui/KART.md) · [Nutlope/hallmark](./Nutlope__hallmark/KART.md) · [pbakaus/impeccable](./pbakaus__impeccable/KART.md)
- **Alternatifler:** [nextlevelbuilder/ui-ux-pro-max-skill](./nextlevelbuilder__ui-ux-pro-max-skill/KART.md) · [Leonxlnx/taste-skill](./Leonxlnx__taste-skill/KART.md)
- **Çıktı:** Çalışan sayfa kodu ve ekran görüntüsü.
- **Kontrol:** 375 px genişlikte yatay kaydırma yok mu? Metin kontrastı yeterli mi?

<a id="k08-2"></a>
## 08.2 · Görsel üretmek

- **Tetikleyiciler:** görsel üret, resim oluştur, illüstrasyon, kapak görseli, stable diffusion, logo taslağı
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Prompt yazma ve seçim.
  - Yerel: Üretim.
- **Adımlar:**
  1. Kullanım yerini ve boyutu belirle.
  2. Araç seç: kolay kurulum için StabilityMatrix, esnek iş akışı için ComfyUI.
  3. Prompt ve negatif prompt yaz; 4 varyant üret.
  4. Modelin lisansını kontrol et.
  5. Gerçek bir kişinin yüzünü rızası olmadan kullanma.
- **Araçlar:** [Comfy-Org/ComfyUI](./Comfy-Org__ComfyUI/KART.md) · [LykosAI/StabilityMatrix](./LykosAI__StabilityMatrix/KART.md) · [huggingface/diffusers](./huggingface__diffusers/KART.md)
- **Alternatifler:** Arayüz: [AUTOMATIC1111/stable-diffusion-webui](./AUTOMATIC1111__stable-diffusion-webui/KART.md) · [invoke-ai/InvokeAI](./invoke-ai__InvokeAI/KART.md) · [Acly/krita-ai-diffusion](./Acly__krita-ai-diffusion/KART.md) · [divamgupta/diffusionbee-stable-diffusion-ui](./divamgupta__diffusionbee-stable-diffusion-ui/KART.md) · [camenduru/stable-diffusion-webui-colab](./camenduru__stable-diffusion-webui-colab/KART.md); Nesne silme: [Sanster/IOPaint](./Sanster__IOPaint/KART.md); Prompt örnekleri: [freestylefly/awesome-gpt-image-2](./freestylefly__awesome-gpt-image-2/KART.md) · [hua1995116/awesome-ai-painting](./hua1995116__awesome-ai-painting/KART.md); Model ve yöntem kodu: [CompVis/stable-diffusion](./CompVis__stable-diffusion/KART.md) · [Stability-AI/generative-models](./Stability-AI__generative-models/KART.md) · [lllyasviel/ControlNet](./lllyasviel__ControlNet/KART.md) · [cloneofsimo/lora](./cloneofsimo__lora/KART.md) · [rinongal/textual_inversion](./rinongal__textual_inversion/KART.md) · [Baiyuetribe/paper2gui](./Baiyuetribe__paper2gui/KART.md)
- **Çıktı:** Görseller ve kullanılan prompt.
- **Kontrol:** Model lisansı ticari kullanıma uygun mu?

<a id="k08-3"></a>
## 08.3 · Ses kaydını metne çevirmek

- **Tetikleyiciler:** ses kaydı, transkript, deşifre, toplantı kaydı, kaydı yazıya dök, videoyu yazıya dök, altyazı çıkar
- **Boy:** S
- **Görev dağılımı:**
  - Yerel: whisper ile çeviri.
  - Beyin: Düzenleme ve özet.
  - Ücretsiz API: Kayıt gizli değilse özet taslağı.
- **Adımlar:**
  1. Kayıt gizli mi? Gizliyse yalnızca yerelde whisper kullan.
  2. Model boyunu seç: büyük model daha doğru, küçük model daha hızlıdır. CPU'da geçici şampiyon faster-whisper small (aynı whisper ağırlıkları, torch gerektirmez; sentetik ölçüm 16 Ara 2026, kelime hatası %8,6–16,6). openai/whisper bu ölçümde koşulmadı.
  3. Konuşmacı adlarını ve terimleri düzelt.
  4. Özet ya da karar listesi çıkar.
- **Araçlar:** [openai/whisper](./openai__whisper/KART.md)
- **Çıktı:** Transkript ve özet.
- **Kontrol:** Özel adlar ve sayılar kayıttakiyle aynı mı?

<a id="k08-4"></a>
## 08.4 · Kısa video üretmek

- **Tetikleyiciler:** video üret, kısa video, reels, shorts, tanıtım videosu, tiktok videosu
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Senaryo.
  - Yerel: Video üretimi.
- **Adımlar:**
  1. Senaryoyu yaz: süre, sahneler, metin.
  2. Videoyu MoneyPrinterTurbo ya da OpenMontage ile üret.
  3. Stok görsel ve müziklerin lisansını kontrol et.
  4. Altyazı ekle.
- **Araçlar:** [harry0703/MoneyPrinterTurbo](./harry0703__MoneyPrinterTurbo/KART.md) · [OpenMontageInc/OpenMontage](./OpenMontageInc__OpenMontage/KART.md)
- **Çıktı:** Video dosyası ve senaryo.
- **Kontrol:** Lisanslar uygun mu? İçerik yanıltıcı mı?

<a id="k08-5"></a>
## 08.5 · Görüntüde nesne bulmak ve görüntü işlemek

- **Tetikleyiciler:** nesne tespiti, nesneleri say, yolo, kamera görüntüsünde nesne, görüntü işleme yap, fotoğrafta nesne bul, opencv, nesne takibi, insan takibi, kişi sayımı videoda
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Yöntemi seçmek, kodu yazmak, sonucu kontrol etmek.
  - Yerel: Modeli bilgisayarda çalıştırmak.
  - Sen: Görüntülerin kullanım izni; görüntüde insan varsa rıza.
- **Adımlar:**
  1. İşi adlandır: nesne bulma (kutu), bölütleme (maske), sınıflandırma (tek etiket) ya da yalnızca kırpma ve boyutlandırma.
  2. Kırpma, boyutlandırma ya da renk işiyse model gerekmez: OpenCV ya da [11.7](../11-gunluk-isler/GOREVLER.md#k11-7).
  3. Nesne bulmak için hazır bir YOLO modeliyle başla ve 10 görüntüde dene.
  4. Kendi nesnen tanınmıyorsa kendi etiketli görüntülerinle ince ayar yap (ultralytics belgeleri).
  5. Videoda aynı nesneyi kareler boyunca izlemek gerekiyorsa izleyici ekle (roboflow/trackers, Apache-2.0); çözünürlüğü ve izleyiciyi kendi kamerandan birkaç dakikalık kayıtla seç.
  6. Görsel hakkında serbest soru soruluyorsa [08.7](#k08-7).
- **Araçlar:** [ultralytics/ultralytics](./ultralytics__ultralytics/KART.md) · [opencv/opencv](./opencv__opencv/KART.md) · [roboflow/trackers](./roboflow__trackers/KART.md)
- **Alternatifler:** [rerun-io/rerun](./rerun-io__rerun/KART.md) (sonuçları görselleştirme)
- **Çıktı:** İşaretlenmiş görüntüler ve sayım tablosu.
- **Kontrol:** 10 görüntü gözle doğrulandı mı? ultralytics AGPL-3.0 lisanslı: kapalı bir üründe kullanmadan önce lisansı oku.

<a id="k08-6"></a>
## 08.6 · Metni sese çevirmek ya da sesli asistan kurmak

- **Tetikleyiciler:** seslendirme yap, metni sese çevir, tts, sesli asistan, sesli okuma, konuşma sesi üret
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Araç seçimi ve kurulum planı.
  - Yerel: Modeli bilgisayarda çalıştırmak.
  - Sen: Ses kullanım izni; birinin sesine benzetilecekse yazılı rıza.
- **Adımlar:**
  1. Türkçe desteğini ve lisansı KART'tan kontrol et.
  2. Kısa bir metinle dene ve telaffuzu dinle.
  3. Telefon ya da web üzerinden konuşan bir asistan gerekiyorsa platforma geç: dograh.
  4. Başkasının sesini taklit etmek rıza ister. Ses klonlama araçları bu yüzden rafta, Karantina'da.
- **Araçlar:** [QwenAudio/CosyVoice](./QwenAudio__CosyVoice/KART.md)
- **Alternatifler:** [dograh-hq/dograh](./dograh-hq__dograh/KART.md) (sesli asistan platformu)
- **Çıktı:** Ses dosyası ya da çalışan bir asistan denemesi.
- **Kontrol:** Türkçe telaffuz dinlendi mi? Ses ve metin için izin var mı?

<a id="k08-7"></a>
## 08.7 · Görseli anlamak: görsel arama, etiketleme, görsel soru-cevap

- **Tetikleyiciler:** benzer görselleri bul, benzer fotoğrafları bul, görsel arama, fotoğrafları etiketle, görselde ne var, resmi açıkla, görselleri sınıflandır, ekran görüntüsünü oku, clip
- **Boy:** M
- **Görev dağılımı:**
  - Beyin: Yöntem seçimi, kod ve kontrol. Görsel okuyabilen bir modelse az sayıda görseli kendisi inceler.
  - Yerel: Çok sayıda görselde CLIP ya da LLaVA'yı bilgisayarda çalıştırmak; gizli görseller için de bu.
- **Adımlar:**
  1. İşin türünü seç ([model-haritasi.md §1](../../00-dusunce-sistemi/model-haritasi.md)):
     - Benzer görsel bulmak ya da hazır bir etiket listesiyle ayırmak: CLIP. Her görsele bir vektör verir; arama ucuzdur.
     - Görsel hakkında serbest soru, açıklama ya da içindeki yazıyı okumak: görsel-dil modeli (LLaVA ya da görsel girdili bir sohbet modeli). Taranmış belge için [06.3](../06-rag-veri/GOREVLER.md#k06-3).
  2. 10 görselle pilot yap; etiketleri gözle kontrol et.
  3. Binlerce görsel varsa vektörleri bir kez hesaplayıp sakla; aramayı vektörler üzerinde yap.
- **Araçlar:** [openai/CLIP](./openai__CLIP/KART.md) · [mlfoundations/open_clip](./mlfoundations__open_clip/KART.md) · [haotian-liu/LLaVA](./haotian-liu__LLaVA/KART.md)
- **Alternatifler:** [deepseek-ai/Janus](./deepseek-ai__Janus/KART.md)
- **Çıktı:** Etiket tablosu ya da benzerlik listesi; açıklama istendiyse metin.
- **Kontrol:** Pilotun 10 görseli doğru mu? İnsan yüzü içeren görseller ücretsiz bir servise gitmedi mi?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [Anil-matcha/Open-Generative-AI](./Anil-matcha__Open-Generative-AI/KART.md): Karantina: "sansürsüz" görsel ve video üretimi; kötüye kullanım riski. Görsel için 08.2
- [hypit-ai/hypit](./hypit-ai__hypit/KART.md): Karantina: viral videoları kopyalar; telif riski. Video için 08.4
- [CorentinJ/Real-Time-Voice-Cloning](./CorentinJ__Real-Time-Voice-Cloning/KART.md): Karantina: ses klonlama; rıza ve sahte ses riski. Seslendirme için 08.6
- [ahujasid/mcp-for-blender](./ahujasid__mcp-for-blender/KART.md): Blender'ı bir YZ ile yönetmek; 3B iş için bu rehberde kart yok
- [ruvnet/RuView](./ruvnet__RuView/KART.md): WiFi sinyaliyle algılama; deneysel, bu rehberde kart yok
