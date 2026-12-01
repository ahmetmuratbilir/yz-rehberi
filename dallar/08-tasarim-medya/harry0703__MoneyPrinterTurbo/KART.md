# harry0703/MoneyPrinterTurbo

> 利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频。Generate HD short videos from a topic or keyword with an automated AI workflow.

**Durum: Kullanılabilir** · sınanmadı; README beyanına dayanıyor · son güncelleme 2026-11-25 · lisans MIT · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/harry0703/MoneyPrinterTurbo |
| Dal | [08-tasarim-medya](../README.md) |
| Tür | Uygulama ya da platform |
| Halka | B · Projeye kurulur |
| Katman | — |
| Çekirdek | — |
| Risk | — |
| Arşiv biçimi | Kod kopyası (`kod/`) |
| Sabit sürüm | `2dc10e850d78c61264a64ea180def2b7f1f334d8` (2026-11-26) |
| Lisans | MIT |
| Yıldız | 145.709 (26 Kasım 2026) |
| Dil | Python |
| Upstream boyutu | 529.6 MB |
| Son push | 2026-11-25 |
| Konular | ai-video-generator, content-creation, ffmpeg, instagram-reels, llm, python, short-video, subtitles, text-to-speech, tiktok, video-automation, video-workflow, workflow-automation, youtube-shorts |
| Kopya | 503 dosya, 8.7 MB; 33 dosya 1 MB üstü olduğu için atlandı (görsel, veri ya da model dosyaları) |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

只需提供视频主题或关键词，即可自动生成视频脚本、匹配素材、生成字幕和背景音乐，并合成高清短视频。

## Hangi işte kullanılır?

