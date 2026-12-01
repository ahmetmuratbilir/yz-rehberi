# openai/tiktoken

> tiktoken is a fast BPE tokeniser for use with OpenAI's models.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-08 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/openai/tiktoken |
| Dal | [02-bilim-temelleri](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `79dc2c0533685b893616c78160b5d9e40876e724` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 19.725 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 0.1 MB |
| Son push | 2026-11-08 |
| Konular | — |
| Kopya | 30 dosya, 0.1 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

tiktoken is a fast BPE tokeniser for use with

## Hangi işte kullanılır?

- [02.3 · Türkçe metnin token maliyetini ölçmek](../../02-bilim-temelleri/GOREVLER.md#k02-3)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- It's reversible and lossless, so you can convert tokens back into the original text
- It works on arbitrary text, even text that is not in the tokeniser's training data
- It compresses the text: the token sequence is shorter than the bytes corresponding to the
- It attempts to let the model see common subwords. For instance, "ing" is a common subword in

## README başlıkları (içerik haritası)

- ⏳ tiktoken
  - Performance
  - Getting help
  - What is BPE anyway?
  - Extending tiktoken

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/02-bilim-temelleri/openai__tiktoken/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile openai/tiktoken`
