# yz-workbench

Claude Code için kişisel çalışma kiti. Ortak kurallar tek bir dosyada durur. Her proje klasörü yalnızca kendi alanına özel küçük bir profile bağlanır.

## Yapı

```text
yz-workbench/
├── global/CEKIRDEK.md            # Her projede geçerli ortak kurallar (≈389 token)
├── profiller/
│   ├── yazilim/                  # PROFIL.md (≈107 token) + settings.json
│   ├── web-seo/                  # PROFIL.md (≈120 token) + settings.json
│   └── akademik-ders/            # PROFIL.md (≈203 token) + settings.json
├── init-ai.ps1                   # Seçilen profili bir klasöre bağlar
└── README.md
```

Token sayıları OpenAI'nin tokenizer'ıyla ölçüldü ve yaklaşıktır; Claude'da biraz farklı çıkar. Bir projede yüklenen toplam talimat, çekirdek + bir profil ≈ 500–600 token.

İnsan için yazılmış belgeler bu kitin içinde değil, ders klasöründe duruyor ve modelin bağlamına girmiyor: `YZ_Ana_Rehber.md`, `YZ_Repo_Katalogu.md`, `YZ_Prompt_Sistemi.md`.

## Kurulum

1. **Kiti boşluksuz bir yola taşı.** Kitin yolu `CLAUDE.md` içinde bir `@...` bağlantısı olarak yazılıyor, ve boşluk içeren yollar bu bağlantıyı bozabilir. Şu anki yer (`yz dersi işletmeden`) boşluk içeriyor; betik bu yüzden çalışmayı reddeder. Önerilen yer `C:\Users\<kullanıcı>\yz-workbench`; betik bu yolu `~/yz-workbench` olarak yazar.
   - Ev klasöründeki yollar `~` ile kısaltılır. Yani kullanıcı adındaki boşluklar sorun olmaz; betik `@~/yz-workbench/...` yazar ve test edildi.
   - Claude Code'un `~` işaretini Windows'ta doğru çevirdiği ise ayrıca doğrulanmadı (5. adımda kontrol edilir).
   - Sorun çıkarsa kiti `C:\yz-workbench` gibi bir yere taşı. Betikte değişiklik gerekmez; bağlantıyı `@C:/yz-workbench/...` olarak yazar.
2. **Ortak çekirdeği bir kez bağla.** Önce deneme modu, sonra gerçeği:
   ```powershell
   & "$HOME\yz-workbench\init-ai.ps1" -Global -Dene
   & "$HOME\yz-workbench\init-ai.ps1" -Global
   ```
   - `~/.claude/CLAUDE.md` dosyanın önce yedeğini alır (`.bak`), sonra sonuna tek bir bağlantı satırı ekler; mevcut içerik silinmez.
   - `-Profil` vermezsen bulunduğun klasöre hiçbir dosya yazılmaz.
3. **Proje klasörüne gir ve önce deneme modunu çalıştır.** Çıktıda yalnızca `CLAUDE.md` ve `.claude\settings.json` görünmeli:
   ```powershell
   cd "C:\yol\projem"
   & "$HOME\yz-workbench\init-ai.ps1" -Profil web-seo -Dene
   ```
4. **Gerçek kurulum:** Aynı komutu `-Dene` olmadan çalıştır. Betik ev klasörüne, `~/.claude`'a ve sürücü köküne proje dosyası yazmayı reddeder. Bunun sebebi şu: ev klasöründeki bir CLAUDE.md, altındaki her projede yüklenir.
5. **Kontrol et.** Claude Code'u o klasörde yeniden aç ve `/context` yaz.
   - Çekirdeğin ve profilin göründüğünü kontrol et.
   - Aynı ekranda globalde açık eklentilerin (ör. searchfit-seo) ne kadar yer tuttuğunu da gerçek sayıyla görürsün.

**PowerShell izin hatası alırsan:** Windows yeni indirilen ya da oluşturulan `.ps1` dosyalarını engelleyebilir. Komutu şöyle çalıştır:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\yz-workbench\init-ai.ps1" -Profil yazilim -Dene
```

## Betiğin kuralları

- **Hiçbir şeyin üzerine yazmaz.**
  - Hedefte `CLAUDE.md` varsa dokunmaz; eklemen gereken satırı gösterir.
  - `.claude/settings.json` varsa dokunmaz; şablonun yerini gösterir.
  - Global dosyada aynı bağlantı zaten varsa yeniden eklemez.
- **Kopyalamaz, bağlar.** Proje klasörüne profilin kopyası değil, `@~/yz-workbench/profiller/.../PROFIL.md` satırı yazılır. Kitte bir kuralı değiştirdiğinde bu bütün projelere aynı anda yansır.
- **Erişim engeli:** `settings.json`, `.env` dosyalarının okunmasını engeller (Claude Code'un `permissions.deny` kuralı). Akademik profil ayrıca `arsiv/` klasörünü engeller ki eski sürümler bağlamı kirletmesin. Resmi bir `.claudeignore` dosyası bildiğim kadarıyla yok; doğru yol bu kural.

## Bilinen sınırlar

- **Test kapsamı:** Betik geçici bir kopyada test edildi:
  - yeni klasör, ikinci çalıştırma, zaten CLAUDE.md olan klasör
  - deneme modu, boşluklu yol
  - ev klasörü koruması, parametresiz çalıştırma
  - tek başına `-Global` (bulunduğu klasöre dosya yazmadı)

  `-Global` yalnızca deneme modunda test edildi; gerçek global dosyana dokunulmadı.
- **Eklentiler:** Eklentileri (ör. searchfit-seo) projeye göre açıp kapatmak bu kitin işi değil. Claude Code içinden `/plugin` ile yönet.
- **Uyumluluk:** Windows PowerShell 5.1 için yazıldı. Dosya Türkçe karakterler bozulmasın diye BOM'lu UTF-8 kaydedildi; düzenlersen bu kodlamayı koru.
