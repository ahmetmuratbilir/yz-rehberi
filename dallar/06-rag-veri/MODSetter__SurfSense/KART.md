# MODSetter/SurfSense

> Air-gapped, private AI for confidential documents. Open-source NotebookLM alternative that runs on your computer. Join our Discord: https://discord.gg/ejRNvftDp9

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/MODSetter/SurfSense |
| Dal | [06-rag-veri](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `5d9e1294f59d58e8f037072fff5501885380101c` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 16.956 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 466.2 MB |
| Son push | 2026-11-24 |
| Konular | air-gapped, document-ai, electron, flashcards, legal-ai, local-ai, local-first, local-llm, mcp, mcp-server, notebooklm, notebooklm-alternative, notebooklm-mcp, offline, ollama, privacy, private-ai, rag, self-hosted, self-hosted-ai |
| Kopya | 190 dosya, 2.0 MB; 583 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Air-gapped, private AI for confidential documents.

## Hangi işte kullanılır?

- [06.1 · Belgelerimle konuşan bir asistan (RAG)](../../06-rag-veri/GOREVLER.md#k06-1)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Install SurfSense and do the initial onboarding setup.
- Drop your files or folders in your sources.
- Ask the agent to search or extract or edit your files.
- Discord for help, Issues for bugs, Discussions for ideas.
- Contributing: PRs go against dev; see CONTRIBUTING.md and surfsenselocal/ for the dev loop. How it works is in docs/.

## README başlıkları (içerik haritası)

- SurfSense
  - Quick start
  - What it does with each format
  - Plugins
  - How it compares
  - Community

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/MODSetter__SurfSense/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile MODSetter/SurfSense`
