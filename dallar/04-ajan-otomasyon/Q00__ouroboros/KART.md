# Q00/ouroboros

> Agent OS: the agent gets smarter on its own. We just hold the line: Interview-gated, staged evaluation, budgeted evolution loop. MCP server, 14 runtimes: Claude Code, Codex CLI, Gemini CLI, OpenCode, Copilot, Kiro and more.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-23 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Q00/ouroboros |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `35ce89112ea669dffa6c304871161273918c70ad` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 6.387 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 86.4 MB |
| Son push | 2026-11-23 |
| Konular | agent-os, agentic-ai, ai-agent, ai-coding-agent, claude-code, cli, codex, coding-agent, deepseek, developer-tools, dsh, dsh-plugin, llm-evaluation, llm-orchestration, loop-engineering, mcp, opencode, skill, skills |
| Kopya | 164 dosya, 2.0 MB; 219 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

It gets smarter on its own. We just hold the line.

## Hangi işte kullanılır?

- [04.3 · Araç kullanan bir ajan kurmak](../../04-ajan-otomasyon/GOREVLER.md#k04-3) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```bash
# macOS / Linux / WSL 2
curl -fsSL https://raw.githubusercontent.com/Q00/ouroboros/main/scripts/install.sh | OUROBOROS_INSTALL_REF=readme bash
```

**Install**

```powershell
# Windows (PowerShell) — no Python needed; installs Git and uv for you
irm https://raw.githubusercontent.com/Q00/ouroboros/main/scripts/install.ps1 | iex
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Install**

```bash
# Claude Code plugin only (then run /ouroboros:setup inside Claude Code)
claude plugin marketplace add Q00/ouroboros && claude plugin install ouroboros@ouroboros

# pip / uv / pipx (Python 3.12+)
pip install 'ouroboros-ai[mcp,tui]' && ouroboros setup --runtime claude-cli

# Homebrew (macOS / Linux)
brew tap q00/tap && brew install ouroboros-ai && ouroboros setup
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Console Chat: type a goal and pick Interview (it asks until the goal is clear) or Auto (it fills the gaps itself), then hand the spec to your agents and watch the run.
- ooo interview "a todo CLI with due dates" in your agent: questions until the goal is clear, then a spec (a Seed).
- ooo auto "a todo CLI with due dates": asks only what is missing, writes the spec, runs it, and checks it.
- ooo run: builds an existing Seed and checks every acceptance criterion.
- Getting Started: every install path, host-by-host setup, your first workflow, and all commands.
- Console guide: what each console page does, the shared MCP server, and starting the console at login.
- How Ouroboros works: the loop, the agents, the ambiguity gate, the Agent OS stack, architecture, and philosophy.
- CLI reference · Configuration · Platform support · All docs
- Interactive guide

## README başlıkları (içerik haritası)

  - Install
  - First steps
  - Works with
  - Learn more
  - Contributing
  - Activity
  - Disclaimer

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/Q00__ouroboros/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Q00/ouroboros`
