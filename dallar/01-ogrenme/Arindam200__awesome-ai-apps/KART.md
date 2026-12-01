# Arindam200/awesome-ai-apps

> A collection of projects showcasing RAG, agents, workflows, and other AI use cases

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-16 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Arindam200/awesome-ai-apps |
| Dal | [01-ogrenme](../README.md) |
| Tür | Derleme liste |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `147939c6022029d2ea3caf425f46539df034e372` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 17.125 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 495.9 MB |
| Son push | 2026-11-16 |
| Konular | agents, ai, hacktoberfest, llm, mcp |
| Kopya | 271 dosya, 2.0 MB; 415 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

144 runnable LLM apps and agents, from 5-minute framework starters to production-grade multi-agent systems.

## Hangi işte kullanılır?

- [01.3 · Yeni araç ve teknikleri taramak](../../01-ogrenme/GOREVLER.md#k01-3) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**⚡ Quick Start**

```bash
# 1. Clone the repo and pick a project
git clone https://github.com/Arindam200/awesome-ai-apps.git
cd awesome-ai-apps/starter_ai_agents/agno_starter

# 2. Add your API keys
cp .env.example .env

# 3. Install dependencies
uv sync                              # or: pip install -r requirements.txt

# 4. Run it (each project's README has the exact command)
uv run main.py                       # or: python main.py / streamlit run app.py
```

## Özellikler (README'den otomatik)

- AutoGen Tool-Calling Starter: Microsoft AutoGen AssistantAgent with a custom tool, powered by Nebius Token Factory
- AWS Strands Agent Starter: Weather report agent using AWS Strands SDK
- CAMEL AI Model Benchmark: Performance benchmarking tool comparing various AI models
- Coding Harness Starter: OpenAI Agents SDK coding loop with plan, approval-gated edits, fixed tests, and bounded review, powered by Nebius Token Factory
- CrewAI Research Crew: Multi-agent research team example
- Docker Agent Stock Research Team: Three-agent stock research team in one YAML file, with Docker Agent on Nebius Token Factory (GLM-5.3 + Nemotron) and MCP tools for web search and 
- Docker cagent Multi-Agent Starter: Open-source customizable multi-agent runtime by Docker
- DSPy Optimization Starter: DSPy framework for building and optimizing AI systems
- Google Agent Development Kit Starter: Google Agent Development Kit starter template
- Hacker News Trend Analyst (Agno): Agno-based agent for trend analysis on Hacker News
- Hugging Face smolagents Starter: Hugging Face smolagents code-first web-search agent
- KAOS Kubernetes Multi-Agent Starter: Kubernetes-native multi-agent system with MCP tools and in-cluster LLM
- LangChain Tool-Calling Starter: LangChain tool-calling agent with createtoolcallingagent + AgentExecutor, powered by Nebius
- LangGraph ReAct Agent Starter: LangGraph prebuilt ReAct agent (createreactagent) with custom tools, powered by Nebius
- Letta Stateful Memory Agent: Stateful agent with persistent long-term memory across sessions
- LlamaIndex Task Manager: LlamaIndex-powered task assistant
- Mastra Tool-Calling Starter: TypeScript-first agent with a custom tool powered by Nebius Token Factory
- Microsoft Agent Framework Starter: Multi-agent travel planning demos built on Microsoft Agent Framework
- OpenAI Agents SDK Starter: OpenAI Agents SDK with email helper and haiku writer examples
- PydanticAI Weather Bot: Real-time weather information agent
- Sayna Realtime Voice Agent: Real-time voice infrastructure with multi-provider STT/TTS (Deepgram, ElevenLabs, Azure, Google) and WebSocket streaming
- Semantic Kernel Starter: Microsoft Semantic Kernel ChatCompletionAgent with plugin-based tool calling
- Agno Agent Examples: Simple to multi-agent examples with web search and a knowledge base
- Agno Agent UI: Interactive UI for web and finance agents
- AI Agent Registry Explorer: Find and compare AI agents across NANDA, MCP, Virtuals, A2A, and ERC-8004 registries
- AI Expense Tracker: Chat-based expense tracking with Nebius Token Factory and a Postgres backend that agents provision on first run
- Calendar Assistant: Calendar scheduling integration with Cal.com
- Cost-Aware Model Router (RouteLLM): Intelligent model routing with RouteLLM (GPT-4o-mini vs Nebius Llama) for cost optimization
- Email-to-Calendar Assistant: AI-powered Gmail reader and Google Calendar manager
- Financial Reasoning Agent: Step-by-step financial reasoning demonstration

## README başlıkları (içerik haritası)

- Awesome AI Apps
  - 🧭 Browse by Category
  - 🚀 Featured AI Apps
    - 🧩 Starter Agents
    - 🪶 Simple Agents
    - 🎙️ Voice Agents
    - 🗂️ MCP Agents
    - 🧠 Memory Agents
    - 📚 RAG Applications
    - 🔬 Advanced Agents
    - 🧬 Fine-Tuning
  - 📺 Tutorials & Videos
    - 🎓 Course Playlists
    - 🔧 Framework Tutorials
  - ⚡ Quick Start
  - 🤝 Contributing
  - 👥 Maintainers
  - 📬 Stay Updated

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/Arindam200__awesome-ai-apps/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Arindam200/awesome-ai-apps`
