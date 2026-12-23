# Rehber protokolü: ayrıntılar

> Rehber becerisinin (`global/beceriler/rehber/SKILL.md`) yalnızca gerektiğinde açılan bölümleri. Protokol hangi bölümü açacağını adıyla söyler; dosyanın tamamını okuma.

<a id="kart-yok"></a>
## 1. Kart bulunamazsa

- İş birden çok dala dokunuyorsa `00-dusunce-sistemi/baglantilar.md` §4 reçetelerine bak.
- Hiçbir kart uymuyorsa `00-dusunce-sistemi/README.md` §3 karar ağacıyla dalı seç ve o dalın `README.md` sayfasını oku. İlk satıra `Kart: yok` yaz ve hangi dalın README'sine baktığını ekle.

<a id="dagitim"></a>
## 2. Görev dağıtımı ve devir

**Ortam:** Elindeki araçlara bak, aracın adına değil. Dosya okuyabiliyor musun? Komut çalıştırabiliyor musun (kabuk)? Alt ajan başlatabiliyor musun? Web'e erişebiliyor musun? Rolleri bu cevaplara göre eşle:

| Rol | Kim | Ne zaman? |
|---|---|---|
| Beyin | Sen | Anlamak, plan, karar, zor kod, son kontrol |
| Okuyucu | Ucuz modelli okuma alt ajanı. Claude Code'da `Explore` ve `ozetleyici` (eklentiyle kurulduysa `yz-rehber:Explore` ve `yz-rehber:ozetleyici`). Alt ajan yoksa hedefli okumayı sen yaparsın | Çok dosya okumak; uzun log ya da belge özetlemek |
| Ücretsiz API | Kabuk varsa `python -I <kök>/araclar/devret.py gonder ...` (sağlayıcıyı kendisi seçer; anahtar yoksa çıkış kodu 3). Kabuk yoksa devir paketi: kullanıcı ücretsiz bir sohbete yapıştırır | 100'den fazla basit öğe; yalnızca gizli olmayan veri |
| Yerel | Kabuk ve Ollama varsa `devret.py --saglayici ollama` | Gizli veri içeren basit iş |
| Kullanıcı | — | Hesaplar, ödeme, yayımlama, silme, gizli kararlar |

**Ucuz model bu işi görür mü? Kararı sen verirsin:**
1. İşin türünü ve gereken en düşük seviyeyi `model-haritasi.md` §3 tablosundan bul. Arama, benzerlik ve kümeleme işleri sohbet modeline değil, gömme modeline gider.
2. Kuralı tek cümleyle yazabiliyorsan ve sonucu ucuza kontrol edebiliyorsan aday modele bir **pilot** gönder: 20 öğelik bir grup (`devret.py --grup 20 --sinir 20`).
3. Pilotu kendin kontrol et. Hata yoksa kalanını gönder ve sonuçtan rastgele 10 öğeyi `orneklem.py` ile kendin denetle (10'da 2 ya da daha fazla hata: işi kendin yap). Hata varsa prompt'u bir kez düzelt ve pilotu yinele. Yine hata çıkarsa bir üst seviyeye geç ya da işi kendin yap.

Planda her devir için yaz: hangi model, pilot sonucu, neden yeterli. Devir paketi ve dört devir sorusu: `00-dusunce-sistemi/gorev-dagitimi.md`.

**Sağlayıcı adını listeden al.** Ücretsiz API'ler yalnızca `devret.py liste` komutunun ya da `model-haritasi.md` §4'ün gösterdikleridir. Claude'un ve OpenAI'nin ücretsiz API katmanı yoktur [Genel Bilgi].

<a id="repo"></a>
## 3. Repo seçimi ve edinme merdiveni

**Repo seçimi:** Kartta birden çok repo varsa her birinin `KART.md` dosyasının ilk 15 satırını (Durum, varsa Ölçüm ve Bilinen tuzaklar) oku ve **Durum** satırına göre seç; tuzakları uygula: Önerilir → Kullanılabilir → Dikkatli → Eskimiş. Karantina etiketli repoyu yalnızca kullanıcı açıkça isterse kullan. Kartın **Araçlar** satırı ilk seçimdir; **Alternatifler** satırı, ilk seçim uymazsa bakılacak yedeklerdir.

**Edinme merdiveni:** Gereken bilgiye en alttaki basamaktan ulaş, yetmezse bir üste çık:
1. KART'ın "Hızlı kullanım" ve "README başlıkları" bölümleri.
2. `belgeler/` içinde tek bir dosya.
3. `kaynak/` doluysa yalnızca gereken dosya. `kod/` klasörleri izin kuralıyla kapalıdır; kullanıcı açıkça izin verirse okunur.
4. Paket ya da model kurmadan önce `python -I <kök>/araclar/kurulum_kapisi.py` çalıştır; `DUR` derse kurma. Kurarken `pip --no-cache-dir` kullan, iş bitince indirilenleri sil. `kaynak/` boşsa, repo Karantina değilse ve kabuk varsa kodu indir: `& "<kök>\araclar\guncelle.ps1" -Cek sahip/repo` (Windows PowerShell). Başka sistemde: KART'ın "Nasıl kullanılır?" bölümündeki `git submodule` komutu.
5. İndiremezsen kullanıcıya şunu yaz: "Bu iş için **sahip/repo** gerekli (Durum: …). İndiremedim: <neden>. Şu komutla indir: `…` ya da şu adrese bak: https://github.com/sahip/repo. Onsuz devam edersem <ne eksik kalır>."
6. Arşivde uygun repo yoksa bunu açıkça söyle. Dışarıdan bir aday önerirsen [Doğrulanamadı] diye etiketle ve kurmadan önce kart 10.4'ü uygula.
