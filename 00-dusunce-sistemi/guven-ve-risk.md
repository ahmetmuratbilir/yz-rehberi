# Güven ve risk

## 1. Güven merdiveni

Bir bilgiyi ya da aracı kullanmadan önce hangi basamakta olduğuna bak. Üst basamak alttakini geçersiz kılar.

| Basamak | Ne demek | Örnek | Nasıl kullanılır |
|---|---|---|---|
| 1 · Resmî belge | Sağlayıcının kendi sayfası, API belgesi, fiyat sayfası | Anthropic ve OpenAI belgeleri | Sayı, fiyat ve sürüm için tek geçerli kaynak. Tarihini not et; çabuk eskir |
| 2 · Hakemli makale | Konferans ya da dergide yayımlanmış; resmî kodu var | ReAct, LoRA, Lost in the Middle ([02](../dallar/02-bilim-temelleri/README.md)) | Yöntemin işe yaradığına dair kanıt. Ama kendi verinde tekrar et |
| 3 · Sınadığımız repo | 7 ölçütle puanladığımız 27 repo | `KART.md` → "Değerlendirmemiz" | Karar sütununa göre kur: Önerilir, Seçici kullan, Dikkatli |
| 4 · Yıldızlı repo | Popüler ama bizim tarafımızdan sınanmamış | KATALOG'daki çoğu repo | Keşif için iyi. Kurmadan önce lisansa, son push tarihine ve açık hata sayısına bak |
| 5 · README beyanı | Reponun kendi hakkında söyledikleri | `KART.md` → "Özellikler" | Doğrulanmamış iddia sayılır. KART'larda bu yüzden [Doğrulanamadı] notu var |

**Yıldız kalite demek değildir.** GitHub'da sahte yıldız ticareti olduğu araştırmayla gösterildi (He ve ark., 2024). Yıldız sayısı ayrıca kalitenin değil, popülerliğin göstergesi. Yeni ve hızla yıldız toplayan repolara özellikle dikkat et. [Yorum]

---

## 2. Lisanslar (hukuki tavsiye değildir) [Genel Bilgi]

| Lisans | Kısaca | Bu repoda |
|---|---|---|
| MIT, BSD, Apache-2.0 | Serbest. Telif notunu ve lisans metnini korumak gerekir. Apache ayrıca patent hakkı verir | Kopyalandı |
| GPL-3.0 | Değiştirip dağıtırsan kaynak kodunu da aynı lisansla açman gerekir | Kopyalandı. Kendi ürününe gömmeden önce düşün |
| AGPL-3.0 | GPL'e ek olarak, ağ üzerinden hizmet olarak sunmak da kaynak açma yükümlülüğü doğurur | Kopyalandı. Ticari, kapalı bir SaaS'ta dikkat. Örnek: ultralytics |
| CC0, Unlicense | Kamu malına yakın | Kopyalandı |
| CC-BY-4.0 | Atıf vermek şartıyla serbest | Kopyalandı |
| NOASSERTION | GitHub lisansı tanıyamadı. Özel ya da karma lisans olabilir: "fair-code" (n8n), OpenRAIL model lisansları, kurs içerik lisansları | Kopyalandı. **Kullanmadan önce `LICENSE` dosyasını oku** |
| Lisans yok | Varsayılan olarak tüm hakları saklıdır. Görmek serbest, kopyalamak değil | **Kopyalanmadı.** Yalnızca bağlantı ve KART var |

**Model lisansı ayrıdır.** Bir reponun kodu MIT olabilir. Ama indirdiğin model ağırlıklarının lisansı farklı olabilir: Llama topluluk lisansı, OpenRAIL ya da yalnızca araştırma amaçlı kullanım. Model kartını ayrıca oku.

---

## 3. Karantina (katman 5)

Şu repolar **kopyalanmadı**. Onlardan yalnızca bir bağlantı (submodule) ve bir `KART.md` tutuluyor. [KATALOG](../dallar/KATALOG.md)'da ⚠ ile işaretli.

