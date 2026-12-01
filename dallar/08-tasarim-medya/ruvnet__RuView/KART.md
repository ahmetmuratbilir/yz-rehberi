# ruvnet/RuView

> π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-26 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/ruvnet/RuView |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `20fba4d97bb718f3f5a8e165ad810442d481443e` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 105.196 (26 Kasım 2026) |
| Dil | Rust |
| Upstream boyutu | 419.5 MB |
| Son push | 2026-11-26 |
| Konular | claude, claude-code, esp32, firmware, home-assistant, home-automation, iot, mcp, monitoring, networking, pose-estimation, react, rf, self-learning, spatial-intelligence, typescript, webassembly, wifi, wifi-security |
| Kopya | 230 dosya, 2.0 MB; 1044 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

Turn ordinary WiFi into a spatial intelligence / sensing system. Detect people, measure breathing and heart rate, track movement, and monitor rooms — through walls, in the dark, wi

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../08-tasarim-medya/GOREVLER.md#raf): WiFi sinyaliyle algılama; deneysel, bu rehberde kart yok

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Presence and occupancy — detect people through walls, count them, track entries and exits
- Vital signs — breathing rate and heart rate, contactless, while sleeping or sitting
- Activity recognition — walking, sitting, gestures, falls — from temporal CSI patterns
- Environment mapping — RF fingerprinting identifies rooms, detects moved furniture, spots new objects
- Sleep quality — overnight monitoring with sleep stage classification and apnea screening
- Camera-free pose — estimate 17 body keypoints from WiFi CSI
- Built-in model workflow — record CSI, train models, load RVF files, and switch LoRA profiles
- Local automation — HOMECORE provides state, history, automations, signed Wasm plugins, voice hooks, and HomeKit support
- Unified RF world model — combine WiFi CSI, radar, UWB, and cellular sensing in one privacy-bounded scene model; accuracy is still synthetic until real-data validation
- Governed evidence — attach privacy policy, uncertainty, provenance, and witness records to sensing events
- RuView MetaHarness — use an AI operator to onboard, calibrate, train, verify, and check sensing claims
- source-cited guidance;
- device access for CSI nodes, radar and LiDAR;
- firmware flashing with boot evidence;
- one MCP server, usable over stdio or HTTP for ChatGPT, with a live console widget;
- a Claude Code mod;
- guarded Claude Code/Codex agents;
- deterministic verification;
- an honesty check for accuracy claims.
- Agent runs are read-only by default. Workspace writes require both --allow-write and --confirm.

## README başlıkları (içerik haritası)

- π RuView
  - See through walls with WiFi
    - π RuView is a WiFi sensing platform that turns radio signals into spatial intelligence.
    - Built for low-power edge applications
  - >
  - 🤗 Pretrained model on Hugging Face
    - Results & proof
    - Model weights: what's real, what's not
  - 🧩 Edge Module Catalog
    - 🫀 Health &mdash; 14 modules
    - 🔒 Security &mdash; 14 modules
    - 🏢 Building &mdash; 11 modules
    - 🛍️ Retail &mdash; 7 modules
    - 🏭 Industrial &mdash; 7 modules
    - 🔬 Research &mdash; 12 modules
    - 🤖 Ai &mdash; 15 modules
    - 🐝 Swarm &mdash; 11 modules
    - 📡 Signal &mdash; 6 modules
    - 🌐 Network &mdash; 1 modules
    - 🛠️ Developer &mdash; 7 modules
  - 🔬 How It Works
  - 🏢 Use Cases & Applications
  - 🧠 Self-Learning WiFi AI
  - 🧩 Claude Code & Codex Plugin
  - 📖 Documentation
  - 🚧 Beta software
  - 🤝 Creator Affiliate Program
  - 📞 Support

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/ruvnet__RuView/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile ruvnet/RuView`
