# 04 · Ajan ve otomasyon

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Tekrarlayan bir işi otomatikleştirmek ya da bir modelin araç kullanarak çok adımlı iş yapmasını istediğinde. Örnek işler: e-posta, form doldurma, rapor üretme, tarayıcıda gezinme.

## Önce basamağı seç

Anthropic'in önerisi: en basit çözümle başla. Ajan, ancak iş akışı yetmediğinde gelir. ([Kalıplar tablosu](../../00-dusunce-sistemi/baglantilar.md#kaliplar))

```text
Tek çağrı + arama + örnek  →  sabit adımlı iş akışı  →  yönlendirme / paralel / orkestratör  →  otonom ajan
       (çoğu iş burada biter)        (n8n, kod)              (langgraph)                    (kum havuzu + insan onayı)
```

## Araç seçimi

| İhtiyaç | Önerilen (★) | Alternatifler | Not |
|---|---|---|---|
| Görsel iş akışı, kod yazmadan | n8n-io/n8n | langgenius/dify, langflow-ai/langflow | n8n "fair-code" lisanslıdır (Sustainable Use License). Ticari olarak yeniden satış kısıtlı; LICENSE dosyasını oku [Genel Bilgi] |
| Kodla, durumlu iş akışı ve ajan | langchain-ai/langgraph | langchain-ai/langchain, open-multi-agent/open-multi-agent | langgraph döngü, koşullu dal ve insan onayı adımını açıkça modeller |
| Tarayıcı kullanan ajan | browser-use/browser-use | bytedance/UI-TARS-desktop (bilgisayar kullanımı) | Giriş yapılmış hesaplarla çalıştırma. Ayrı bir tarayıcı profili kullan |
| Ajan belleği | mem0ai/mem0 | — | Ne kaydedildiğini görebileceğin bir yer seç (kişisel veri) |
| Kişisel ajan, ajan yönetimi | NousResearch/hermes-agent, paperclipai/paperclip, HKUDS/nanobot | Q00/ouroboros | Hızla değişen alan; KART'taki son push tarihine bak |
| Alan örneği | TauricResearch/TradingAgents | — | Finansal tavsiye değildir; araştırma çerçevesi |
| Ekran ve iş kaydı | screenpipe/screenpipe | — | Ekranı sürekli kaydeder. Gizlilik ayarlarını kur ve hassas uygulamaları dışla |
| Tarih ve fikir | Significant-Gravitas/AutoGPT | kyrolabs/awesome-langchain (liste) | AutoGPT ilk otonom ajan dalgasının örneği; bugün platforma dönüştü |

## Tarif: bir işi otomatikleştirmek

1. **İşi yaz.** Girdi ne, çıktı ne, adımlar neler, hangi adımda insan onayı gerekir?
2. **Sabit adımlarla başla.** n8n'de ya da 30 satırlık bir betikte LLM'i yalnızca gereken adımda çağır.
3. **Ölç:** başarı oranı, adım başına maliyet ve süre. Bunun için LLMOps kullan ([05](../05-llm-altyapi/README.md): langfuse).
4. **Belirsizlik varsa basamak çık.** Adımlar girdiye göre değişiyorsa yönlendirme ya da langgraph kullan. Adım sayısı öngörülemiyorsa ajan kur.
5. **Ajan kurarken üç şart koy:**
   - Adım sınırı.
   - Geri alınamaz eylemlerden önce insan onayı. Örnekler: ödeme, e-posta gönderme, silme.
   - Yetkileri en aza indir. OWASP LLM06, aşırı yetki ([10](../10-guvenlik-degerlendirme/README.md)).

## Kurallar

- **Ajanın okuduğu web sayfası ve e-posta, saldırganın talimatını taşıyabilir** (dolaylı prompt enjeksiyonu). Dışarıdan gelen içerikle yetkili eylemi aynı adımda birleştirme.
- **Çerçeve değiştirmek kolay değildir.** Küçük bir prototiple dene, sonra karar ver.

