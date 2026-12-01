# HKUDS/DeepTutor

> DeepTutor: Lifelong Personalized Tutoring. https://deeptutor.info/.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/HKUDS/DeepTutor |
| Dal | [01-ogrenme](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `1284116f92368480aef3a47f91b8df9e9b105062` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 62.780 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 273.0 MB |
| Son push | 2026-11-24 |
| Konular | ai-agents, ai-tutor, clawbot, cli-tool, deepresearch, interactive-learning, learning, multi-agent-systems, rag |
| Kopya | 162 dosya, 0.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Features · Get Started · Explore · CLI · Ecosystem · Community

## Hangi işte kullanılır?

- [01.2 · Bir kavramı anlamak (ders çalışma koçu)](../../01-ogrenme/GOREVLER.md#k01-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**🚀 Get Started**

```bash
docker run --rm --name deeptutor \
  -p 127.0.0.1:3782:3782 \
  -v deeptutor-data:/app/data \
  ghcr.io/hkuds/deeptutor:latest
```

**🚀 Get Started**

```bash
mkdir -p my-deeptutor && cd my-deeptutor
python -m pip install -U "deeptutor[full]"
deeptutor init     # ports + LLM provider + optional embedding/search
deeptutor start    # starts backend + frontend
```

**🚀 Get Started**

```bash
git clone --branch dev https://github.com/HKUDS/DeepTutor.git
cd DeepTutor
python3 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements/full.txt
python -m pip install -e . --no-deps
( cd web && npm ci --legacy-peer-deps )
deeptutor init
deeptutor start --dev
```

## Özellikler (README'den otomatik)

- One runtime, many learning modes — Chat, Quiz, Research, Visualize, Solve, Mastery Path, Reading, and more share session context while retaining purpose-built workflows.
- A connected learning workspace — Home, Learning, and Resources connect Chat, Books, Reading, Practice, Task Board, Calendar, and Learning notebook with shared materials, progress, 
- Grounded knowledge and reading — Build versioned libraries with LlamaIndex, PageIndex, GraphRAG, or LightRAG, connect external knowledge sources, and learn beside documents, video,
- Partners and subagents — Consult live agents such as Claude Code, Codex, and Grok CLI, import past conversations, or run persistent Partners with their own memory, resources, and I
- Inspectable memory — L1 traces, L2 facts, and L3 synthesis make personalization visible and editable, with evidence links you can audit in the Memory Graph.
- Extensible by design — Add personas, built-in or community skills, MCP services, CLI apps, and generation models through one agent-native runtime.

## README başlıkları (içerik haritası)

- DeepTutor: Lifelong Personalized Tutoring
    - 📦 Releases
    - 📰 News
  - ✨ Key Features
  - 🚀 Get Started
  - 📖 Explore DeepTutor
    - 🛠️ Administration & Shared Deployments
  - ⌨️ DeepTutor CLI — Agent-Native Interface
  - 🧩 Ecosystem — EduHub & the Skills Community
  - 🤝 Open Source Partners
  - 🌐 Community
    - 🔗 Maintainers
    - 📮 Contact
    - 🙏 Appreciation
    - 🗺️ Roadmap & Contribute

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/HKUDS__DeepTutor/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile HKUDS/DeepTutor`
