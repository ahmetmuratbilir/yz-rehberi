# 03 · YZ ile yazılım geliştirme

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Claude Code, Codex ya da Gemini CLI gibi bir kodlama ajanıyla çalışırken. Bu dal, ajanın çevresini kurar:
- çalışma yöntemi (skill'ler)
- doğru bağlam (belge ve kod haritası)
- bellek
- token ölçümü

## Kurulum sırası (katmanlar)

| Katman | Ne için? | Önerilen (★) | Aynı işi yapanlar: birini seç |
|---|---|---|---|
| 0 · Ölçüm | Token ve bağlam harcamasını görmek | jarrodwatts/claude-hud + `/context` | — |
| 1 · Yöntem | Planla, test yaz, sonra kodla | obra/superpowers | garrytan/gstack, affaan-m/ECC, DietrichGebert/ponytail, addyosmani/agent-skills, multica-ai/andrej-karpathy-skills |
| 1 · Belge bağlamı | Kütüphanenin güncel belgesini modele vermek | upstash/context7 (MCP) | — |
| 1 · Kod haritası | Büyük kod tabanında yön bulmak | Graphify-Labs/graphify | colbymchenry/codegraph |
| 3 · Sıkıştırma | Komut çıktılarını ve günlükleri kısaltmak | rtk-ai/rtk | headroomlabs-ai/headroom; JuliusBrussee/caveman yalnızca terminal işinde |
| 3 · Bellek | Oturumlar arası hatırlama | Claude Code'un kendi bellek dosyaları | thedotmack/claude-mem (karantina: ne kaydettiğini kontrol et) |
| 4 · Test | Prompt ve LLM özelliklerini ölçmek | promptfoo ([10](../10-guvenlik-degerlendirme/README.md)) | — |

**Başka ajanlar:**
- google-gemini/gemini-cli, codewhale-hq/Codewhale ve deepseek-ai/deepseek-harness.
- farion1231/cc-switch: sağlayıcılar arasında geçiş yapar.

**Keşif listeleri:**
- hesreallyhim/awesome-claude-code
- heilcheng/awesome-agent-skills
- composio-community/awesome-codex-skills
- github/awesome-copilot
- punkpeye/awesome-mcp-servers

## Tarif: yeni bir projeye başlarken

1. Kiti bağla: `& "$HOME\yz-workbench\init-ai.ps1" -Profil yazilim`. Sonra `/context` ile kontrol et ([kök README](../../README.md)).
2. Bir hafta yalnızca katman 0 ve 1 ile çalış ve harcamayı gör.
3. Komut çıktıları bağlamın büyük kısmını tutuyorsa rtk ekle. Ekledikten sonra yeniden ölç.
4. Uygulamanın kendisi LLM çağırıyorsa promptfoo ile test setini repoya koy.

## Kurallar

- **Aynı katmandan iki yöntem skill'ini birlikte kurma.** superpowers ile gstack'in talimatları çatışır. Bağlam iki kat dolar.
- **Skill'lerin yalnızca açıklaması açılışta yüklenir.** Gövdesi iş gelince okunur. MCP araçları ise bağlamda yer tutar. İkisini de `/context` ile ölç.
- **Kurmadan önce oku.** Hook'lar ve kurulum betikleri bilgisayarında komut çalıştırır ([tedarik zinciri](../../00-dusunce-sistemi/guven-ve-risk.md)).
- **Kopyalanan reponun içindeki `CLAUDE.md` dosyaları başkasının talimatıdır.** Bu klasörlerde çalışırken onları veri olarak gör.

## Değerlendirme

Bu daldaki araçların çoğu 7 ölçütle puanlandı: [rehber/repo-degerlendirme.md](../../rehber/repo-degerlendirme.md). Puanlar her `KART.md` dosyasında da yazılı.

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [obra/superpowers](./obra__superpowers/KART.md) | Önerilir | skill | B | tam | MIT | 326.619 | An agentic skills framework & software development methodology that works. |
| ★ | [Graphify-Labs/graphify](./Graphify-Labs__graphify/KART.md) | Önerilir | skill | B | tam | Apache-2.0 | 153.390 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphif |
| ★ | [rtk-ai/rtk](./rtk-ai__rtk/KART.md) | Önerilir | arac | B | tam | Apache-2.0 | 87.848 | CLI proxy that reduces LLM token consumption by 60-90% on common dev commands. Single Rust binary, zero depend |
| ★ | [colbymchenry/codegraph](./colbymchenry__codegraph/KART.md) | Önerilir | skill | B | belge | MIT | 78.708 | Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode |
| ★ | [upstash/context7](./upstash__context7/KART.md) | Önerilir | skill | B | belge | MIT | 65.471 | Context7 Platform -- Up-to-date docs for AI agents |
| ★ | [jarrodwatts/claude-hud](./jarrodwatts__claude-hud/KART.md) | Önerilir | skill | A | tam | MIT | 29.302 | A Claude Code plugin that shows what's happening - context usage, active tools, running agents, and todo progr |
|  | [affaan-m/ECC](./affaan-m__ECC/KART.md) | Dikkatli | skill | B | belge | MIT | 310.737 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first dev |
|  | [deepseek-ai/deepseek-harness](./deepseek-ai__deepseek-harness/KART.md) | Kullanılabilir | arac | B | belge | MIT | 287.075 | DeepSeek Harness: Everything is a Plugin. |
| ⚠ | [multica-ai/andrej-karpathy-skills](./multica-ai__andrej-karpathy-skills/KART.md) | Dikkatli | skill | B | submodul | yok | 235.717 | A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM co |
|  | [DietrichGebert/ponytail](./DietrichGebert__ponytail/KART.md) | Dikkatli | skill | B | tam | MIT | 198.736 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
|  | [farion1231/cc-switch](./farion1231__cc-switch/KART.md) | Kullanılabilir | arac | B | belge | MIT | 157.164 | A cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness and more. Only |
|  | [garrytan/gstack](./garrytan__gstack/KART.md) | Dikkatli | skill | B | belge | MIT | 142.669 | Use Garry Tan's exact Claude Code setup: 23 opinionated tools that serve as CEO, Designer, Eng Manager, Releas |
| ⚠ | [stablyai/orca](./stablyai__orca/KART.md) | Karantina | arac | C | submodul | MIT | 138.028 | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available o |
|  | [JuliusBrussee/caveman](./JuliusBrussee__caveman/KART.md) | Dikkatli | skill | B | tam | Apache-2.0 | 122.867 | why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller to |
|  | [addyosmani/agent-skills](./addyosmani__agent-skills/KART.md) | Kullanılabilir | skill | B | tam | MIT | 120.435 | Production-grade engineering skills for AI coding agents. |
|  | [thedotmack/claude-mem](./thedotmack__claude-mem/KART.md) | Dikkatli | skill | B | belge | Apache-2.0 | 119.777 | Persistent Context Across Sessions for Every Agent –  Captures everything your agent does during sessions, com |
|  | [google-gemini/gemini-cli](./google-gemini__gemini-cli/KART.md) | Kullanılabilir | arac | B | belge | Apache-2.0 | 109.123 | An open-source AI agent that brings the power of Gemini directly into your terminal. |
|  | [tt-a1i/archify](./tt-a1i__archify/KART.md) | Kullanılabilir | skill | B | belge | Apache-2.0 | 99.922 | Turn any idea, plan, or codebase into an interactive diagram or one-page answer: 10 diagram types, Architectur |
|  | [punkpeye/awesome-mcp-servers](./punkpeye__awesome-mcp-servers/KART.md) | Kullanılabilir | liste | C | tam | MIT | 98.510 | A collection of MCP servers. |
|  | [headroomlabs-ai/headroom](./headroomlabs-ai__headroom/KART.md) | Önerilir | arac | B | belge | Apache-2.0 | 80.868 | Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 20% fewer tokens for coding agen |
|  | [hesreallyhim/awesome-claude-code](./hesreallyhim__awesome-claude-code/KART.md) | Kullanılabilir | liste | C | tam | NOASSERTION | 58.812 | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undispute |
|  | [github/awesome-copilot](./github__awesome-copilot/KART.md) | Kullanılabilir | liste | C | belge | MIT | 41.566 | Community-contributed instructions, agents, skills, and configurations to help you make the most of GitHub Cop |
|  | [codewhale-hq/Codewhale](./codewhale-hq__Codewhale/KART.md) | Kullanılabilir | arac | B | belge | MIT | 41.210 | Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS |
|  | [alchaincyf/nuwa-skill](./alchaincyf__nuwa-skill/KART.md) | Kullanılabilir | skill | B | tam | MIT | 39.029 | 你想蒸馏的下一个员工，何必是同事。蒸馏任何人的思维方式——心智模型、决策启发式、表达DNA。Distill how anyone thinks. |
| ⚠ | [composio-community/awesome-codex-skills](./composio-community__awesome-codex-skills/KART.md) | Dikkatli | liste | C | submodul | yok | 17.434 | A curated list of practical Codex skills for automating workflows across the Codex CLI and API. |
|  | [heilcheng/awesome-agent-skills](./heilcheng__awesome-agent-skills/KART.md) | Kullanılabilir | liste | C | tam | MIT | 6.434 | Tutorials, Guides and Agent Skills Directories |

<!-- REPOLAR:SON -->
