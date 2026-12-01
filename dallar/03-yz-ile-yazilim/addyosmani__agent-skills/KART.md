# addyosmani/agent-skills

> Production-grade engineering skills for AI coding agents.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/addyosmani/agent-skills |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 120.435 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 2.1 MB |
| Son push | 2026-11-24 |
| Konular | agent-skills, antigravity, claude-code, codex, cursor, skills |
| Kopya | 280 dosya, 1.4 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Production-grade engineering skills for AI coding agents.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```bash
npx skills add addyosmani/agent-skills            # install all 26 skills
npx skills add addyosmani/agent-skills --list     # browse before installing
```

**Quick Start**

```bash
npx skills add addyosmani/agent-skills --skill code-review-and-quality   # five-axis review before merge
npx skills add addyosmani/agent-skills --skill interview-me              # requirements interrogation, one question at a time
npx skills add addyosmani/agent-skills --skill test-driven-development   # red-green-refactor, enforced
```

**Quick Start**

```text
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Process, not prose. Skills are workflows agents follow, not reference docs they read. Each has steps, checkpoints, and exit criteria.
- Anti-rationalization. Every skill includes a table of common excuses agents use to skip steps (e.g., "I'll add tests later") with documented counter-arguments.
- Verification is non-negotiable. Every skill ends with evidence requirements - tests passing, build output, runtime data. "Seems right" is never sufficient.
- Progressive disclosure. The SKILL.md is the entry point. Supporting references load only when needed, keeping token usage minimal.

## README başlıkları (içerik haritası)

- Agent Skills
  - Commands
  - Quick Start
  - Adoption
  - All 26 Skills
    - Meta - Discover which skill applies
    - Define - Clarify what to build
    - Plan - Break it down
    - Build - Write the code
    - Verify - Prove it works
    - Review - Quality gates before merge
    - Ship - Deploy with confidence
  - Agent Personas
  - Reference Checklists
  - How Skills Work
  - Project Structure
  - Why Agent Skills?
  - How it compares
  - Contributing
  - Team

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/addyosmani__agent-skills/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile addyosmani/agent-skills`
