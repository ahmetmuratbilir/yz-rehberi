# contentauth/c2pa-rs

> Rust SDK for the core C2PA (Coalition for Content Provenance and Authenticity) specification

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/contentauth/c2pa-rs |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `bf30cc5ed8785165a42e17845ffe9eb2be4d4f4e` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 455 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 326.6 MB |
| Son push | 2026-11-25 |
| Konular | c2pa, metadata |
| Kopya | 30 dosya, 0.2 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

For information on support tiers for CI tests, see Support tiers for the CAI Rust SDK

## Hangi işte kullanılır?

- [10.6 · YZ ile üretilen içeriği işaretlemek ya da tespit etmek](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-6)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Installation**

```sh
make test
```

**Installation**

```sh
make release
```

## Özellikler (README'den otomatik)

- Create and sign C2PA claims and manifests.
- Create, sign, and validate CAWG identity assertions in C2PA manifests. See Using the CAWG identity assertion for more information.
- Embed manifests in supported file formats.
- Parse and validate manifests found in supported file formats.
- Share configuration efficiently across multiple operations and threads through contexts using Arc.

## README başlıkları (içerik haritası)

- CAI Rust library
  - Key features
  - State of the project
    - Which branch to use
    - New API
    - Context API for configuration
  - Installation
    - Prerequisites
    - Build
    - Add dependency
  - Contributions and feedback

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/contentauth__c2pa-rs/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile contentauth/c2pa-rs`
