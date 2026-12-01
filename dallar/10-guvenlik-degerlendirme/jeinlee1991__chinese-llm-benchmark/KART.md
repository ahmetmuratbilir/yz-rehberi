# jeinlee1991/chinese-llm-benchmark

> 非线智能 NoneLinear - ReLE评测：中文AI大模型能力评测（持续更新）：目前已囊括374个大模型，覆盖chatgpt、gpt-5.4、谷歌gemini-3.1-pro、Claude-4.6、文心ERNIE-X1.1、ERNIE-5.0、qwen3.6-max、qwen3.6-plus、百川、讯飞星火、商汤senseChat等商用模型， 以及step3.5-flash、kimi-k2.6、ernie4.5、MiniMax-M2.7、deepseek-v4、Qwen3.6、llama4、智谱GLM-5.1、MiMo-V2、LongCat、gemma4、mistral等开源大模型。不仅提供排行榜，也提供规模超200万的大模型缺陷库！方便广大社区研究分析、改进大模型。

**Durum: Dikkatli** · lisans dosyası yok: kopyalama ve kullanma izni belirsiz · son güncelleme 2026-11-20 · lisans yok · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/jeinlee1991/chinese-llm-benchmark |
| Dal | [10-guvenlik-degerlendirme](../README.md) |
| Tür | Ölçüt, veri ya da standart |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | Lisans dosyası yok: kopyalama izni belirsiz |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `d192ad4439dc009e4351353285710939a9148b3a` (2026-11-26) |
| Lisans | Yok (tüm hakları saklı sayılır) |
| Yıldız | 6.529 (26 Kasım 2026) |
| Dil | — |
| Upstream boyutu | 62641.3 MB |
| Son push | 2026-11-20 |
| Konular | agentic-ai, artificial-intelligence, llm-agent, llm-evaluation |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

以及hy4、step3.7-flash、kimi-k3.1、ernie4.5、MiniMax-M3、deepseek-v4、Qwen4、llama4、智谱GLM-5.3、mimo-v2.6、LongCat、gemma4、mistral等开源大模型。

## Hangi işte kullanılır?

- [05.1 · Hangi modeli ya da servisi kullanacağına karar vermek](../../05-llm-altyapi/GOREVLER.md#k05-1) (alternatif)
- [10.2 · LLM uygulaması için test seti kurmak](../../10-guvenlik-degerlendirme/GOREVLER.md#k10-2) (alternatif)

## Özellikler (README'den otomatik)

- ReLE （Really Reliable Live Evaluation for LLM），原名CLiB
- 目前已囊括422个大模型，覆盖chatgpt、gpt-6.2、谷歌gemini-4、Claude-5.5、grok-4.7、文心ERNIE-X1.1、ERNIE-5.1、qwen3.8-max、step-5、商汤senseChat等商用模型，
- 支持多维度能力评测，包括教育、医疗与心理健康、金融、法律与行政公务、推理与数学计算、语言与指令遵从、agent与工具调用等7个领域，以及细分的~300个维度（比如牙科、高中语文…）。详见我们的技术报告ReLE: A Scalable System and Structured Benchmark for Diagnosing Capability Aniso
- 不仅提供排行榜，也提供规模超200万的大模型缺陷库！方便广大社区研究分析、改进大模型。
- 为您的私有大模型提供免费评测服务，联系我们(非线智能 ReLE benchmark团队)：加微信

## README başlıkları (içerik haritası)

- 非线智能 NoneLinear - ReLE评测：中文AI大模型能力评测（持续更新）
- 最近评测更新
- GitHub热门大模型评测项目
- 大模型基本信息
- 🚀 大模型统一网关
- 💥模型选型：目标降本90%
- 📊 排行榜
  - 0、多模态排行榜
    - 0.1 多模态理解排行榜
    - 0.2 图片生成排行榜
  - 1、综合能力排行榜
      - 1.1 推理模型排行榜
      - 1.2 商用大模型排行榜（含开源模型的付费API）
      - 1.3 开源大模型排行榜
  - 2、教育排行榜
    - 2.1 小学学科
    - 2.2 初中学科
    - 2.3 中考TODO
    - 2.4 高中学科
    - 2.5 高考
    - 2.6 高等教育TODO
    - 2.7 考研TODO
    - 2.8 教师资格TODO
  - 3、医疗与心理健康排行榜
    - 3.1 医师
    - 3.2 护理
    - 3.3 药师
    - 3.4 医技
    - 3.5 医学基础知识
    - 3.6 医学考研
    - 3.7 心理健康
  - 4、金融排行榜
    - 4.1 财务
    - 4.2 银行
    - 4.3 保险
    - 4.4 证券
    - 4.5 其他金融资格考试
    - 4.6 金融基础知识
    - 4.7 金融应用
  - 5、法律与行政公务排行榜
    - 5.1 律师资格考试
      - （1）JEC-QA-KD
      - （2）JEC-QA-CA
      - （3）法律综合
    - 5.2 公务员考试

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/10-guvenlik-degerlendirme/jeinlee1991__chinese-llm-benchmark/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile jeinlee1991/chinese-llm-benchmark`

> **Uyarı:** Lisans dosyası yok: kopyalama izni belirsiz. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