- [08.4 · Kısa video üretmek](../../08-tasarim-medya/GOREVLER.md#k08-4)

## Hızlı kullanım (README'den otomatik)

> [Doğrulanamadı] Bu komutlar `kod/` içindeki README'den otomatik alındı ve sınanmadı. Çalıştırmadan önce oku; mümkünse ayrı bir klasörde ya da sanal ortamda dene.

**使用 AI Agent 生成视频**

```text
使用这个 Skill：https://raw.githubusercontent.com/harry0703/MoneyPrinterTurbo/main/docs/skill/SKILL.md
帮我生成一个主题为“人工智能如何改变普通人的日常生活”的视频。
```

**通过 pip 安装官方包**

```shell
python3 -m venv .venv
source .venv/bin/activate
```

**通过 pip 安装官方包**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Özellikler (README'den otomatik)

- [x] 提供 AI Agent、WebUI、API 和 CLI 四种使用方式，既能快速上手，也能接入自动化流程
- [x] 从主题自动完成脚本、配音、素材、字幕、配乐和剪辑，也支持在每个环节使用自定义内容
- [x] 支持 批量生成多条成片、任务历史记录，以及生成设置与 API Key 的导入、导出和恢复
- [x] 显示脚本、配音、素材下载、片段处理和最终渲染等阶段的任务进度
- [x] 支持 AI 自动生成或改写 多语言视频脚本，也可以直接使用自定义脚本
- [x] 支持 Kimi / Moonshot AI、OpenAI、Anthropic Claude、Google Gemini、DeepSeek、阿里云通义千问、Microsoft Azure OpenAI、火山引擎方舟、xAI Grok、MiniMax、Muse Spark、讯飞星火 和 小米 MiMo 等主流模型服务
- [x] 兼容 APIXO AI、APINEBULA、Jalapeno Cloud、无限星河 AI（Infistar）、Fluxion AI、Cheaper Inference、Requesty、FutureInfra、Y-API、Opper、onomeo、EmpirioLabs AI、Runcrate、CloudGPU、cheapaimodel、胜算云、AP
- [x] 支持上传自己的 本地图片和视频，也可从 Pexels（免费）、Pixabay（免费） 和 Coverr 获取高清库存素材
- [x] 支持 秘塔 MiniMax H3 文生视频，可生成 768P/2K、4～15 秒的原始素材，并适配 9:16、16:9 和 1:1 三种画幅
- [x] 支持胜算云 LoomLoom AI 视频，在获取报价并确认费用后生成多段素材，沿用项目的配音、字幕和剪辑流程合成成片
- [x] 支持通过无限星河 AI（Infistar）和 Jalapeno Cloud 生成 AI 视频素材
- [x] 原生接入 火山引擎方舟 Seedance，可根据脚本片段生成连贯的视频画面
- [x] 支持 WaveSpeed AI 文生视频，可根据脚本关键词快速生成原创素材
- [x] 支持 OFox 多模型文生视频，一个 API Key 即可调用 Seedance、Wan 等模型
- [x] 通过异步 MuAPI 文生视频接口生成 3～12 秒 AI 视频素材，并支持配置 Endpoint、画幅、分辨率和轮询参数
- [x] 支持 useapi.net AI 视频和图片：使用你自己的 Google AI 订阅通过 Google Flow 或 Google Vids 生成 Veo 3.1、Gemini Omni Flash 视频（付费套餐可免费放大到 1080p，限 10 秒以内的片段），并生成 Nano Banana 图片，使用你自己的 Kling 账号生成 Kling 
- [x] 支持 OpenAI 兼容文生图，可连接云端服务、自定义图片网关或项目配套的本地 SDXL 图片服务；本地及生成图片均可选择静止或缓慢缩放效果
- [x] 支持 OpenAI - Codex 生图，复用 ChatGPT 登录并独立选择生图模型；需账号及所选模型具备生图权限
- [x] 支持调整片段时长、播放速度与转场，选择裁剪填满或留边适配，并按随机或顺序模式匹配素材
- [x] 可选接入 TwelveLabs，按视频主题重排素材搜索词
- [x] 支持自动配音、上传配音和无配音三种方式，并提供音色试听与完整配音预览
- [x] 集成 Edge TTS（免费、无需 API Key）、Azure Speech、SiliconFlow、Google Gemini、小米 MiMo、MiniMax、ElevenLabs、Chatterbox、Kokoro、Fish Audio 和 ModelBest VoxCPM 等配音服务
- [x] 支持 ModelBest VoxCPM 参考音频声音克隆；Edge TTS 支持用 [pause: 2s] 等标签控制口播停顿
- [x] 支持使用 TTS 时间戳或本地 Whisper 自动生成字幕，提供整句、逐词显示及弹簧弹出动画，并可调整字体、位置、颜色、大小、描边和背景样式
- [x] 支持随机配乐、预设歌曲试听和本地音乐上传，也可通过 Sonilo 或 ElevenLabs Video-to-Music 根据视频生成配乐，并独立控制音量
- [x] 支持竖屏 9:16（1080×1920）、横屏 16:9（1920×1080） 和方形 1:1（1080×1080）
- [x] 支持一键 跨平台发布，生成完成后可自动上传至 TikTok、Instagram 和 YouTube Shorts
- [x] 发布时可由 LLM 生成标题、文案和话题标签，并配置 YouTube 可见性与是否面向儿童
- [x] 提供独立 CLI 的本地视频项目，支持场景修改、版本比较和复用未变更的渲染产物

## README başlıkları (içerik haritası)

- MoneyPrinterTurbo 💸
    - 一站式 AI 短视频生成工具
  - 界面预览 🖥️
      - WebUI
      - API
  - 特别感谢 ❤️
  - 作者的另一个开源项目：MangoDisk ⭐
  - 功能特性 🎯
    - 创作入口与工作流
    - 脚本与模型服务
    - 视频与图片素材
    - 配音、字幕与配乐
    - 成片与发布
  - 作品展示 🎬
    - 竖屏 9:16
    - 横屏 16:9
  - 配置要求 📦
  - 快速开始 🚀
    - 推荐使用方式
    - 下载桌面版
    - 使用 AI Agent 生成视频
    - 在 Google Colab 中运行
  - 安装部署 📥
    - 通过 pip 安装官方包
    - 源码部署前提条件
      - ① 克隆代码
      - ② 首次配置
    - Docker 部署 🐳
      - ① 启动 Docker
      - ② 访问 WebUI
      - ③ 访问 API 文档
    - 手动部署 📦
      - ① 创建虚拟环境
      - ② 启动 WebUI 🌐
      - ③ 启动 API 服务 🚀
      - ④ 纯命令行方式（无浏览器）⌨️
  - 配音、字幕与配乐 🎙️
    - 语音合成
    - 字幕生成
    - 背景音乐
    - 字幕字体
  - 常见问题 🤔
  - 反馈建议 📢

## Nasıl kullanılır?

- Kodun sabitlenen sürümü bu klasörde: [`kod/`](kod/). Doğrudan okunabilir ya da kopyalanabilir.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/08-tasarim-medya/harry0703__MoneyPrinterTurbo/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile harry0703/MoneyPrinterTurbo`
