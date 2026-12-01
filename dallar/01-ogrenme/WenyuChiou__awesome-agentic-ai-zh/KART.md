# WenyuChiou/awesome-agentic-ai-zh

> A trilingual (繁中 / English / 简中) learning roadmap for agentic AI: from LLM basics to multi-agent systems, with 240+ curated resources and hands-on examples. 中文 AI agent 學習地圖。

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/WenyuChiou/awesome-agentic-ai-zh |
| Dal | [01-ogrenme](../README.md) |
| Tür | Derleme liste |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `762707d64eedc55e6f250d8e3624d189f7245eb1` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 8.886 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 240.1 MB |
| Son push | 2026-11-25 |
| Konular | agentic-ai, agentic-workflows, ai-agent, ai-agents, awesome-list, chinese-llm, claude-code, claude-skills, cli, learning-roadmap, llm, llm-agents, mcp, model-context-protocol, multi-agent-systems, prompt-engineering, rag, trilingual, tutorial |
| Kopya | 593 dosya, 14.7 MB; 59 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

AI Agent（AI 代理人）是「能為了人的目標，自己判斷下一步並採取行動的 AI 系統」。人給它目標後，它會看目前情況、選擇下一步，必要時使用工具，再依結果繼續、修正、停止，或把控制權交還給人。它可以自動替人完成工作，但只能在人給的規則與權限內行動。只回答一次的聊天機器人，或每一步都固定寫好的腳本，不一定是 Agent。這個 repo 不要求你一開始就懂

## Hangi işte kullanılır?

- [01.1 · Yeni bir YZ konusunu öğrenmek](../../01-ogrenme/GOREVLER.md#k01-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 先懂基礎：LLM（Large Language Model，能讀寫語言的模型）、Prompt、API（Application Programming Interface，讓程式呼叫服務的介面） 與 Token 是什麼。
- 再做出東西：讓模型呼叫工具、跑 Agent Loop、讀文件與記住事情。
- 最後做得可靠：加入權限、Eval、人工批准、觀測與失敗復原。
- 完全沒寫過程式：從 Stage 0：基礎準備開始；API 或 CLI Agent 不熟時，搭配零基礎設定指南。
- 已經會 Python、Git 與 API：從 Stage 1：LLM 基礎開始。
- 還不確定要走哪條路：先看下面的 Track A／Track B 選擇表。
- Track A：約 8–10 週。重點是使用現成 CLI Agent 完成工作。
- Track B：主幹約 16–22 週；每週投入 5–8 小時時，通常需要 5–7 個月。
- Stage 5 是工具與規則 Hub：Track A 看怎麼用，Track B 看怎麼組合。
- Stage 8 是操作介面 Hub：Track A 看怎麼委派，Track B 看怎麼接進自己的 Agent。
- 一次只走一個 Stage：先回答這一章的核心問題。
- 核心詞與必讀先看：它們會直接用在後面的練習。
- 直接複製第一個指令：先跑不連網的測試，不必抄一份空白檔案。
- 一次只改一件事：改完立刻再跑測試，才知道是哪個改動造成結果。
- 做到完成條件再往下走：看懂不等於做得到。
- 內容錯誤、失效連結或過時資訊：請開 Issue。
- 想補一個專案或學習資源：請附上「它教哪個 Stage 的什麼」。
- 準備送 PR：先看 CONTRIBUTING.md 與寫作規範。
- 最近更新內容：查看 CHANGELOG.md。
- Datawhale Hello-Agents — 適合需要完整章節與深度實作的讀者。

## README başlıkları (içerik haritası)

- awesome-agentic-ai-zh
  - 🎯 這份地圖幫你做什麼？
  - 🚀 現在就開始
  - 從 Stage 0 到 Stage 8，另有 Stage 7.5 閱讀站
    - 共用基礎：Stage 0–2
    - Track A：使用 CLI Agent 把工作做完
    - Track B：從零打造 Agent
    - 依你的身分繼續走
  - 💡 怎麼學才不容易卡住？
  - 📚 先收藏的學習入口
  - 🤝 一起改進這張地圖
  - 🙏 重要啟發與相關專案
  - ☕ 支持與聯絡
  - ⭐ Star 歷史

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/WenyuChiou__awesome-agentic-ai-zh/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile WenyuChiou/awesome-agentic-ai-zh`
