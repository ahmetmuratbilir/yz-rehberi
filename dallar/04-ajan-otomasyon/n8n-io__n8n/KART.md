# n8n-io/n8n

> Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-26 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/n8n-io/n8n |
| Dal | [04-ajan-otomasyon](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `8bef9c8156d0b225672f57da1fc096d7714e2316` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 212.149 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 873.6 MB |
| Son push | 2026-11-26 |
| Konular | ai, apis, automation, cli, data-flow, development, integration-framework, integrations, ipaas, low-code, low-code-platform, mcp, mcp-client, mcp-server, n8n, no-code, self-hosted, typescript, workflow, workflow-automation |
| Kopya | 252 dosya, 2.0 MB; 907 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Fair-code platform to build and deploy AI agents and workflows. Combine a visual canvas with custom code, run it self-hosted or in the cloud, and connect to 1500+ integrations. AI 

## Hangi işte kullanılır?

- [04.1 · Tekrarlayan bir işi otomatikleştirmek](../../04-ajan-otomasyon/GOREVLER.md#k04-1)
- [04.4 · Düzenli rapor üretmek](../../04-ajan-otomasyon/GOREVLER.md#k04-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```sh
curl -fsSL https://get.n8n.io | sh
```

> **Dikkat:** Bu komut internetten indirdiği betiği doğrudan çalıştırıyor. Önce betiği indirip oku ([10.4](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-4)).

**Quick Start**

```text
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

## Özellikler (README'den otomatik)

- AI-Native Automation Platform: Build and operationalize AI workflows and multi-step agents using your own data, models, and tools
- Model Flexibility, No Lock-In: Connect to OpenAI, Anthropic, Google, or open-source models and switch providers without changing your architecture
- From Prototype to Production: Design multi-step AI workflows with logic, tool use, human approvals, and full observability
- Code When You Need It: Combine visual building with JavaScript, Python, and npm packages for advanced AI workflows
- Enterprise-Ready AI: Self-host or deploy securely with role-based access, audit trails, and support for sensitive data
- Leverage What Already Exists: 1500+ integrations and 9,000+ workflow templates to connect AI with your existing systems

## README başlıkları (içerik haritası)

- n8n – The Platform for AI Agents and Workflow Automation
  - Key Capabilities
  - Quick Start
  - Resources
  - Support
  - Contributing
  - Join the Team
  - What does n8n mean?

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/04-ajan-otomasyon/n8n-io__n8n/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile n8n-io/n8n`
