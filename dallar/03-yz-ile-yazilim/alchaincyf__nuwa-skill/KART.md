# alchaincyf/nuwa-skill

> 你想蒸馏的下一个员工，何必是同事。蒸馏任何人的思维方式——心智模型、决策启发式、表达DNA。Distill how anyone thinks.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-21 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/alchaincyf/nuwa-skill |
| Dal | [03-yz-ile-yazilim](../README.md) |
| Tür | Skill, eklenti ya da MCP |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `8944932e35597bbcaf52b807e506c3900d0557c1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 39.029 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 49.4 MB |
| Son push | 2026-11-21 |
| Konular | agent-skills, ai-agents, claude-code, claude-code-skills, claude-skills, codex, cursor, decision-making, deepseek-harness, dsh-plugin, gemini-cli, hermes-agent, huashu-skills, mental-models, nuwa-skill, openclaw, opencode, persona, prompt-engineering, skills |
| Kopya | 196 dosya, 4.2 MB; 9 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

基于开放的 Agent Skills 协议，可在 Claude Code、Codex、Cursor、OpenClaw、Hermes Agent、CodeBuddy、Workbuddy、Gemini CLI、OpenCode、DeepSeek Harness 等 50+ 兼容 runtime 中运行。

## Hangi işte kullanılır?

- Görev kartında yok, [rafta](../../03-yz-ile-yazilim/GOREVLER.md#raf): bir kişinin düşünme biçimini taklit eden skill; kişisel veri ve taklit riski taşıyan nadir bir iş

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**安装**

```text
帮我安装这个 skill：https://github.com/alchaincyf/nuwa-skill
```

**安装**

```bash
npx skills add alchaincyf/nuwa-skill
```

**方式二：手动安装**

```bash
git clone https://github.com/alchaincyf/nuwa-skill <上面对应的路径>
```

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 蒸馏不了直觉——框架能提取，灵感不能
- 捕捉不了突变——截止到调研时间的快照
- 公开表达 ≠ 真实想法——只能基于公开信息
- SKILL.md 是核心资产，不接受外部PR改动。发现方法论的bug或改进点→开issue讨论，被采纳的想法由维护者实现并在commit中致谢（先例见PR #59）
- 社区蒸馏的人物skill走 COMMUNITY.md 索引：放你自己的仓库（star归你），跑一遍保真度评分卡拿到B级以上，提一行PR即可收录

## README başlıkları (içerik haritası)

- 女娲.skill
  - 效果示例
  - 安装
    - 方式一：一行命令（推荐，跨 runtime）
    - 方式二：手动安装
    - DeepSeek Harness 插件
    - 方式三：作为参考资料使用
    - 使用
  - 女娲蒸馏了什么
    - 诚实边界
  - 已蒸馏人物
    - 人物Skill
    - 主题Skill
  - 达尔文.skill：让所有Skill持续进化
  - 工作原理
  - 仓库结构
  - 背后的故事
  - 关于作者
  - English

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/03-yz-ile-yazilim/alchaincyf__nuwa-skill/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile alchaincyf/nuwa-skill`
