# 03 · Görev kartları: YZ ile yazılım geliştirme

Her kart bir işi baştan sona anlatır; YZ yalnızca eşleşen kartı okur. Roller: **Beyin** ana oturumdaki güçlü model · **Okuyucu** Haiku alt ajanı · **Ücretsiz API** `devret.py`, yalnızca gizli olmayan veri · **Yerel** Ollama · **Sen** kullanıcı. Ayrıntı: [gorev-dagitimi.md](../../00-dusunce-sistemi/gorev-dagitimi.md).

<a id="k03-1"></a>
## 03.1 · Yeni bir projeye YZ kurulumu

- **Tetikleyiciler:** yeni proje, claude code kurulumu, proje başlat, claude.md yaz, init, projeye kit kur
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Kurulum ve kontrol.
  - Sen: Profili seçme.
- **Adımlar:**
  1. Profili seç: `yazilim`, `web-seo` ya da `akademik-ders`.
  2. Önce deneme: `& "$HOME\yz-workbench\init-ai.ps1" -Profil <ad> -Dene`. Sonra `-Dene` olmadan çalıştır. Betik var olan dosyaların üzerine yazmaz.
  3. Claude Code'u o klasörde yeniden aç; `/context` ile çekirdeğin ve profilin yüklendiğini gör.
  4. Bir hafta yalnızca katman 0 ve 1 ile çalış: ölçüm ve tek bir yöntem skill'i.
- **Araçlar:** [jarrodwatts/claude-hud](./jarrodwatts__claude-hud/KART.md) · [obra/superpowers](./obra__superpowers/KART.md) · `init-ai.ps1`
- **Alternatifler:** Başka kodlama ajanları: [google-gemini/gemini-cli](./google-gemini__gemini-cli/KART.md) · [codewhale-hq/Codewhale](./codewhale-hq__Codewhale/KART.md) · [deepseek-ai/deepseek-harness](./deepseek-ai__deepseek-harness/KART.md) · [farion1231/cc-switch](./farion1231__cc-switch/KART.md); Çalışma biçimi skill'leri: [addyosmani/agent-skills](./addyosmani__agent-skills/KART.md) · [multica-ai/andrej-karpathy-skills](./multica-ai__andrej-karpathy-skills/KART.md) · [DietrichGebert/ponytail](./DietrichGebert__ponytail/KART.md) · [garrytan/gstack](./garrytan__gstack/KART.md) · [affaan-m/ECC](./affaan-m__ECC/KART.md) · [thedotmack/claude-mem](./thedotmack__claude-mem/KART.md) (oturumlar arası hafıza)
- **Çıktı:** Kurulan dosyaların listesi ve `/context` özeti.
- **Kontrol:** Aynı katmandan iki yöntem skill'i kurulmamış mı?

<a id="k03-2"></a>
## 03.2 · Özellik eklemek ya da hata düzeltmek

- **Tetikleyiciler:** özellik ekle, bug, hata var, düzelt, çalışmıyor, refactor, kodu değiştir, er diyagramı, veritabanı şeması, şema tasarla, tablo bağlantısı, migration, sql şeması
- **Boy:** M; çok dosyalı ya da mimari bir değişiklikse L
- **Görev dağılımı:**
  - Okuyucu (Explore): İlgili dosyaları bulma.
  - Beyin: Plan, test ve kod.
  - Sen: L işlerde plan onayı.
- **Adımlar:**
  1. İşi tek cümleyle ve bir kabul ölçütüyle yaz.
  2. İlgili dosyaları Explore ile bul. Yol belliyse doğrudan oku.
  3. Hatada önce sorunu yeniden üret: başarısız bir test yaz, sonra düzelt.
  4. Değişikliği küçük tut; ilgisiz dosyalara dokunma.
  5. Testleri çalıştır. Geçmiyorsa bunu açıkça söyle.
  6. Veri modeli değişiyorsa şemayı gerçek veritabanında kur, duman testi yaz ve diyagramı elle değil şemadan üret.
- **Araçlar:** [obra/superpowers](./obra__superpowers/KART.md) · kuruluysa `tdd` ve `diagnosing-bugs` skill'leri
- **Çıktı:** Değişen dosyalar, test sonucu ve kalan risk.
- **Kontrol:** Test önce kırmızı, sonra yeşil mi oldu? Kullanıcı istemeden commit yapılmadı mı?

<a id="k03-3"></a>
## 03.3 · Büyük bir kod tabanını anlamak

- **Tetikleyiciler:** bu proje nasıl çalışıyor, mimari, kod haritası, nereden başlamalıyım, codebase, kodu anlat, bu kodu anla, kod ne yapıyor
- **Boy:** M
- **Görev dağılımı:**
  - Okuyucu: Klasörlerin ve giriş noktalarının taranması.
  - Beyin: Mimari özet ve diyagram.
- **Adımlar:**
  1. README, paket dosyaları ve giriş noktalarıyla başla.
  2. Explore'a "çok kapsamlı" bir tarama ver: modüller, veri akışı, dış bağımlılıklar.
  3. Kod tabanı büyükse ve sık soru sorulacaksa bir bilgi grafiği kur.
  4. Bir akış diyagramı ve 10 maddelik özet çıkar.
- **Araçlar:** [Graphify-Labs/graphify](./Graphify-Labs__graphify/KART.md) · [colbymchenry/codegraph](./colbymchenry__codegraph/KART.md) · [tt-a1i/archify](./tt-a1i__archify/KART.md)
- **Çıktı:** Modül tablosu ve akış diyagramı.
- **Kontrol:** Her iddia bir dosya yoluyla destekleniyor mu?

