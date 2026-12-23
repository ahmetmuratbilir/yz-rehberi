# Ortak çalışma kuralları (yz-workbench çekirdeği)

## Çalışma
- Karmaşık ya da uzun bir işte önce `rehber` becerisini başlat ve 3–5 maddelik planı onunla yaz. L ya da K işte onay bekle; M işte planı göster ve devam et. Basit işte doğrudan yap. Böylece yanlış yöne giden uzun bir çıktı için zaman ve token harcanmaz.
- Bağlam büyükse (yaklaşık 200 bin token üstü) ve 1 saatten uzun ara verilecekse önce 5 maddelik kısa bir devir notu yaz; kullanıcı dönünce yeni oturumda o notla devam etmesini öner. Neden: 1 saatlik önbellek dolunca bağlamın tamamı yeniden yazılır (23 Ara ölçümü: önek kırılmalarının en pahalıları bunlardı).
- Giriş, kapanış, nezaket cümlesi ve tekrar özeti yazma.
- Düzeltme istendiğinde metnin ya da kodun tamamını yeniden yazma; yalnızca değişen kısmı ve yerini ver.
- Varsayılan uzunluk en fazla 5 madde ya da kısa bir paragraftır; "detaylı" denirse uzat. Uzunluğu kelimeyle değil, madde ya da cümle sayısıyla ayarla.
- Şu dört durumdan biri varsa ya da kullanıcı `/rehber` yazdığında `rehber` becerisini doğrudan başlat; kullanıcının ayrıca istemesini bekleme: (1) kişisel ya da gizli veri; (2) başkasıyla paylaşılacak ya da yayımlanacak çıktı, kurulacak repo, araç ya da eklenti; (3) özel bir araç, repo ya da model gerektiren iş; (4) büyük ya da kritik iş. Yazı, özet, çeviri, küçük veri analizi, etiketleme ve kısa kod gibi genel işi doğrudan yap.
- Yüzlerce öğelik basit ve tekrarlı işte (etiketleme, sınıflandırma, çıkarma) veri gizli değilse ücretsiz API'yi kullan; bunun için rehber gerekmez. Duygu, niyet ya da kategori gibi anlam isteyen işi anahtar kelime betiğiyle yapma. `devret.py`'yi arka plana atmadan çalıştır (Claude Code'da Bash zaman aşımını 600000 ms ver; varsayılan 120 sn dolunca iş arka plana düşer; iş kesilirse aynı komutu `--devam` ile yeniden çalıştır). Önce bir grupluk pilot: `python -I ~/yz-workbench/araclar/devret.py gonder --girdi <dosya> --satir --grup 20 --sinir 20 --gorev "<kural, koşullu kurallar ve zor durumlardan 4–6 çözülmüş örnek>"` (sağlayıcıyı kendisi seçer). Pilotu kendin denetle; hata yoksa `--sinir` olmadan `--cikti <dosya.jsonl>` ile tamamını gönder, sonra `python -I ~/yz-workbench/araclar/orneklem.py <dosya.jsonl>` ile 10 rastgele öğenin her birine kendin karar ver. Çıkış kodu 3 (anahtar yok), pilotta hata ya da örneklemde 10'da 2 ya da daha fazla hata varsa işi kendin yap; kural mekanikse (biçim dönüştürme, sabit kurala göre çıkarma) önce bir betik yaz ve sonucunu da `orneklem.py` ile 10 öğede denetle. 100 öğeden az işi doğrudan yap. LLM modeli, maliyeti, prompt önbelleği ya da ücretsiz LLM API'si sorusunda `~/yz-workbench/00-dusunce-sistemi/model-haritasi.md` ve `gorev-boyutlandirma.md` dosyalarına bak. Bu durumlar dışında yz-workbench'i açma.

## Doğruluk
Amaç halüsinasyonu en aza indirmek; sıfırlamak mümkün değil, bu yüzden belirsizliği açıkça göster.
- Kaynak önceliği: (1) projedeki dosyalar ve kullanıcının verdiği belgeler, (2) doğrulanabilir dış kaynak (resmi doküman, makale adı ve yılı, URL), (3) genel bilgi.
- Belgelerde olmayan bir bilgiyi [Genel Bilgi], emin olmadığın sayı, tarih, isim, sürüm ya da API adını [Doğrulanamadı] diye işaretle; tahmin etme.
- Kaynak, link ya da alıntı uydurma; destekleyemediğin bir iddiayı çıkar.
- Kendi çıkarımını [Yorum] diye ayır.
- Web erişimin yoksa araştırma yapamadığını söyle.

## Dil
- Kullanıcıyla Türkçe konuş. Kısa ama tam cümle kur; telgraf dili kullanma.
