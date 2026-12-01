# ed-donner/llm_engineering

> Repo to accompany my mastering LLM engineering course

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-21 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ed-donner/llm_engineering |
| Dal | [01-ogrenme](../README.md) |
| Tür | Kurs, kitap ya da cookbook |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `ffd6b2fab5f057bdd8f54f4cd6dd697500675687` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 8.061 (26 Kasım 2026) |
| Dil | Jupyter Notebook |
| Upstream boyutu | 538.7 MB |
| Son push | 2026-11-21 |
| Konular | — |
| Kopya | 630 dosya, 1.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

If you're looking at this in Cursor, please right click on the filename in the Explorer on the left, and select "Open preview", to view the formatted version.

## Hangi işte kullanılır?

- [01.1 · Yeni bir YZ konusunu öğrenmek](../../01-ogrenme/GOREVLER.md#k01-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Download and install Ollama from https://ollama.com noting that on a PC you might need to have administrator permissions for the install to work properly. On a Mac, the current rel
- On a PC, start a Command prompt / Powershell (Press Win + R, type cmd, and press Enter). On a Mac, start a Terminal (Applications > Utilities > Terminal).
- Run ollama run llama3.2 or for smaller machines try ollama run llama3.2:1b - please note steer clear of Meta's latest model llama3.3 because at 70B parameters that's way too large 
- If this doesn't work: you may need to run ollama serve in another Powershell (Windows) or Terminal (Mac), and try step 3 again. On a PC, you may need to be running in an Admin inst
- And if that doesn't work on your box, I've set up this on the cloud. This is on Google Colab, which will need you to have a Google account to sign in, but is free: https://colab.re
- For OpenAI: Always use model gpt-6-luna in the code
- For Anthropic: Always use model claude-haiku-5-5 in the code instead of the other Claude models
- During week 7, look out for my instructions for using the cheaper dataset

## README başlıkları (içerik haritası)

- LLM Engineering - Master AI and LLMs
  - Your 8 week journey to proficiency starts today
    - Answers to the most common questions
    - Before you begin
  - Instant Gratification instructions for Week 1, Day 1 - with Llama 3.2 not Llama 3.3
    - Important note: see my warning about Llama3.3 below - it's too large for home computers! Stick with llama3.2 - several students have missed this warning...
  - Before the Setup instructions - a special note
  - OK - now on to Setup instructions
    - An important point on API costs (which are optional! No need to spend if you don't wish)
    - Free alternative to Paid APIs
    - How this Repo is organized
    - The most important part
  - Starting in Week 3, we'll also be using Google Colab for running with GPUs
    - Monitoring API charges
  - Other resources

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/ed-donner__llm_engineering/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ed-donner/llm_engineering`
