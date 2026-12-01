# mozilla-ai/llamafile

> Distribute and run LLMs with a single file.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-09 · lisans NOASSERTION · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/mozilla-ai/llamafile |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `334e66444a96d5429fd2d667301bd067029b1eb5` (2026-11-26) |
| Lisans | NOASSERTION |
| Yıldız | 26.723 (26 Kasım 2026) |
| Dil | C++ |
| Upstream boyutu | 27.8 MB |
| Son push | 2026-11-09 |
| Konular | cross-platform, gguf, llama-cpp, local-ai, local-inference, local-llm, open-source-ai, single-file-executable, speech-to-text |
| Kopya | 764 dosya, 31.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

<img src="docs/images/llamafile-640x640.png" width="320" height="320" alt="[line drawing of llama animal head in front of slightly open manilla folder filled with files]">

## Hangi işte kullanılır?

- [05.2 · Modeli kendi bilgisayarında çalıştırmak](../../05-llm-altyapi/GOREVLER.md#k05-2) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```sh
# Download an example model (Qwen3.5 0.8B)
curl -LO https://huggingface.co/mozilla-ai/llamafile_0.10/resolve/main/Qwen3.5-0.8B-Q8_0.llamafile

# Make it executable (macOS/Linux/BSD)
chmod +x Qwen3.5-0.8B-Q8_0.llamafile

# Run it
./Qwen3.5-0.8B-Q8_0.llamafile
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Pre-built llamafiles
- Running a llamafile
- Creating llamafiles
- Source installation
- Technical details
- Supported Systems
- Troubleshooting

## README başlıkları (içerik haritası)

- llamafile
  - v0.10.
  - Quick Start
  - Documentation
  - Licensing

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/mozilla-ai__llamafile/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile mozilla-ai/llamafile`
