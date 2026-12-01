# Imbad0202/academic-research-skills

> Academic Research Skills for Claude Code: research → write → review → revise → finalize

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Imbad0202/academic-research-skills |
| Dal | [09-prompt-baglam](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | 2 · Proje uzmanlığı |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `3eb9f07b8d0a95937b1205caa79c1e1ac207fbbd` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 58.558 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 24.5 MB |
| Son push | 2026-11-25 |
| Konular | academic-pipeline, academic-writing, ai-research, claude, claude-code, literature-review, peer-review, prompt-engineering |
| Kopya | 2884 dosya, 39.0 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

简体中文版 | 繁體中文版 | 日本語版 | 한국어 | Español | Português

## Hangi işte kullanılır?

- [06.4 · Bir konuyu kaynaklı derin araştırmak](../../06-rag-veri/GOREVLER.md#k06-4) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick install**

```text
/plugin marketplace add Imbad0202/academic-research-skills
/plugin install academic-research-skills
```

**Quick Start**

```text
# Start a full research pipeline
You: "I want to write a research paper on AI's impact on higher education QA"

# Start with Socratic guidance
You: "Guide my research on AI in educational evaluation"

# Write a paper with guided planning
You: "Guide me through writing a paper on demographic decline"

# Review an existing paper
You: "Review this paper" (then provide the paper)

# ... (kısaltıldı; tamamı README'de)
```

## Özellikler (README'den otomatik)

- Deep Research — 13-agent research team with Socratic guided mode, PRISMA systematic review, intent detection, dialogue health monitoring, optional cross-model DA, Semantic Scholar 
- Academic Paper — 12-agent paper writing with Style Calibration, Writing Quality Check, LaTeX hardening, visualization, revision coaching, citation conversion, anti-leakage protocol
- Academic Paper Reviewer — 7-agent multi-perspective peer review with criterion-bound, evidence-anchored narrative judgements (Journal-Fit Reviewer + 3 dynamic reviewers + Devil's A
- Academic Pipeline — 10-stage pipeline orchestrator with adaptive checkpoints, claim verification, Material Passport, optional reprolock, optional cross-model integrity verification
- SR-Screener — protocol-driven study screening for systematic, scoping and rapid reviews: two blinded AI reviewers plus a third-reviewer adjudicator, ordered exclusion codes, no sil
- Data Access Level Metadata (v3.3.2+) — every skill declares dataaccesslevel (raw / redacted / verifiedonly); enforced by scripts/checkdataaccesslevel.py. Pattern adapted from Anthr
- Task Type Annotation (v3.3.2+) — every skill declares tasktype (open-ended or outcome-gradable). All current ARS skills are open-ended.
- Benchmark Report Schema (v3.3.5+) — JSON Schema + lint for honest benchmark comparisons. See shared/benchmarkreportpattern.md.
- Artifact Reproducibility Lockfile (v3.3.5+) — optional reprolock sub-block on Material Passport. Configuration documentation, not replay guarantee — LLM outputs are not byte-reprod
- Model Tiering (#517, v3.16+) — optional ARSMODELTIERING switch with two directions: economy (execution-type agents dispatch one tier below the session model, floor Opus-class) and 
- Canonical Cross-Model Handoff Envelope (#527, v3.17+) — the owner→dispatcher→owner blind-checkpoint transport path (#523) now has a machine-stable [CROSS-MODEL-HANDOFF v1] envelope
- Experiment Provenance Intake (#260) — optional experimentprovenance[] on the Material Passport records experiments the scholar ran externally (ARS never runs experiments), and manu

## README başlıkları (içerik haritası)

- Academic Research Skills for Claude Code
    - Why human-in-the-loop, not full automation?
  - Architecture & pipeline
  - Quick install
  - Performance & cost
  - Guides & articles
  - Features at a glance
  - Showcase: real pipeline output
  - Companion: Experiment Agent
  - Usage
    - Quick Start
    - Individual Skills
      - Deep Research (8 modes)
      - Academic Paper (11 modes)
      - Academic Paper Reviewer (6 modes)
      - Academic Pipeline (Orchestrator)
      - SR-Screener (8 modes)
    - Supported Languages
    - Supported Paper Structures
  - Skill Details
    - Deep Research (v2.12.1)
    - Academic Paper (v3.3.1)
    - Academic Paper Reviewer (v1.11.1)
    - Academic Pipeline (v3.24.4)
    - SR-Screener (v1.0.0)
  - v3.0 Optimizations: What We Discovered About AI's Structural Limits
    - What happened
    - What we changed (v3.0)
    - Why this matters
  - Changelog
    - v3.24.4 (2026-11-19) — A committee-correspondence variant scoped to research ethics review, below-consensus findings in the roadmap and letter, and GPT-6.2 Astra as the recommended
    - v3.24.3 (2026-11-14) — An author letter in the user's language, a field analyst that names no unconfirmed journal, and Phase 1 checks that count Chinese and Japanese text
    - v3.24.2 (2026-11-06) — An honest null for experiment locks, reprolock alignment, and a corrected sr-screener methods sentence

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/09-prompt-baglam/Imbad0202__academic-research-skills/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Imbad0202/academic-research-skills`
