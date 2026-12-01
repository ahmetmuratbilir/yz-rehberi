# 07 · Web, SEO ve pazarlama

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Şu işlerde bu dala gelirsin:
- web sitesi içeriği
- anahtar kelime ve teknik SEO
- YZ cevap motorlarında görünürlük (GEO)
- pazarlama metni

## Hat (sırayla)

| Adım | Önce bunu (★) | Alternatif | Not |
|---|---|---|---|
| 1 · Anahtar kelime ve niyet | Kurulu `anahtar-kelime-analizi` skill'i ve searchfit-seo eklentisi | — | Veri kaynağı olarak Search Console, Keyword Planner ve SERP. Tahmine değil veriye dayan |
| 2 · Teknik SEO denetimi | AgriciDaniel/claude-seo | zubair-trabzada/geo-seo-claude (GEO ağırlıklı) | **Yalnızca birini kur.** İkisi de aynı denetimi yapar |
| 3 · Rakip ve içerik verisi | firecrawl ya da scrapy ([06](../06-rag-veri/README.md)) | — | robots.txt ve site şartları |
| 4 · Metin ve dönüşüm | coreyhaines31/marketingskills | blader/humanizer (dikkatli) | Ayrıntı aşağıda |
| 5 · Sayfa tasarımı | Nutlope/hallmark, pbakaus/impeccable ([08](../08-tasarim-medya/README.md)) | — | — |
| 6 · Doğrulama | [10](../10-guvenlik-degerlendirme/README.md) + [rehber Şablon 4](../../rehber/verimli-kullanim.md) | — | Sayı, tarih ve iddia kontrolü. Kaynaksız istatistik yayımlama |
| 7 · Ölçüm | Search Console (GSC MCP kuruluysa oradan) | — | Değişiklikten 4–8 hafta sonra karşılaştır [Genel Bilgi] |

**Başka:** AienTech/dossier ayrı bir araştırma ve dosyalama aracıdır; KART'ına bak.

## Kurallar

- **İçeriğin nasıl üretildiğinden çok, kullanıcıya yararlı olup olmadığı önemlidir.** Google'ın yayımlanmış tutumu bu yönde: insan ya da YZ üretimi fark etmez; amaç arama sıralamasını manipüle etmekse spam sayılır. [Genel Bilgi; resmî metni Google Search Central'da kontrol et]
- **"İnsan gibi göster" araçlarını tespitten kaçmak için değil, üslubu iyileştirmek için kullan.** Okuyucuyu yanıltmak marka riskidir. [Yorum]
- **Profil:** SEO projelerinde kiti `init-ai.ps1 -Profil web-seo` ile bağla. searchfit-seo şu an global kurulu. Yalnızca SEO projelerinde açık kalması için `/plugin` ile yönet ([repo değerlendirmesi §2](../../rehber/repo-degerlendirme.md)).

## Kaynaklar

- Google Search Central. *Google Search's guidance about AI-generated content* (Şubat 2023). [Doğrulanamadı: başlık ve tarih bu oturumda açılmadı]
- Repo puanları: [rehber/repo-degerlendirme.md](../../rehber/repo-degerlendirme.md) §4–5 (Pazarlama ve SEO).

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [coreyhaines31/marketingskills](./coreyhaines31__marketingskills/KART.md) | Dikkatli | skill | B | tam | MIT | 62.652 | Marketing skills for Claude Code and AI agents. CRO, copywriting, SEO, analytics, and growth engineering. |
| ★ | [AgriciDaniel/claude-seo](./AgriciDaniel__claude-seo/KART.md) | Dikkatli | skill | B | tam | MIT | 32.426 | Universal SEO skill for Claude Code. 26 sub-skills + 19 sub-agents covering technical SEO, E-E-A-T, schema, GE |
|  | [blader/humanizer](./blader__humanizer/KART.md) | Kullanılabilir | skill | B | tam | MIT | 73.592 | Agent skill that removes signs of AI-generated writing from text |
|  | [zubair-trabzada/geo-seo-claude](./zubair-trabzada__geo-seo-claude/KART.md) | Dikkatli | skill | B | tam | MIT | 11.859 | GEO-first SEO skill for Claude Code. Comprehensive AI search optimization for any website — citability scoring |
|  | [AienTech/dossier](./AienTech__dossier/KART.md) | Kullanılabilir | skill | B | tam | AGPL-3.0 | 5.504 | A self-hosted job search and resume builder app that writes tailored resumes and cover letters from your profi |

<!-- REPOLAR:SON -->
