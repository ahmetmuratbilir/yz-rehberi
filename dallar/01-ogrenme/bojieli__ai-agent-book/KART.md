# bojieli/ai-agent-book

> 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans Apache-2.0 · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/bojieli/ai-agent-book |
| Dal | [01-ogrenme](../README.md) |
| Tür | Kurs, kitap ya da cookbook |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Belge kopyası (`belgeler/`) + bağlantı |
| Sabit sürüm | `40f4ce5778e6cc93e3606c3079bf8cf13a0c4d04` (2026-11-26) |
| Lisans | Apache-2.0 |
| Yıldız | 59.941 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 792.9 MB |
| Son push | 2026-11-25 |
| Konular | agent, agent-memory, ai-agent, book, coding-agent, context-engineering, large-language-models, llm, mcp, multi-agent, multimodal, rag, reinforcement-learning |
| Kopya | 160 dosya, 2.0 MB; 1184 aday belgeden 2 MB sınırına sığanlar tutuldu |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

中文 ← 当前 · English · Español · Bahasa Indonesia · العربية · 繁體中文（台灣） · Русский · Tiếng Việt · தமிழ் · 日本語 · Türkçe · 한국어 · Magyar · עברית · Português (Brasil) · Монгол

## Hangi işte kullanılır?

- [01.1 · Yeni bir YZ konusunu öğrenmek](../../01-ogrenme/GOREVLER.md#k01-1) (alternatif)

## Hızlı kullanım

README'de kurulum ya da kullanım komutu bulunamadı. Aşağıdaki README başlıklarına bak.

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- EPUB：使用统一的构建脚本，详情请参阅 EPUB 构建说明
- 正文源码：book/introduction.md（引言）、book/chapter1.md ~ book/chapter10.md（第一至第十章）、book/afterword.md（后记）
- 编译：安装 pandoc、xelatex、ElegantBook 文档类与相关字体后，运行
- uv 安装方法见 官方文档；pip 仍受支持，但不会使用锁文件。
- 各实验现有的 requirements.txt 在迁移期间继续有效，适合只运行单个项目或需要特殊版本约束的情况。
- all 是不含本地训练栈的 CPU 友好组合，并不代表每个实验；uv sync 每次都会精确同步当前选择，使用特殊 extra 时请合并到同一条命令，例如 uv sync --locked --extra ch2 --extra vllm 或 uv sync --locked --extra ch7 --extra unsloth；pip 对应为 pytho
- 浏览器、CUDA、FFmpeg、Ollama、Playwright 浏览器及外部仓库等系统依赖，请继续参考各实验 README。第 8 章部分内置第三方组件需要 Python 3.12+。
- 书稿勘误、实验 bug、翻译问题：开 Issue，请注明章节、小节和原文句子。
- 阅读疑问、思考题讨论、经验分享、资料推荐：请使用 GitHub Discussions。

## README başlıkları (içerik haritası)

- 深入理解 AI Agent：设计原理与工程实践
  - 📖 电子书
  - 📑 内容速览（第 1–10 章）
  - 💻 运行配套实验
  - 🔑 API 密钥
  - ❓ 常见问题
  - 💎 赞助商
  - 📦 附录 · 外部仓库获取
    - 一键克隆脚本

## Nasıl kullanılır?

- Belgeleri bu klasörde: [`belgeler/`](belgeler/). Kodun tamamı büyük olduğu için kopyalanmadı.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/bojieli__ai-agent-book/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile bojieli/ai-agent-book`
