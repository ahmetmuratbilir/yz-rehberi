# affaan-m/ECC

> The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.

**Durum: Dikkatli** · 7 ölçütlü testte karar: Dikkatli (3.1) · son güncelleme 2026-11-23 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/affaan-m/ECC |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 1 · Çalışma motoru |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 310.737 (26 Kasım 2026) |
| Dil | JavaScript |
| Upstream boyutu | 62.8 MB |
| Son push | 2026-11-23 |
| Konular | ai-agents, anthropic, claude, claude-code, developer-tools, llm, mcp, productivity |
| Kopya | 177 dosya, 2.0 MB; 1641 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.1**, karar: **Dikkatli**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

Use the guided setup or native plugin commands. Both install the same ecc@ecc plugin. Choose one and do not stack a full manual Claude install on top.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Recommended: universal guided setup**

```bash
npx ecc-universal@2.2.3 setup
```

**Recommended: universal guided setup**

```powershell
   node --version
   git --version
   claude --version
```

**Recommended: universal guided setup**

```powershell
   npx ecc-universal@2.2.3 setup
```

## Özellikler (README'den otomatik)

- AGENTS.md at root is the universal cross-tool file (read by Claude Code, Cursor, Codex, and OpenCode; GitHub Copilot uses .github/copilot-instructions.md instead)
- DRY adapter pattern lets Cursor reuse Claude Code's hook scripts without duplication
- Skills format (SKILL.md with YAML frontmatter) works across Claude Code, Codex, OpenCode, and GitHub Copilot CLI
- Codex's narrower native hook set is supplemented by AGENTS.md, optional modelinstructionsfile overrides, and sandbox permissions
- Cursor sessionStart hook (installed to .cursor/hooks.json on --target cursor) injects ECCAGENTDATAHOME for the whole composer session.
- Hook runtime default: when CURSORVERSION or CURSORPROJECTDIR is present, hooks default to ~/.cursor/ecc if the env var is unset.
- Project config: .cursor/ecc-agent-data.json documents and overrides the path (agentDataHome).
- Always-on rule: .cursor/rules/ecc-agent-data-home.mdc reminds the agent where memory lives.
- beforeShellExecution: Blocks git hook bypasses and dev servers outside tmux (exit 2), then adds profile-gated shell reminders
- afterFileEdit / stop: Accumulates edited JS/TS files and runs one profile-gated format/typecheck batch at Stop, alongside the console.log audit
- beforeSubmitPrompt: Detects secrets (sk-, ghp, AKIA patterns) in prompts
- beforeTabFileRead: Blocks Tab from reading .env, .key, .pem files (exit 2)
- beforeMCPExecution / afterMCPExecution: MCP audit logging
- Open this repository as your workspace.
- The root AGENTS.md is auto-detected.
- .codex/config.toml and .codex/agents/.toml work best when kept project-local.
- The reference .codex/config.toml intentionally does not pin model or modelprovider, so Codex uses its own current default unless you override it.
- Optional: copy .codex/config.toml to ~/.codex/config.toml for global defaults; keep the multi-agent role files project-local unless you also copy .codex/agents/.

## README başlıkları (içerik haritası)

  - Install with Claude Code
- ECC
  - Install ECC
    - Recommended: universal guided setup
      - Windows first-time walkthrough
    - Pick one path only (per harness)
    - Claude Code details
    - Codex App and CLI
    - Qoder CLI and IDE
    - Other agents and editors
  - Advanced Install Options
    - Low-context / no-hooks path
    - Find the right components first
      - Install hooks
      - Configure MCPs
    - Reset / Uninstall ECC
  - Start Using ECC
  - Self-Hosted Models and Custom Endpoints
    - Self-host Kimi with ECC + Itô compute
    - Itô compute CLI bridge
  - What's New
    - v2.0.0: The Agent Harness Operating System (Jun 2026)
  - What's Inside
  - Key Concepts
    - Agents
    - Skills
    - Hooks
    - Rules
  - Guides
  - Why Choose ECC?
    - TDD: Test-Driven Development
    - Skills keep the context focused
    - Share context between harnesses
  - Platform Support
    - Cross-tool capability map
      - What's included for Cursor
      - Cursor loading notes
      - Memory and data isolation (Cursor + Claude Code)
      - Hook architecture (DRY adapter pattern)
      - Rules format
      - What's included in the repo and legacy configuration layer
      - Key limitation
      - Multi-agent support
      - Hook support via plugins
      - Plugin installation

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/affaan-m__ECC/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile affaan-m/ECC`