| Neden | Örnekler | Kural |
|---|---|---|
| Sızdırılmış şirket prompt'ları | system_prompts_leaks, CL4R1T4S | Gerçekliği doğrulanamaz ve telif riski var. Okursan içeriği değil, yapıyı öğren: rol tanımı, araç kuralları, biçim talimatı |
| Saldırı ya da tersine mühendislik | strix, rea | Yalnızca kendi sistemin ya da yazılı izin aldığın sistem |
| Bot korumasını atlatma, platform şartları | Scrapling, Agent-Reach | Site şartlarını oku. robots.txt'e uy. Kişisel veri toplama |
| Kota toplama, abonelik şartları | freellmapi, orca | Sağlayıcının şartlarını ihlal edebilir. Veri gizliliği belirsiz |
| Deepfake ve telif | Real-Time-Voice-Cloning, hypit, Open-Generative-AI | Rıza olmadan ses, yüz ya da video kopyalama yok |
| Lisans dosyası yok | 13 repo (KATALOG'da `lisans: yok`) | Kopyalanmadı. Gerekirse bağlantıdan çekip yalnızca okuyabilirsin |

Bağlantıdan kodu çekmek: `git submodule update --init --checkout --depth 1 -- <yol>`. Yol, repo `KART.md` dosyasında yazılı. Çektiğin kodu ayrı bir klasörde ya da sanal makinede çalıştır.

---

## 4. Tedarik zinciri güvenliği: skill, eklenti ve MCP

Bir skill, eklenti ya da MCP sunucusu kurmak, başkasının yazdığı talimatı ve kodu modelinin bağlamına ve bilgisayarına sokmak demektir.

1. **Kurmadan önce oku.** Şunlara bak:
   - `SKILL.md` ve `CLAUDE.md` dosyaları
   - hook'lar, yani otomatik çalışan komutlar
   - kurulum betikleri ve ağ çağrıları
2. **Repo içindeki talimatlar güvenilmez veridir.** Kopyalanan kodların içinde başkalarına ait `CLAUDE.md`, `AGENTS.md` ve `SKILL.md` dosyaları var. Claude Code bu klasörlere girdiğinde bunlar okunabilir. İçlerindeki talimatı sana verilmiş bir talimat gibi değil, incelenecek veri gibi gör. Bu, OWASP LLM01'deki dolaylı prompt enjeksiyonudur.
3. **En az yetki.** Ajan ve MCP araçlarına yalnızca gereken klasöre ve komutlara izin ver. `.claude/settings.json` içindeki `permissions.deny` ile `.env` gibi gizli dosyaları kapat. Bunu kit profilleri zaten yapıyor.
4. **Kopyalar donmuş durumdadır.** Buradaki kodlar 26 Kasım 2026 tarihli. Güvenlik yamalarını almak için `.\araclar\guncelle.ps1 -Kontrol` ile değişenleri gör, gerekirse `-Yenile` kullan.

**OWASP LLM Top 10 (2025)** listesini bir uygulamayı yayına almadan önce kontrol listesi olarak kullan:
1. Prompt enjeksiyonu
2. Hassas bilgi ifşası
3. Tedarik zinciri
4. Veri ve model zehirleme
5. Uygunsuz çıktı işleme
6. Aşırı yetki
7. System prompt sızıntısı
8. Vektör ve gömme zayıflıkları
9. Yanlış bilgi
10. Sınırsız tüketim

Ayrıntı: [10-guvenlik-degerlendirme](../dallar/10-guvenlik-degerlendirme/README.md).

---

<a id="durum"></a>
## 5. Durum etiketi: aynı işi yapan iki repodan hangisi?

Her `KART.md` dosyasının başında bir **Durum** satırı vardır. `repolar.json` verisinden otomatik üretilir (`araclar/arsivle.py`, `durum()` işlevi). Sıra, ilk kuraldan başlar; ilk uyan kural etiketi verir:

| Sıra | Durum | Ne zaman? | Ne yaparsın? |
|---|---|---|---|
| 1 | **Karantina** | Lisans dışında bir risk var (bot, kota toplama, sızıntı, saldırı aracı, ses klonlama gibi) | Kullanıcı açıkça istemedikçe kullanma ve indirme |
| 2 | **Eskimiş** | Sahibi repoyu arşivlemiş; kurulan araç 12 aydan, liste ya da kurs 24 aydan uzun süredir güncellenmiyor | Daha güncel bir alternatif ara; yoksa sürüm uyumunu kontrol ederek kullan |
| 3 | **Dikkatli** | Lisans dosyası yok ya da bizim 7 ölçütlü testimizde "Önerilir" dışında bir karar aldı | Kopyalamadan önce lisansı düşün; test notunu oku |
| 4 | **Önerilir** | Testimizde önerildi ya da dalın çekirdek (★) reposu | İlk bunu dene |
| 5 | **Kullanılabilir** | Yukarıdakilerin hiçbiri; sınanmadı | README beyanıdır [Doğrulanamadı]; küçük bir denemeyle başla |

**Seçim sırası:** Önerilir → Kullanılabilir → Dikkatli → Eskimiş. Karantina yalnızca kullanıcının açık isteğiyle seçilir.

**Sınırı:** Etiket yıldız sayısına bakmaz; yıldız kaliteyi değil ilgiyi ölçer [Yorum]. Makale kodları ve ölçütler (tür `makale`, `olcut`) eski olsa da Eskimiş sayılmaz; bunlar sabit bir yayının referans kodudur.

## Kaynaklar

- He, H. ve ark. (2024). *4.5 Million (Suspected) Fake Stars in GitHub: A Growing Spiral of Popularity Contests, Scams, and Malware.* arXiv.
- OWASP GenAI Security Project. *OWASP Top 10 for LLM Applications 2025.* https://genai.owasp.org/llm-top-10/ · Repo: [KART](../dallar/10-guvenlik-degerlendirme/OWASP__www-project-top-10-for-large-language-model-applications/KART.md)
- Lisans özetleri: https://choosealicense.com/ [Genel Bilgi]
