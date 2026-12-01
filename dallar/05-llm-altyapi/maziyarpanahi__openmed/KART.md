# maziyarpanahi/openmed

> Local-first healthcare AI: clinical NER and HIPAA PII de-identification on hardware you control. 2,200+ medical models, 35 model-backed PII languages, and Python, MLX, Android and browser runtimes. Apache-2.0 SDK.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/maziyarpanahi/openmed |
| Dal | [05-llm-altyapi](../README.md) |
| Tür | Kütüphane ya da çerçeve |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `3ee61a8637f7c454c04bfbe07d378b7cf01819fa` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 5.848 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 126.0 MB |
| Son push | 2026-11-25 |
| Konular | android, clinical-nlp, healthcare, hipaa, ios, javascript, llm, local-llm, mlx, ner, nlp, on-device, on-premise, pii, pii-detection, python, skills, sovereign-ai, swift, swiftui |
| Kopya | 211 dosya, 2.0 MB; 964 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Turn clinical text into structured, de-identified insight on hardware you control. OpenMed's core local runtime performs extraction and de-identification after required model artifacts are available. Model downloads, remote-provider adapters, telemetry-enabled pa

## Hangi işte kullanılır?

- [10.5 · Metindeki kişisel verileri ayıklamak (anonimleştirme)](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-5)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `belgeler/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**Quick start**

```bash
# Core + Hugging Face runtime (Linux, macOS, Windows; CPU or CUDA)
pip install --upgrade "openmed[hf]"

# Add the REST service
pip install --upgrade "openmed[hf,service]"

# Apple Silicon acceleration (MLX)
pip install --upgrade "openmed[mlx]"
```

**Quick start**

```text
Successfully installed openmed-...
```

**Quick start**

```python
from openmed import analyze_text

result = analyze_text(
  "Patient received 75mg "
  "clopidogrel for NSTEMI.",
  model_name=
  "pharma_detection_superclinical",
)
print([(e.label, e.text) for e in result.entities])
```

## Özellikler (README'den otomatik)

- Curated model catalog: validate each model, license, and dataset for your use case.
- Safe Harbor-aligned configuration: can target the 18 identifier categories; expert deployment review remains required, and use of the SDK does not itself establish HIPAA compliance
- Supported execution paths: CPU, CUDA, MLX, mobile, service, and browser adapters vary by environment and artifact.
- Deployment interfaces: Python, containers, services, and batch workflows require configuration and validation.
- SDK source: released under the Apache-2.0 License; model and dataset terms vary.

## README başlıkları (içerik haritası)

  - Your Data. Your Model. Your Hardware.
  - See it in action
  - 30-second example
  - Clinical brief in 30 seconds
  - Building with an agent?
  - Why OpenMed?
  - On-device on Apple: Swift, MLX & iOS
  - On-device on Android — Kotlin & ONNX Runtime Mobile
    - The same ONNX model on Python CPU
    - The same ONNX model in the browser
  - How it works
  - Agent Skills — build with OpenMed from your coding agent
  - Quick start
  - Models
  - Privacy: PII detection & de-identification
  - Multilingual PII (42 supported routes; 35 model-backed)
  - REST API
  - Documentation
  - Meet the mascot
  - Contributing
  - Security
  - Credits

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/05-llm-altyapi/maziyarpanahi__openmed/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile maziyarpanahi/openmed`
