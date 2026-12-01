# promptfoo/promptfoo

> Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, DeepSeek, and more. Simple declarative configs with command line and CI/CD integration.  Used by OpenAI and Anthropic.

**Durum: Önerilir** · çekirdek (★): bu dalda ilk bakılacaklardan · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/promptfoo/promptfoo |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | 4 · Kalite ve test |
| Çekirdek | Evet: bu dalda ilk bakılacaklardan |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `4a30804e923995e3a4249a8ba60e64cb24eed23d` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 27.688 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 816.3 MB |
| Son push | 2026-11-25 |
| Konular | ci, ci-cd, cicd, evaluation, evaluation-framework, llm, llm-eval, llm-evaluation, llm-evaluation-framework, llmops, pentesting, prompt-engineering, prompt-testing, prompts, rag, red-teaming, testing, vulnerability-scanners |
| Kopya | 448 dosya, 2.0 MB; 838 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

promptfoo is a CLI and library for evaluating and red-teaming LLM-based apps. Stop using trial-and-error... start shipping secure, reliable agents

## Hangi işte kullanılır?

- [09.2 · Prompt'u ölçerek iyileştirmek](../../09-prompt-baglam/GOREVLER.md#k09-2)
- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kaynak/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick Start**

```sh
npm install -g promptfoo
promptfoo init --example getting-started
```

**Quick Start**

```sh
export OPENAI_API_KEY=sk-abc123
```

**Quick Start**

```sh
cd getting-started
promptfoo eval
promptfoo view
```

## Özellikler (README'den otomatik)

- Developer-first: Fast, with features like live reload and caching
- Private: LLM evals run 100% locally - your prompts never leave your machine
- Flexible: Works with any LLM API or programming language
- Battle-tested: Powers LLM apps serving 10M+ users in production
- Data-driven: Make decisions based on metrics, not gut feel
- Open source: MIT licensed, with an active community

## README başlıkları (içerik haritası)

- Promptfoo: LLM evals & red teaming
  - Quick Start
  - What can you do with Promptfoo?
  - Why Promptfoo?
  - Learn More
  - Contributing

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- **Kodun tamamı çekildi:** [`kaynak/`](kaynak/) (sabit sürüm). Geniş arama yapma; yalnızca gereken dosyayı oku.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/promptfoo__promptfoo/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile promptfoo/promptfoo`
