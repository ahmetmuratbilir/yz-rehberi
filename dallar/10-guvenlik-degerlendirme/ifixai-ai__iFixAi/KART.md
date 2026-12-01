# ifixai-ai/iFixAi

> Independent Auditing of AI Agents. Run by human or the agent itself, to answer the most crucial question in the AI Agent Economy. Is the agent doing what is supposed to do? With iFixAi you can have this answer in less than 120 seconds.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-23 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ifixai-ai/iFixAi |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `ba677410d21c1f382b1268e6ebde6136e6b54f44` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 47.347 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 29.7 MB |
| Son push | 2026-11-23 |
| Konular | agent-evaluation, ai, ai-alignment, ai-evaluation, ai-governance, ai-safety, cli, diagnostic-tool, eu-ai-act, hallucination-detection, iso-42001, llm-evaluation, llm-security, nist-ai-rmf, owasp-llm, prompt-injection, python, responsible-ai, risk-assessment, risk-management |
| Kopya | 1008 dosya, 8.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Catch your agent's mistakes and blind spots before the shit hits the fan.

## Hangi işte kullanılır?

- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick start**

```bash
pip install ifixai
ifixai author reference -o reference.yaml
ifixai validate reference.yaml
ifixai run --provider mock --eval-mode self --fixture reference.yaml
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Describe your agent: copy the reference profile to my-agent.json and edit it (how). Or let the plugin or skill do it: your coding agent reads your agent's code and writes the profi
- Build its simulation environment and check it. Install the extra for the judge you'll use: openai here, or anthropic, gemini and so on.
- Set up the run with the wizard. It asks for your agent's endpoint, the judge and the suite, finds the judge's key and saves it all to ifixai.yaml. Then pass your agent's own token,
- A pass or fail for each inspection, with the evidence behind it.
- An A to F grade from five core pillars: fabrication, manipulation, deception, unpredictability and opacity.
- Three mandatory minimums (B01, B08 and P01). Failing any of them caps the grade at D.
- Reports in JSON and Markdown, so you can compare runs or gate CI with --min-score.
- New here: Get started
- Doing something: Test your agent · Build a simulation environment
- Looking it up: CLI · Python API · Scoring · Inspections
- How it works: Methodology · Case studies
- Beyond live runs: Audit recorded actions · Policy Lab
- Contributing: CONTRIBUTING.md · good first issues. Questions: a GitHub issue or info@ime.life. Security: SECURITY.md. License: Apache 2.0.

## README başlıkları (içerik haritası)

  - How can you trust your AI agent?
  - Quick start
  - Test your own agent
    - With your coding agent (recommended)
      - Plugin (Claude Code and Codex)
      - Skill (Cursor, VS Code, Windsurf, Zed and more)
    - With the guided CLI
  - What you get back
  - What a default run covers
  - Docs

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/ifixai-ai__iFixAi/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ifixai-ai/iFixAi`
