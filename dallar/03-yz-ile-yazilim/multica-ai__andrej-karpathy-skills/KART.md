# multica-ai/andrej-karpathy-skills

> A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.

**Durum: Dikkatli** · lisans dosyası yok: kopyalama ve kullanma izni belirsiz · son güncelleme 2026-04-20 · lisans yok · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/multica-ai/andrej-karpathy-skills |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | — |
| Risk | Lisans dosyası yok: kopyalama izni belirsiz |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `2c606141936f1eeef17fa3043a72095b4765b9c2` (2026-11-26) |
| Lisans | Yok (tüm hakları saklı sayılır) |
| Yıldız | 235.717 (26 Kasım 2026) |
| Dil | — |
| Upstream boyutu | 0.0 MB |
| Son push | 2026-04-20 |
| Konular | — |

## Değerlendirmemiz

7 ölçütlü testte ortalama **2.9**, karar: **Dikkatli**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- State assumptions explicitly — If uncertain, ask rather than guess
- Present multiple interpretations — Don't pick silently when ambiguity exists
- Push back when warranted — If a simpler approach exists, say so
- Stop when confused — Name what's unclear and ask for clarification
- No features beyond what was asked
- No abstractions for single-use code
- No "flexibility" or "configurability" that wasn't requested
- No error handling for impossible scenarios
- If 200 lines could be 50, rewrite it
- Don't "improve" adjacent code, comments, or formatting
- Don't refactor things that aren't broken
- Match existing style, even if you'd do it differently
- If you notice unrelated dead code, mention it — don't delete it
- Remove imports/variables/functions that YOUR changes made unused
- Don't remove pre-existing dead code unless asked
- Fewer unnecessary changes in diffs — Only requested changes appear
- Fewer rewrites due to overcomplication — Code is simple the first time
- Clarifying questions come before implementation — Not after mistakes
- Clean, minimal PRs — No drive-by refactoring or "improvements"

## README başlıkları (içerik haritası)

- Karpathy-Inspired Claude Code Guidelines
  - The Problems
  - The Solution
  - The Four Principles in Detail
    - 1. Think Before Coding
    - 2. Simplicity First
    - 3. Surgical Changes
    - 4. Goal-Driven Execution
  - Install
  - Using with Cursor
  - Key Insight
  - How to Know It's Working
  - Customization
  - Tradeoff Note

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/multica-ai__andrej-karpathy-skills/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile multica-ai/andrej-karpathy-skills`

> **Uyarı:** Lisans dosyası yok: kopyalama izni belirsiz. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
