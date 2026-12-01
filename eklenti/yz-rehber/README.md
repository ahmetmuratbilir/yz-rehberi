# yz-rehber: Claude Code eklentisi

Bu klasördeki `skills/` ve `agents/` dosyaları `global/` klasöründen otomatik kopyalanır (`python -I araclar/arsivle.py kartlar`). Elle düzenleme; kaynağı düzenle.

İçinde:
- `rehber` becerisi: çok adımlı işlerde kendiliğinden devreye giren protokol. Elle çağırmak için `/yz-rehber:rehber`.
- `yz-rehber:Explore` ve `yz-rehber:ozetleyici`: Haiku ile çalışan okuma ajanları.

Eklenti yalnızca protokolü getirir. Kartlar, model haritası ve repo arşivi rehber klasöründedir; bu klasör ayrıca gerekir. Kurulum için kök README'deki "Kurulum" bölümüne bak.
