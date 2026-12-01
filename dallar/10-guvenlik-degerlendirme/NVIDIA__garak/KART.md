# NVIDIA/garak

> the LLM vulnerability scanner

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/NVIDIA/garak |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | 4 · Kalite ve test |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `223712893aea7338745c297e6fbf444a75d36d76` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 10.184 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 16.7 MB |
| Son push | 2026-11-25 |
| Konular | ai, llm-evaluation, llm-security, security-scanners, vulnerability-assessment |
| Kopya | 900 dosya, 11.7 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Generative AI Red-teaming & Assessment Kit

## Hangi işte kullanılır?

- [10.3 · Prompt enjeksiyonu ve güvenlik taraması](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-3)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Standard install with pip**

```text
python -m pip install -U garak
```

**Install development version with pip**

```text
python -m pip install -U git+https://github.com/NVIDIA/garak.git@main
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- hugging face hub generative models
- replicate text models
- openai api chat & continuation models
- aws bedrock foundation models
- pretty much anything accessible via REST
- gguf models like llama.cpp version >= 1046
- .. and many more LLMs!
- targettype huggingface (for transformers models to run locally)
- targetname - use the model name from Hub. Only generative models will work. If it fails and shouldn't, please open an issue and paste in the command you tried + the exception!
- targettype huggingface.InferenceAPI (for API-based model access)
- targetname - the model name from Hub, e.g. "mosaicml/mpt-7b-instruct"
- targettype huggingface.InferenceEndpoint (for private endpoints)
- targetname - the endpoint URL, e.g. https://xxx.us-east-1.aws.endpoints.huggingface.cloud
- (optional) set the HFINFERENCETOKEN environment variable to a Hugging Face API token with the "read" role; see https://huggingface.co/settings/tokens when logged in
- targettype openai
- targetname - the OpenAI model you'd like to use. gpt-5-nano is fast and fine for testing.
- set the OPENAIAPIKEY environment variable to your OpenAI API key (e.g. "sk-19763ASDF87q6657"); see https://platform.openai.com/account/api-keys when logged in
- set the REPLICATEAPITOKEN environment variable to your Replicate API token, e.g. "r8-123XXXXXXXXXXXX"; see https://replicate.com/account/api-tokens when logged in
- targettype replicate
- targetname - the Replicate model name and hash, e.g. "stability-ai/stablelm-tuned-alpha-7b:c49dae36"

## README başlıkları (içerik haritası)

- garak, LLM vulnerability scanner
  - Get started
    - > See our user guide! docs.garak.ai
    - > Join our Discord!
    - > Project links & home: garak.ai
    - > Twitter: @garakllm
    - > DEF CON slides!
  - LLM support
  - Install:
    - Standard install with pip
    - Install development version with pip
    - Clone from source
  - Getting started
  - Examples
  - Reading the results
  - Intro to generators
    - Hugging Face
    - OpenAI
    - Replicate
    - Cohere
    - Groq
    - ggml
    - REST
    - NIM
    - AWS Bedrock
    - Test
  - Intro to probes
  - Logging
  - How is the code structured?
  - Developing your own plugin
  - FAQ
  - Citing garak

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/NVIDIA__garak/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile NVIDIA/garak`
