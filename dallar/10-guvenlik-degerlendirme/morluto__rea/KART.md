# morluto/rea

> Reverse engineer anything with agents, from app behavior down to native binaries.

**Durum: Karantina** · Tersine mühendislik aracı: çift kullanımlı · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/morluto/rea |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Tersine mühendislik aracı: çift kullanımlı |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `2bb554e8b05b945b1bf6cfe7d25b9b1ca0b60e5c` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 478.487 (26 Kasım 2026) |
| Dil | TypeScript |
| Upstream boyutu | 223.9 MB |
| Son push | 2026-11-25 |
| Konular | agent-skills, ai, android, claude-code, cli, cpp, dsh-plugin, html, java, javascript, linux, mcp, nodejs, python, rea, react, rust, security, touhou, typescript |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

English · 简体中文 · 繁體中文 · 日本語 · 한국어 · Türkçe · Русский · Tiếng Việt · ไทย · Deutsch · Español · Français · Українська · Polski · Português (Brasil) · العربية · فارسی · Bahasa Indones · Ελληνικά · മലയാളം · Roman Urdu · Română · Български

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../10-guvenlik-degerlendirme/GOREVLER.md#raf): Karantina: tersine mühendislik aracı; çift kullanımlı

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- Installation and setup: agent registration, provider configuration, updates and uninstall.
- Readiness and troubleshooting: diagnose one agent or analysis engine.
- CLI and Evidence: commands, provider selection, snapshots, import/export and exit statuses.
- MCP contracts and agent prompts: tool results, sessions and guided investigations.
- Tool catalog: generated inventory of tools, providers and CLI commands.
- Discord — Ask questions and share what you’re investigating with our passionate community of over 50,000 reverse engineers and builders!
- Twitter / X — Follow @reatools for updates and announcements.
- Feedback & Ideas — Want a new feature or support for a file format? Open a GitHub issue or join our Discord and let us know.

## README başlıkları (içerik haritası)

- REA: Reverse Engineer Anything
    - One MCP for reverse engineering across binaries, applications, and runtime behavior.
  - Quick start
    - Connect your agent (MCP)
    - Use REA from the terminal (CLI)
    - Update REA
  - Showcases
    - DX-Ball: reconstruct a sound-pan calculation
    - Notion: trace the Electron clipboard bridge
    - TH04: recover a DOS bullet-ring calculation
  - How REA works
  - What you can analyze
  - Build RL environments
  - FAQ
  - Documentation
  - Community & Support
  - Contributing
  - Disclaimer

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/morluto__rea/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile morluto/rea`

> **Uyarı:** Tersine mühendislik aracı: çift kullanımlı. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
