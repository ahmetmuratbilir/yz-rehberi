# Panniantong/Agent-Reach

> Give your AI agent eyes to see the entire internet. Read & search Twitter, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu — one CLI, zero API fees.

**Durum: Karantina** · Platformları API'siz okuma: platform şartları · son güncelleme 2026-11-24 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/Panniantong/Agent-Reach |
| Dal | [06-rag-veri](../README.md) |
| Tür | Komut satırı aracı |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | 5 · Karantina |
| Çekirdek | — |
| Risk | Platformları API'siz okuma: platform şartları |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `8d9ecc1f5521fe7d223cde782aaa4005695e2671` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 114.738 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 3.3 MB |
| Son push | 2026-11-24 |
| Konular | agent-infrastructure, ai-agent, ai-search, automation, bilibili, claude-code, cli, cursor, free-api, llm-tools, mcp, python, reddit-scraper, twitter-scraper, web-scraper, xiaohongshu, youtube-transcript |

## Değerlendirmemiz

7 ölçütlü testte ortalama **3.3**, karar: **Dikkatli**. Ayrıntı: [rehber/repo-degerlendirme.md](../../../rehber/repo-degerlendirme.md).

## Ne yapar? (README girişi)

Bright Data 亮数据 | 全球领先的数据采集基础设施。Scraper Studio 智能爬取器让你用自然语言一键生成爬虫，无需写代码；Unlocker 网站解锁器自动绕过反爬虫机制，轻松采集 Amazon、Google、LinkedIn、TikTok 等复杂网站数据。内置 350+ 现成 API 集成，覆盖电商、社交、搜索、地图等全品类数据源，直接

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../06-rag-veri/GOREVLER.md#raf): Karantina: platformları API'siz okur; platform şartları riski. Web verisi için 06.2

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 要登录才能用的功能：在小红书搜笔记、在 X 查账号动态、读职位详情等。
- 视频里的内容：B站和 YouTube 的字幕，以及 YouTube 视频、小宇宙播客的语音转文字。
- 中文平台：B站、小红书、V2EX、雪球，通用搜索覆盖很差。
- 干净的结构化数据：雪球行情、V2EX 帖子和回复、GitHub 仓库和 issue，拿到的是整理好的内容。
- 适用于哪些 Agent？ 一切 Agent 都能用。
- 会碰我的浏览器和账号吗？ 要登录的平台用 Agent Reach 自己的专用浏览器，在后台运行、不弹窗。第一次用某个网站时，会把你 Chrome 里这个网站的登录复制一份过去，原浏览器不变，不读密码库。复制过来的通常是主账号，建议换成小号，做法见下面的"安全性"。详见会话配置。
- 默认：装好就能用；不想要也可以去掉，以后更新不会再加回来。
- 可选：说一句"帮我加上 XX"就开启，需要的软件会自动装好。
- 实验：能用，但平台反爬更严，可能随时失效。
- 允许它执行命令：如果 Agent 说自己不能运行命令，去它的设置里打开"允许执行命令"。
- 装 uv：uv 是一个安装命令行程序的小工具，不需要管理员密码。电脑上没有的话 Agent 会先装它，会跟你说一声。
- 要不要加可选渠道：装完后 Agent 会告诉你哪些已经能用（B站、V2EX、GitHub、YouTube、网页），以及还能加哪些。你选了再加，也可以以后随时说"帮我加上小红书"，一条命令就装好。
- 只读：只搜索和读取，不发帖、不评论、不点赞、不私信。
- 从不替你登录，也不要你的密码。 部分平台会复用你电脑上已有的登录（只复制这一个网站，原浏览器不变）；确实需要重新登录时才打开专用窗口，由你本人完成。
- 专用浏览器只对你这台电脑开放，别的电脑连不上它。
- 建议用小号登录。 复用过来的通常是主账号，而平台可能限制自动访问的账号。想换成小号，跟 Agent 说一声就行。
- Key 不要发在聊天里：在你自己的终端里运行 agent-reach configure groq-key 填写。
- 有新需求或者大家提了想要的渠道，我会陆续加上
- 每个渠道我会尽量保证能用、好用、免费
- 平台改了反爬或者 API 变了，我会想办法解决

## README başlıkları (içerik haritası)

- 👁️ Agent Reach
  - ❤️赞助商
  - 为什么需要 Agent Reach？
    - ✅ 在你用之前，你可能想知道
  - 支持的平台
  - 快速上手
  - 装好之后怎么管
  - 设计理念
    - 🔌 每个平台 = 首选 + 备选的有序工具列表
  - 安全性
    - 🗑️ 卸载
  - ⭐ 为什么值得 Star
  - 联系
  - 业务合作 / 交流群
  - 防骗提醒
  - 友情链接

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/06-rag-veri/Panniantong__Agent-Reach/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile Panniantong/Agent-Reach`

> **Uyarı:** Platformları API'siz okuma: platform şartları. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
