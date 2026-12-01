# Tencent/AI-Infra-Guard

> A full-stack AI Red Teaming platform securing AI ecosystems via Agent Scan, Skills Scan, MCP scan, AI Infra scan and LLM jailbreak evaluation.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Tencent/AI-Infra-Guard |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `1ebbe52b3ede50cdee1706a781a5d434e4632d70` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 7.747 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 166.4 MB |
| Son push | 2026-11-25 |
| Konular | agent, agent-security, agentic-ai, ai-infra, ai-red-teaming, ai-safety, ai-security, llm, llm-evaluation, llm-jailbreak, llm-security, mcp-scan, openclaw-security, prompt-injection, prompt-security, scanner, security, security-tools, skill-scanner, vulnerability |
| Kopya | 303 dosya, 1.4 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

A.I.G (AI-Infra-Guard) brings together OpenClaw security checks, Agent security scanning, AI tool and skill scanning, AI infrastructure vulnerability scanning, and LLM security ass

## Hangi işte kullanılır?

- [10.4 · Bir aracı kurmadan önce güvenlik kontrolü](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**🚀 Quick Start**

```bash
# This method pulls pre-built images from Docker Hub for a faster start
git clone https://github.com/Tencent/AI-Infra-Guard.git
cd AI-Infra-Guard
# For Docker Compose V2+, replace 'docker-compose' with 'docker compose'
docker-compose -f docker-compose.images.yml up -d
```

**Other Installation Methods**

```bash
# This method will automatically install Docker and launch A.I.G with one command
curl https://raw.githubusercontent.com/Tencent/AI-Infra-Guard/refs/heads/main/docker.sh | bash
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Other Installation Methods**

```bash
git clone https://github.com/Tencent/AI-Infra-Guard.git
cd AI-Infra-Guard
# This method builds a Docker image from local source code and starts the service
# (For Docker Compose V2+, replace 'docker-compose' with 'docker compose')
docker-compose up -d
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 🏗️ Architecture Evolution
- Fingerprint Rules: Add new YAML fingerprint files to the data/fingerprints/ directory.
- Vulnerability Rules: Add new vulnerability scan rules to the data/vuln/ directory.
- MCP Plugins: Add new MCP security scan rules to the data/mcp/ directory.
- Model Evaluation Datasets: Add new model evaluation datasets to the data/eval directory.
- 🐛 Report a Bug
- 💡 Suggest a New Feature
- ⭐ Improve Documentation
- GitHub Discussions: Join our community discussions
- Issues & Bug Reports: Report issues or suggest features
- Retain notices: You must retain the LICENSE and NOTICE files from the original project in any distribution.
- Product attribution: If you integrate AI-Infra-Guard's core code, components, or scanning engine into your open-source project, commercial product, or internal platform, you must c
- Academic & article citation: If you use this tool in vulnerability analysis reports, security research articles, or academic papers, please explicitly mention "Tencent Zhuque Lab A

## README başlıkları (içerik haritası)

    - 🚀 One-Stop AI Red Teaming Platform by Tencent Zhuque Lab
  - 🚀 Quick Start
    - 🐳 Deploy A.I.G with Docker
    - Other Installation Methods
  - 🧰 Standalone Use
    - AI Infrastructure Scan
    - AI Safety Compliance Check
    - LLM Security Assessment / Jailbreak
    - MCP Scan
    - Skill Scan
    - Agent Scan
  - 🖼️ Showcase
    - A.I.G Main Interface
  - 📖 User Guide
  - 📝 Contribution Guide
    - Plugin Contribution Rules
    - Other Ways to Contribute
  - 🛡️ About the Team
    - 👥 Core Members & Contributions
    - 🎓 Academic Collaborations
    - 👥 Thanks to the following teams and developers
    - 🤝 Thanks to the following organizations and teams for using and supporting A.I.G
  - 💬 Join the Community
    - 🌐 Online Discussions
    - 📱 Discussion Community
    - 📧 Contact Us
    - 🔗 More Security Tools

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/Tencent__AI-Infra-Guard/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Tencent/AI-Infra-Guard`
