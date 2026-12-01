# StarTrail-org/PixelRAG

> https://arxiv.org/abs/2606.28344. The end of web parsing. The beginning of scalable pixel-native search. link: https://pixelrag.ai/

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-24 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/StarTrail-org/PixelRAG |
| Dal | [06-rag-veri](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `2def8babd83fb05ba74c682f76d6ee7b6f1152f7` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 10.977 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 45.0 MB |
| Son push | 2026-11-24 |
| Konular | agent, ai, memory, multimodal, rag, search, searchengine, vision, vlm |
| Kopya | 32 dosya, 0.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Official codebase for PIXELRAG: Web Screenshots Beat Text for

## Hangi işte kullanılır?

- [06.1 · Belgelerimle konuşan bir asistan (RAG)](../../06-rag-veri/GOREVLER.md#k06-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Nothing in CI builds this image. It is best-effort and can drift when dependencies or
- On Apple Silicon the image builds without a renderer. The pinned headlessshell is
- The container runs as root, so Chrome renders with its sandbox disabled. Chrome's

## README başlıkları (içerik haritası)

  - What it is
  - Give Claude eyes
  - How it works
  - Pipelines
    - Search a pre-built index
    - Build an index from your own documents
    - Render a page programmatically
    - Embed tools (standalone)
    - Qdrant backend
    - Run the API in Docker
    - Training

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/StarTrail-org__PixelRAG/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile StarTrail-org/PixelRAG`
