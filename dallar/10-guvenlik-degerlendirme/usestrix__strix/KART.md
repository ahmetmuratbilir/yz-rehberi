# usestrix/strix

> Open-source AI penetration testing tool to find and fix your app’s vulnerabilities.

**Durum: Karantina** · Saldırı (pentest) aracı: yalnızca izinli sistemlerde · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/usestrix/strix |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Komut satırı aracı |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Saldırı (pentest) aracı: yalnızca izinli sistemlerde |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `9ed84f99c8f13fc921baebc59e0c696108cfab3e` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 77.602 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 18.2 MB |
| Son push | 2026-11-25 |
| Konular | agents, ai-hacking, ai-penetration-testing, ai-pentesting, ai-security, artificial-intelligence, bug-bounty, code-quality, ctf-tools, cybersecurity, cybersecurity-tools, ethical-hacking, hacking, llm-security, offensive-security, penetration-testing, pentesting-tools, red-teaming, security, security-automation |

## Değerlendirmemiz

7 ölçütlü testte ortalama **4.0**, karar: **Seçici kullan**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

Strix are autonomous AI penetration testing agents that act just like real hackers - they run your code dynamically, find vulnerabilities, and validate them through actual proofs-o

## Hangi işte kullanılır?

- [10.3 · Prompt enjeksiyonu ve güvenlik taraması](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-3) (alternatif)

## Özellikler (README'den otomatik)

- Full pentesting toolkit - reconnaissance, exploitation, and validation out of the box
- Multi-agent orchestration - teams of AI pentesters that collaborate and scale
- Real exploit validation - working PoCs, not false positives like legacy vulnerability scanners
- Developer‑first CLI - actionable findings with remediation guidance
- Auto‑fix & reporting - generate patches and compliance-ready pentest reports
- HTTP Interception Proxy - Full request/response manipulation and analysis with Caido
- Browser Exploitation - Automated browser for testing XSS, CSRF, clickjacking, and auth bypass flows
- Shell & Command Execution - Interactive terminal for exploit development and post-exploitation
- Custom Exploit Runtime - Python sandbox for writing and validating proof-of-concept exploits
- Reconnaissance & OSINT - Automated attack surface mapping, subdomain enumeration, and fingerprinting
- Static & Dynamic Code Analysis - SAST + DAST capabilities for comprehensive application security testing
- Vulnerability Knowledge Base - Structured findings with CVSS scoring and OWASP classification
- Broken Access Control - IDOR, privilege escalation, auth bypass
- Injection Attacks - SQL injection, NoSQL injection, OS command injection, SSTI
- Server-Side Vulnerabilities - SSRF, XXE, insecure deserialization, RCE
- Client-Side Attacks - XSS (stored/reflected/DOM), prototype pollution, CSRF
- Business Logic Flaws - Race conditions, payment manipulation, workflow bypass
- Authentication & Session - JWT attacks, session fixation, credential stuffing vectors
- Infrastructure & Cloud - Misconfigurations, exposed services, cloud security issues
- API Security - Broken authentication, mass assignment, rate limiting bypass
- Distributed Pentesting - Specialized AI agents for recon, exploitation, and post-exploitation
- Scalable Security Testing - Parallel execution across multiple targets for fast, comprehensive coverage
- Dynamic Coordination - Agents share discoveries, chain vulnerabilities, and collaborate like a red team

## README başlıkları (içerik haritası)

- Strix
    - The open-source AI pentesting tool. Autonomous AI hackers that find and fix your app’s vulnerabilities.
  - Strix Overview
  - Use Cases
  - 🚀 Quick Start
    - Installation & First Scan
    - Updating
  - Ways to Run Strix
  - ☁️ Strix Cloud
  - 🏢 Enterprise
  - 🤖 Use Strix from Your Coding Agent
  - ✨ Features
    - Agentic Pentesting Tools
    - Comprehensive Vulnerability Scanner
    - Graph of Agents (Multi-Agent Pentesting)
  - 🖥️ Local Web Viewer
  - Usage Examples
    - Basic Usage
    - API Testing (OpenAPI / Swagger / Postman)
    - Advanced Testing Scenarios
    - Headless Mode
    - CI/CD (GitHub Actions)
    - Configuration
      - Sign in with a ChatGPT subscription
      - Use the managed platform: strix cloud
      - Connect your own MCP servers
  - Documentation
  - Contributing
  - Join Our Community
  - Support the Project

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/usestrix__strix/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile usestrix/strix`

> **Uyarı:** Saldırı (pentest) aracı: yalnızca izinli sistemlerde. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
