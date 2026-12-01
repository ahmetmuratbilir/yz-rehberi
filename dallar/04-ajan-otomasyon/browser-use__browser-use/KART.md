# browser-use/browser-use

> Open-source Python library for AI browser agents, plus Browser Use Cloud: stealth browsers and a hosted agent API.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/browser-use/browser-use |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `94784c1f7ecb6b0a5f565b7f9fba59e395b7e048` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 122.077 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 42.4 MB |
| Son push | 2026-11-26 |
| Konular | ai-agents, ai-tools, browser-agent, browser-automation, browser-use, cdp, cloud-browser, computer-use, headless-browser, llm, mcp, playwright, python, remote-browser, stealth-browser, web-automation, web-scraping |
| Kopya | 146 dosya, 2.9 MB; .gitattributes dosyası LFS filtresi içerdiği için .orijinal adıyla saklandı |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

The open-source browser agent. Give it a task and the model does it in a real browser by writing Python: one persistent REPL, the browser-harness helpers and raw Chrome DevTools Pr

## Hangi işte kullanılır?

- [04.2 · Tarayıcıda iş yaptırmak](../../04-ajan-otomasyon/GOREVLER.md#k04-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quickstart**

```text
Install browser-use with `uv tool install browser-use==1.0.8`, run `browser-use skill install` to register the skill, and connect it to my browser. If setup or connection fails, run `browser-use --doctor` and follow its output and the error message.
```

**Quickstart**

```bash
uv init --python 3.12 my-agent && cd my-agent
uv add 'browser-use==1.0.8'
uv run browser-use login             # sign in once; the key is saved (over SSH: --device-code)
```

**Quickstart**

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install 'browser-use==1.0.8'
browser-use login
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Path 1: Fully Hosted Cloud: Scale up with a fully hosted agent and browser.
- Path 2: CLI: Automate your own browser tasks.
- Path 3: Python Library: Run the open source Browser Use agent locally from your own code.
- Typed results: Agent(task, outputmodelschema=MyModel) then result.structuredoutput.
- Uploads: put files in Agent(task, workspace=...) and name them in the task; the agent sets them on file inputs with uploadfile(selector, path), also on cloud browsers (any size).
- Downloads: files the browser downloads land in agent.workspace/downloads (cloud: copied when the run ends; a repeated name gets (1), never overwritten); result.downloads lists the 
- Secrets: Agent(task, sensitivedata={'password': '...'}), or {'https://.example.com': {'password': '...'}} to type it only on that domain. The model types it with typesecret('passwo
- Domain restrictions: Browser(alloweddomains=['example.com', '.example.org']) (or prohibiteddomains=, blockipaddresses=True) with the 0.x patterns, in every browser mode. A guard fo
- Follow-ups: agent.addnewtask('...') then await agent.run(); use Browser(keepalive=True) to keep the same page between runs.
- Custom tools: plain functions with @tools.action('description'), then Agent(task, tools=tools).
- Ultrafast: Agent(task, mode='ultrafast') acts on accessibility-tree ids; the default on bu-fast and bu-ultrafast (mode='default' opts out).
- Highlights: orange corner brackets show for 1 s around what the agent clicks or types into, never in its own screenshots; Agent(task, highlightactions=False) turns them off.
- Judge: after each run that took a step, one more request to the same model judges it against the task, from the trace and, unless usevision=False, the last few screenshots and the 
- Telemetry: anonymized usage stats; ANONYMIZEDTELEMETRY=false or browser-use telemetry disable turns them off (no event, no file). agentevent, one per run: model, steps, cost, timin
- Web search: the agent gets search(query, numresults=None, category=None) (Browser Use web search, billed per search to your Browser Use key; each charge the response reports is add
- Security and compliance: SOC 2, HIPAA with a BAA, GDPR, zero data retention and EU data residency.
- Network control: domain allow and block lists, network policies, egress control, your own proxies, IP allowlists and private networking.
- Agent controls: tool and action restrictions, blocked downloads and uploads, and human approval for sensitive steps.
- Identity and access: SSO with SAML, SCIM provisioning and role-based access.
- Secrets: vault integrations and domain-scoped credentials, kept out of prompts and task text.

## README başlıkları (içerik haritası)

- Navigate the web like a human does.
- Which Browser Use do I need?
- Quickstart
  - Path 1: Fully Hosted Cloud
  - Path 2: CLI
  - Path 3: Python Library
- Browser Use Benchmark v2
  - Integrations, hosting, custom tools, MCP, and more on our Docs ↗
- Browser Use for enterprises
- FAQ
  - Related Repositories

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/browser-use__browser-use/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile browser-use/browser-use`
