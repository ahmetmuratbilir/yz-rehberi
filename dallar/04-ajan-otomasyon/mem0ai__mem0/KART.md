# mem0ai/mem0

> The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mem0ai/mem0 |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `a330119bda245ad05bf1d5e6779fc588b5f19443` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 69.477 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 68.6 MB |
| Son push | 2026-11-25 |
| Konular | agentic-memory, agentic-memory-system, agents, ai, ai-agents, chatgpt, genai, llm, long-term-memory, memory, memory-management, python, rag, state-management |
| Kopya | 1836 dosya, 23.0 MB; 7 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

📄 Benchmarking Mem0's token-efficient memory algorithm →

## Hangi işte kullanılır?

- [04.3 · Araç kullanan bir ajan kurmak](../../04-ajan-otomasyon/GOREVLER.md#k04-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**🚀 Quickstart Guide**

```bash
# 1. Install
npm install -g @mem0/cli      # or: pip install mem0-cli

# 2. Sign up as an agent (replace `claude-code` with your name)
mem0 init --agent --agent-caller claude-code

# 3. Add a memory
mem0 add "I am using mem0"

# 4. Search
mem0 search "am I using mem0"
```

**🚀 Quickstart Guide**

```bash
pip install mem0ai
```

**🚀 Quickstart Guide**

```bash
pip install mem0ai[nlp]
python -m spacy download en_core_web_sm
```

## Özellikler (README'den otomatik)

- 92.5 on LoCoMo -- +21 points over the previous algorithm
- 94.4 on LongMemEval -- +27 points, with 98.2 on assistant memory recall
- 64.1 on BEAM (1M) -- production-scale memory evaluation at 1M tokens
- Read the full paper
- Multi-Level Memory: Seamlessly retains User, Session, and Agent state with adaptive personalization
- Developer-Friendly: Intuitive API, cross-platform SDKs, and a fully managed service option
- AI Assistants: Consistent, context-rich conversations
- Customer Support: Recall past tickets and user history for tailored help
- Healthcare: Track patient preferences and history for personalized care
- Productivity & Gaming: Adaptive workflows and environments based on user behavior

## README başlıkları (içerik haritası)

  - New Memory Algorithm (April 2026)
  - Research Highlights
- Introduction
    - Key Features & Use Cases
  - 🚀 Quickstart Guide
    - Sign up as an agent
    - Library (pip / npm)
    - Self-Hosted Server
    - Cloud Platform
    - CLI
    - Agent Skills
    - Basic Usage
  - 🔗 Integrations & Demos
  - 📚 Documentation & Support

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/mem0ai__mem0/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mem0ai/mem0`
