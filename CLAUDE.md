@AGENTS.md

## Claude Code'a özel

- `.claude/settings.json`, `dallar/**/kod/**` için Read ve Edit araçlarını engeller.
- Okuma ağırlıklı işleri `Explore` ve `ozetleyici` ajanlarına ver; ikisi de Haiku ile çalışır. `CLAUDE_CODE_SUBAGENT_MODEL` ortam değişkeni tanımlıysa ajan dosyasındaki modeli ve Agent çağrısındaki `model` parametresini ezer (9 Aralık 2026 ölçümü).
- `rehber` becerisi kuruluysa ([global/beceriler/rehber/SKILL.md](global/beceriler/rehber/SKILL.md)), becerideki giriş kapısının dört durumundan birinde onu kullan: kişisel veri, dışarı çıkan çıktı ya da kurulum, uzmanlık ya da toplu iş, büyük ya da kritik iş.
- Başkalarına dağıtım için aynı beceri ve ajanlar `eklenti/yz-rehber/` altında Claude Code eklentisi olarak üretilir; pazar yeri dosyası `.claude-plugin/marketplace.json`. Bu bilgisayarda kit kurulu olduğu için eklentiyi ayrıca kurma: aynı beceri iki kez yüklenir.
