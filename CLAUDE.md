@AGENTS.md

## Claude Code'a özel

- `.claude/settings.json`, `dallar/**/kod/**` için Read ve Edit araçlarını engeller.
- Okuma ağırlıklı işleri `Explore` ve `ozetleyici` ajanlarına ver; ikisi de Haiku ile çalışır.
- `rehber` becerisi kuruluysa ([global/beceriler/rehber/SKILL.md](global/beceriler/rehber/SKILL.md)), çok adımlı bir işte onu kullan.
- Başkalarına dağıtım için aynı beceri ve ajanlar `eklenti/yz-rehber/` altında Claude Code eklentisi olarak üretilir; pazar yeri dosyası `.claude-plugin/marketplace.json`. Bu bilgisayarda kit kurulu olduğu için eklentiyi ayrıca kurma: aynı beceri iki kez yüklenir.
