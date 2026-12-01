# MakazhanAlpamys/Soup

> Fine-tune LLMs from one YAML. Layer streaming trains an 8B model on a 4 GB laptop GPU.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/MakazhanAlpamys/Soup |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Komut satırı aracı |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `5911d6ca90b696aecee7628187ffc5426305643f` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 10.784 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 52.9 MB |
| Son push | 2026-11-25 |
| Konular | cli, consumer-gpu, dpo, fine-tuning, gguf, huggingface, llm, llmops, local-ai, local-llm, lora, low-vram, machine-learning, ollama, peft, python, pytorch, qlora, sft, transformers |
| Kopya | 27 dosya, 2.0 MB; 312 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Fine-tune and post-train LLMs in one command. No SSH, no config hell.

## Hangi işte kullanılır?

- [05.4 · İnce ayar (fine-tuning) gerekiyor mu?](../../05-llm-altyapi/GOREVLER.md#k05-4) (alternatif)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**1. Install**

```bash
# Light core: CLI + config + data tools, no PyTorch
pipx install soup-cli
uv tool install soup-cli          # same idea, if you already use uv

# Add the training stack (torch, transformers, peft, trl, datasets, …)
pipx install "soup-cli[train]"

# Everything (train + serve + ui + data) in one shot
pipx install "soup-cli[all]"

# Or from GitHub (latest dev)
pipx install "git+https://github.com/MakazhanAlpamys/Soup.git"
```

**1. Install**

```bash
pip install soup-cli
pip install "soup-cli[train]"
pip install "soup-cli[all]"
pip install git+https://github.com/MakazhanAlpamys/Soup.git
```

## Özellikler (README'den otomatik)

- Zero SSH. Never SSH into a broken GPU box again.
- One config. A simple YAML file is all you need.
- Auto everything. Batch size, GPU detection, quantization — handled.
- Works locally. Train on your own GPU with QLoRA. No cloud required.

## README başlıkları (içerik haritası)

- Soup
  - Why Soup?
  - What's New
  - Quick Start
    - 1. Install
    - 2. Create a config
    - 3. Train, test, ship
  - Web UI
  - Configuration
  - Documentation
  - Data Formats
  - Common Commands
  - Supported Models
  - Docker
  - Requirements
  - Troubleshooting
  - Development
  - Support Soup
  - Contact
  - Citing Soup

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/MakazhanAlpamys__Soup/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile MakazhanAlpamys/Soup`