<a id="k03-4"></a>
## 03.4 · Kütüphanenin güncel belgesiyle kod yazmak

- **Tetikleyiciler:** son sürüm, api değişti, kütüphane belgesi, deprecated, bu fonksiyon yok, sürüm farkı
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Belgeyi okuma ve kod.
- **Adımlar:**
  1. Paket sürümünü projeden oku: `package.json`, `requirements.txt` ya da `pyproject.toml`.
  2. context7 MCP kuruluysa o sürümün belgesini çek; değilse resmî belgeyi web'den aç.
  3. Kodu belgedeki imzayla yaz; tahmin etme.
  4. Çalıştırıp dene.
- **Araçlar:** [upstash/context7](./upstash__context7/KART.md)
- **Çıktı:** Çalışan kod ve kullanılan belge bağlantısı.
- **Kontrol:** Fonksiyon ve parametre adları belgede birebir var mı?

<a id="k03-5"></a>
## 03.5 · Claude Code'da token harcamasını düşürmek

- **Tetikleyiciler:** limit doldu, çok token harcıyor, pahalı, bağlam doldu, context doldu, kotam bitti
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Ölçüm ve ayar.
  - Okuyucu: Uzun aramaların ve logların ana bağlamdan çıkarılması.
- **Adımlar:**
  1. `/context` ve claude-hud ile neyin yer tuttuğunu gör.
  2. Uzun komut çıktıları çoksa rtk kur. Uzun aramaları Explore'a, uzun logları `ozetleyici`'ye ver.
  3. Oturum ortasında `/model` değiştirme. Süreklilik gerekmiyorsa `/clear` kullan.
  4. Kullanılmayan MCP sunucularını kapat.
  5. Değişiklikten önce ve sonra aynı işte ölç.
- **Araçlar:** [rtk-ai/rtk](./rtk-ai__rtk/KART.md) · [jarrodwatts/claude-hud](./jarrodwatts__claude-hud/KART.md) · [gorev-boyutlandirma.md §3–4](../../00-dusunce-sistemi/gorev-boyutlandirma.md)
- **Alternatifler:** [headroomlabs-ai/headroom](./headroomlabs-ai__headroom/KART.md) (araç çıktısını sıkıştırır) · [JuliusBrussee/caveman](./JuliusBrussee__caveman/KART.md)
- **Çıktı:** Önce ve sonra ölçümü ile yapılan ayarlar.
- **Kontrol:** Tasarruf aynı iş üzerinde mi ölçüldü?

<a id="k03-6"></a>
## 03.6 · Bir iş için hazır skill, MCP sunucusu ya da eklenti bulmak

- **Tetikleyiciler:** mcp sunucusu var mı, hazır skill bul, eklenti bul, plugin bul, bunun için araç var mı, skill öner
- **Boy:** S
- **Görev dağılımı:**
  - Beyin: Aramak, adayları karşılaştırmak, güvenlik kontrolü.
  - Okuyucu: Uzun listelerde arama.
  - Sen: Kurma kararı.
- **Adımlar:**
  1. Önce bu arşivde ara: [KATALOG](../KATALOG.md) ve dalların görev kartları. Arşivdeki her repo Durum etiketlidir.
  2. Yoksa listelere bak. KART'larındaki README başlıklarından başla; ayrıntı için edinme merdivenini izle (protokol §5).
  3. En fazla 3 aday seç. Ölçütler: son güncelleme, lisans, ne kadar kullanıldığı.
  4. Kurmadan önce [10.4](../10-guvenlik-degerlendirme/GOREVLER.md#k10-4) güvenlik kontrolünü yap.
  5. Arşive eklemek istersen: `.\araclar\guncelle.ps1 -Ekle sahip/repo -Dal <dal> -Tur skill`.
- **Araçlar:** [hesreallyhim/awesome-claude-code](./hesreallyhim__awesome-claude-code/KART.md) · [punkpeye/awesome-mcp-servers](./punkpeye__awesome-mcp-servers/KART.md) · [heilcheng/awesome-agent-skills](./heilcheng__awesome-agent-skills/KART.md)
- **Alternatifler:** [github/awesome-copilot](./github__awesome-copilot/KART.md) · [composio-community/awesome-codex-skills](./composio-community__awesome-codex-skills/KART.md)
- **Çıktı:** En fazla 3 aday: ne yapar, durumu, riski, kurulum komutu [Doğrulanamadı].
- **Kontrol:** Her aday için 10.4 yapıldı mı? Aynı işi yapan kurulu bir araç zaten var mı?

<a id="raf"></a>
## Raf: kart gerektirmeyen ya da riskli repolar

Bu repolar bir görev kartına bağlı değil; nedenleri yanlarında. Bir iş bunlardan birini gerektiriyorsa önce KART'ını oku. Karantina olanları yalnızca kullanıcının açık isteğiyle kullan.

- [stablyai/orca](./stablyai__orca/KART.md): Karantina: abonelikle bot filosu çalıştırır, abonelik şartlarını çiğneyebilir
- [alchaincyf/nuwa-skill](./alchaincyf__nuwa-skill/KART.md): bir kişinin düşünme biçimini taklit eden skill; kişisel veri ve taklit riski taşıyan nadir bir iş
