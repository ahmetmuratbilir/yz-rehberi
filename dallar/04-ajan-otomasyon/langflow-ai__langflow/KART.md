# langflow-ai/langflow

> Langflow is a powerful tool for building and deploying AI-powered agents and workflows.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/langflow-ai/langflow |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `6c9aea6f5d5f47a76a25e8e3e1b4779a4f83d522` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 156.950 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 1719.6 MB |
| Son push | 2026-11-26 |
| Konular | agents, chatgpt, generative-ai, large-language-models, multiagent, react-flow |
| Kopya | 227 dosya, 2.0 MB; 1625 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Langflow is a powerful platform for building and deploying AI-powered agents and workflows. It provides developers with both a visual authoring experience and built-in API and MCP 

## Hangi işte kullanılır?

- [04.1 · Tekrarlayan bir işi otomatikleştirmek](../../04-ajan-otomasyon/GOREVLER.md#k04-1)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Install**

```shell
uv pip install langflow -U
```

**📦 Other install options**

```shell
make run_cli
```

**📦 Other install options**

```shell
read -rsp "Langflow administrator password: " LANGFLOW_SUPERUSER_PASSWORD; echo
export LANGFLOW_SUPERUSER_PASSWORD
docker run -p 7860:7860 -e LANGFLOW_SUPERUSER_PASSWORD langflowai/langflow:latest
```

## Özellikler (README'den otomatik)

- Visual builder interface to quickly get started and iterate.
- Source code access lets you customize any component using Python.
- Interactive playground to immediately test and refine your flows with step-by-step control.
- Multi-agent orchestration with conversation management and retrieval.
- Deploy as an API or export as JSON for Python apps.
- Deploy as an MCP server and turn your flows into tools for MCP clients.
- Observability with LangSmith, LangFuse and other integrations.
- Enterprise-ready security and scalability.

## README başlıkları (içerik haritası)

  - ✨ Highlight features
  - 🖥️ Langflow Desktop
  - ⚡️ Quickstart
    - Install locally (recommended)
      - Install
      - Run
  - 📦 Other install options
    - Run from source
    - Docker
  - 🛡️ Security
  - 🚀 Deployment
  - ⭐ Stay up-to-date
  - 👋 Contribute

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/langflow-ai__langflow/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile langflow-ai/langflow`
