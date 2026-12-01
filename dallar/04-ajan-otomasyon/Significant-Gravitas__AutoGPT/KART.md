# Significant-Gravitas/AutoGPT

> AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the tools, so that you can focus on what matters.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Significant-Gravitas/AutoGPT |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `dd0b5f73266ea5f3dfab37ebccd93049af58e106` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 188.197 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 671.3 MB |
| Son push | 2026-11-25 |
| Konular | agentic-ai, agents, ai, artificial-intelligence, autonomous-agents, claude, gpt, llama-api, llm, openai, python |
| Kopya | 197 dosya, 2.0 MB; 533 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Bring in specialists for content, sales, research, and recurring work. Brief them in plain English. Let Otto coordinate.

## Hangi işte kullanılır?

- [04.1 · Tekrarlayan bir işi otomatikleştirmek](../../04-ajan-otomasyon/GOREVLER.md#k04-1) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Get started**

```bash
docker run -d \
  --name autogpt \
  --restart unless-stopped \
  --shm-size 2g \
  --ulimit nofile=65536:65536 \
  --log-driver json-file \
  --log-opt max-size=50m \
  --log-opt max-file=5 \
  -p 127.0.0.1:3000:3000 \
  -e AUTOGPT_PUBLIC_URL=http://localhost:3000 \
  -v autogpt-data:/data \
  significantgravitas/autogpt:latest
```

**Get started**

```bash
docker exec autogpt autogpt-admin promote you@example.com
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Choose your Expert. Tell Otto what you need, pick a specialist, or create one for your own way of working.
- Brief them on the job. Share the context, connect the apps they need, and agree on the first outcome.
- Review and refine. Check the work and adjust the instructions. Activate routines for jobs that keep coming back.
- Visual builder: connect blocks, branch logic, and control the steps.
- Marketplace: discover workflows you can adapt to your work.
- Integrations: connect the tools your team uses.
- API and MCP server: run and build workflows from your own code, or from an AI coding agent.

## README başlıkları (içerik haritası)

- AutoGPT — Your team of AI Experts
  - One conversation. The right expertise.
  - See the team at work
  - From a first brief to a routine
  - Get started
    - AutoGPT Platform
    - Self-host AutoGPT
  - Workflows when you need more control
  - Build with us
  - AutoGPT Classic

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/Significant-Gravitas__AutoGPT/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Significant-Gravitas/AutoGPT`
