# tesseract-ocr/tesseract

> Tesseract Open Source OCR Engine (main repository)

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/tesseract-ocr/tesseract |
| Dal | [06-rag-veri](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `3a260247375f091625378cd099713f7a4bf0e4d7` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 77.663 (26 Kasım 2026) |
| Dil | C++ |
| Upstream boyutu | 54.1 MB |
| Son push | 2026-11-25 |
| Konular | hacktoberfest, lstm, machine-learning, ocr, ocr-engine, tesseract, tesseract-ocr |
| Kopya | 767 dosya, 8.5 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

This package contains an OCR engine - libtesseract and a command line program - tesseract.

## Hangi işte kullanılır?

- [06.3 · PDF ya da görüntüden metin çıkarmak](../../06-rag-veri/GOREVLER.md#k06-3)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- tesseract-ocr - For tesseract users.
- tesseract-dev - For tesseract developers.

## README başlıkları (içerik haritası)

- Tesseract OCR
  - About
  - Brief history
  - Installing Tesseract
  - Running Tesseract
  - For developers
  - Support
  - Dependencies
  - Latest Version of README

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/tesseract-ocr__tesseract/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile tesseract-ocr/tesseract`
