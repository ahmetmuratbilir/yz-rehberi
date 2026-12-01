# QwenAudio/CosyVoice

> Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-05-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/QwenAudio/CosyVoice |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Makale kodu ya da model |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `074ca6dc9e80a2f424f1f74b48bdd7d3fea531cc` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 24.507 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 2.7 MB |
| Son push | 2026-05-25 |
| Konular | audio-generation, cantonese, chatbot, chatgpt, chinese, cosyvoice, cross-lingual, english, fine-grained, fine-tuning, gpt-4o, japanese, korean, multi-lingual, natural-language-generation, python, text-to-speech, tts, voice-cloning |
| Kopya | 164 dosya, 2.9 MB |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Fun-CosyVoice 3.0: Demos; Paper; Modelscope; Huggingface; CV3-Eval

## Hangi işte kullanılır?

- [08.6 · Metni sese çevirmek ya da sesli asistan kurmak](../../08-tasarim-medya/GOREVLER.md#k08-6)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Basic Usage**

```sh
python example.py
```

**vLLM Usage**

```sh
conda create -n cosyvoice_vllm --clone cosyvoice
conda activate cosyvoice_vllm
# for vllm==0.9.0
pip install vllm==v0.9.0 transformers==4.51.3 numpy==1.26.4 -i https://mirrors.aliyun.com/pypi/simple/ --trusted-host=mirrors.aliyun.com
# for vllm>=0.11.0
pip install vllm==v0.11.0 transformers==4.57.1 numpy==1.26.4 -i https://mirrors.aliyun.com/pypi/simple/ --trusted-host=mirrors.aliyun.com
python vllm_example.py
```

## Özellikler (README'den otomatik)

- Language Coverage: Covers 9 common languages (Chinese, English, Japanese, Korean, German, Spanish, French, Italian, Russian), 18+ Chinese dialects/accents (Guangdong, Minnan, Sichu
- Content Consistency & Naturalness: Achieves state-of-the-art performance in content consistency, speaker similarity, and prosody naturalness.
- Pronunciation Inpainting: Supports pronunciation inpainting of Chinese Pinyin and English CMU phonemes, providing more controllability and thus suitable for production use.
- Text Normalization: Supports reading of numbers, special symbols and various text formats without a traditional frontend module.
- Bi-Streaming: Support both text-in streaming and audio-out streaming, and achieves latency as low as 150ms while maintaining high-quality audio output.
- Instruct Support: Supports various instructions such as languages, dialects, emotions, speed, volume, etc.

## README başlıkları (içerik haritası)

  - 👉🏻 CosyVoice 👈🏻
  - Highlight🔥
    - Key Features
  - Roadmap
  - Evaluation
  - Install
    - Clone and install
    - Model download
    - Basic Usage
      - vLLM Usage
      - Start web demo
      - Advanced Usage
      - Build for deployment
      - Using Nvidia TensorRT-LLM for deployment
  - Discussion & Communication
  - Ecosystem
  - Disclaimer

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/QwenAudio__CosyVoice/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile QwenAudio/CosyVoice`
