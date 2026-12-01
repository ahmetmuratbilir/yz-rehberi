# deepseek-ai/deepseek-harness

> DeepSeek Harness: Everything is a Plugin.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-22 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/deepseek-ai/deepseek-harness |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `4b399c39a6d1479cd84ca591b4d7c88e24d38a96` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 287.075 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 414.4 MB |
| Son push | 2026-11-22 |
| Konular | ai-agents, cordis, dsh, dsh-plugin |
| Kopya | 230 dosya, 2.0 MB; 2802 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

DeepSeek Harness (dsh) is an open-source agent harness developed by DeepSeek AI.

## Hangi işte kullanılır?

- [03.1 · Yeni bir projeye YZ kurulumu](../../03-yz-ile-yazilim/GOREVLER.md#k03-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Submit feedback or bug reports through GitHub Discussions.
- Add the dsh-plugin topic to your plugin repository for discoverability.
- Join DeepSeek Harness Discord community.

## README başlıkları (içerik haritası)

- DeepSeek Harness
  - Developer preview
  - Run
    - Run from npm
    - Run from source
  - Community and support
  - Contributing
  - Development

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/deepseek-ai__deepseek-harness/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile deepseek-ai/deepseek-harness`