## Kaynaklar

- Schluntz, E. ve Zhang, B. (2024). *Building effective agents.* Anthropic. https://www.anthropic.com/engineering/building-effective-agents
- Yao, S. ve ark. (2023). ReAct: Synergizing Reasoning and Acting in Language Models. *ICLR*. ([02](../02-bilim-temelleri/README.md))
- OWASP Top 10 for LLM Applications 2025, LLM06 Excessive Agency. https://genai.owasp.org/llm-top-10/

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [n8n-io/n8n](./n8n-io__n8n/KART.md) | Önerilir | platform | B | belge | NOASSERTION | 212.149 | Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code,  |
| ★ | [browser-use/browser-use](./browser-use__browser-use/KART.md) | Önerilir | kutuphane | B | tam | MIT | 122.077 | Open-source Python library for AI browser agents, plus Browser Use Cloud: stealth browsers and a hosted agent  |
| ★ | [langchain-ai/langgraph](./langchain-ai__langgraph/KART.md) | Önerilir | kutuphane | B | tam | MIT | 45.421 | Build resilient agents. |
|  | [NousResearch/hermes-agent](./NousResearch__hermes-agent/KART.md) | Kullanılabilir | platform | B | belge | MIT | 266.129 | The agent that grows with you |
|  | [Significant-Gravitas/AutoGPT](./Significant-Gravitas__AutoGPT/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 188.197 | AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the too |
|  | [langgenius/dify](./langgenius__dify/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 161.909 | Build Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. De |
|  | [langflow-ai/langflow](./langflow-ai__langflow/KART.md) | Kullanılabilir | platform | B | belge | MIT | 156.950 | Langflow is a powerful tool for building and deploying AI-powered agents and workflows. |
|  | [langchain-ai/langchain](./langchain-ai__langchain/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 149.998 | The agent engineering platform. |
|  | [TauricResearch/TradingAgents](./TauricResearch__TradingAgents/KART.md) | Kullanılabilir | platform | B | tam | Apache-2.0 | 123.775 | TradingAgents: Towards Agentic Finance Research |
|  | [paperclipai/paperclip](./paperclipai__paperclip/KART.md) | Kullanılabilir | platform | B | belge | MIT | 117.057 | The open-source app everyone uses to manage agents at work |
|  | [mem0ai/mem0](./mem0ai__mem0/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 69.477 | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists.  |
|  | [HKUDS/nanobot](./HKUDS__nanobot/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 50.331 | Your lightweight open-source personal agent. |
|  | [bytedance/UI-TARS-desktop](./bytedance__UI-TARS-desktop/KART.md) | Eskimiş | platform | B | belge | Apache-2.0 | 39.597 | The Open-Source Multimodal AI Agent Stack: Connecting Cutting-Edge AI Models and Agent Infra |
|  | [screenpipe/screenpipe](./screenpipe__screenpipe/KART.md) | Kullanılabilir | platform | B | belge | NOASSERTION | 22.549 | YC (S26) / Screenpipe finds the work worth automating / Continuously record computer work locally, discover re |
|  | [kyrolabs/awesome-langchain](./kyrolabs__awesome-langchain/KART.md) | Kullanılabilir | liste | C | tam | CC0-1.0 | 9.603 | 😎 Awesome list of tools and projects with the awesome LangChain framework |
|  | [open-multi-agent/open-multi-agent](./open-multi-agent__open-multi-agent/KART.md) | Kullanılabilir | kutuphane | B | tam | MIT | 7.080 | Self-hosted TypeScript agent runtime with durable approvals and verifiable run records. Own it, approve it, au |
|  | [Q00/ouroboros](./Q00__ouroboros/KART.md) | Kullanılabilir | platform | B | belge | MIT | 6.387 | Agent OS: the agent gets smarter on its own. We just hold the line: Interview-gated, staged evaluation, budget |

<!-- REPOLAR:SON -->
