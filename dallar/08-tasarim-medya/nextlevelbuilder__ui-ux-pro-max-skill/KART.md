# nextlevelbuilder/ui-ux-pro-max-skill

> An AI skill that provides design intelligence for building professional UI/UX across multiple platforms.

**Durum: Dikkatli** · 7 ölçütlü testte karar: Seçici kullan (3.9) · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `b73ee96f8d4ff7bbc279c52dadcd907ffe23629c` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 154.213 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 9.0 MB |
| Son push | 2026-11-25 |
| Konular | ai-skills, antigravity, claude, claude-code, codex, command-line, copilot, cursor-ai, html5, kiro, landing-page, mobile-ui, qoder, react, tailwindcss, trae, ui-design, uikit, windsurf-ai |
| Kopya | 753 dosya, 22.1 MB |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.9**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

An AI skill that provides design intelligence for building professional UI/UX across multiple platforms and frameworks.

## Hangi işte kullanılır?

- [08.1 · Arayüz ya da landing page tasarlamak](../../08-tasarim-medya/GOREVLER.md#k08-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```text
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

**Installation**

```bash
gh skill install nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max
```

**Installation**

```bash
# Install CLI globally
npm install -g ui-ux-pro-max-cli

# Go to your project
cd /path/to/your/project

# Install for your AI assistant
uipro init --ai claude      # Claude Code
uipro init --ai cursor      # Cursor
uipro init --ai windsurf    # Windsurf
uipro init --ai antigravity # Antigravity
uipro init --ai copilot     # GitHub Copilot
# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- 80 Searchable UI Styles (51 active) - Glassmorphism, Claymorphism, Minimalism, Brutalism, Neumorphism, Bento Grid, Dark Mode, AI-Native UI, and more
- 194 Color Palettes - Industry-specific palettes aligned 1:1 with the 194 product types
- 74 Font Pairings - Curated typography combinations with Google Fonts imports
- 25 Chart Types - Recommendations for dashboards and analytics
- 22 Tech Stacks - React, Next.js, Astro, Vue, Nuxt.js, Nuxt UI, Svelte, SwiftUI, React Native, Flutter, HTML+Tailwind, shadcn/ui, Jetpack Compose, Angular, Laravel, Three.js, JavaFX
- 141 UX Guidelines - Best practices, anti-patterns, accessibility rules, resilient text layout, compact labels, cancellable interactions, web maps (attribution, map accessibility, c
- 194 Reasoning Rules - Industry-specific design system generation (NEW in v2.0)
- Balanced heading wrapping is a progressive enhancement, not a guarantee that a
- Essential text must reflow without clipping at narrow widths, browser zoom, text
- Chip and tag collections should wrap or use an operable +n disclosure. A compact
- Badge meaning cannot rely on color alone. Interactive chips need native semantics,
- Rapid interactions may cancel animation, but the final semantic state, focus, and

## README başlıkları (içerik haritası)

- UI UX Pro Max
  - What's New in v2.0
    - Intelligent Design System Generation
    - How Design System Generation Works
    - 194 Industry-Specific Reasoning Rules
  - Features
    - Resilient Text and Compact UI
    - Style Taxonomy
  - 💎 Basic vs. Premium Version Comparison
    - 🟢 Basic Version (This Repository)
    - 🟡 Premium Version
  - Installation
    - Using Claude Marketplace (Claude Code)
    - Using GitHub CLI
    - Using CLI (Recommended)
    - Global Install (Available for All Projects)
    - Other CLI Commands
  - Prerequisites
  - Usage
    - Skill Mode (Auto-activate)
    - Workflow Mode (Slash Command)
    - Example Prompts
    - Apply a theme to an existing app
    - How It Works
    - Supported Stacks
  - Examples
    - Before/after: ops dashboard
  - Design System Command (Advanced)
    - RTL Compatibility (--rtl)
    - Persist Design System (Master + Overrides Pattern)
  - Architecture & Contributing
    - For Users
    - Catalog provenance and refresh
  - Automated Releases
  - Troubleshooting
    - Claude Code reports response exceeded the ... output token maximum
    - uipro: unknown command 'uninstall' or unknown command 'update'
    - uipro uninstall says "No installed AI skill directories detected"
    - Claude.ai's "Upload a skill" dialog says "Zip contains too many files (maximum 200)"
    - Claude Marketplace install fails with "Zip file contains a symbolic link"
    - npm install -g ui-ux-pro-max-cli fails with permission error
    - Python not found when running design system commands
    - Design system output is cut off / fields truncated
  - Compatible Agents

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/nextlevelbuilder__ui-ux-pro-max-skill/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile nextlevelbuilder/ui-ux-pro-max-skill`
