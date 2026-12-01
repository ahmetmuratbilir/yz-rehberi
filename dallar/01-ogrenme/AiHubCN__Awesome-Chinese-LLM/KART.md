# AiHubCN/Awesome-Chinese-LLM

> 整理开源的中文大语言模型，以规模较小、可私有化部署、训练成本较低的模型为主，包括底座模型，垂直领域微调及应用，数据集与教程等。

**Durum: Dikkatli** · lisans dosyası yok: kopyalama ve kullanma izni belirsiz · son güncelleme 2026-05-10 · lisans yok · [seçim kuralı](../../../00-dusunce-sistemi/guven-ve-risk.md#durum)

| Alan | Değer |
|---|---|
| Bağlantı | https://github.com/AiHubCN/Awesome-Chinese-LLM |
| Dal | [01-ogrenme](../README.md) |
| Tür | Derleme liste |
| Halka | C · Raf (okunur, kurulmaz) |
| Katman | — |
| Çekirdek | — |
| Risk | Lisans dosyası yok: kopyalama izni belirsiz |
| Arşiv biçimi | Yalnızca bağlantı (dosya kopyalanmadı) |
| Sabit sürüm | `6cb710841de730538de6651e8a240076537daed8` (2026-11-26) |
| Lisans | Yok (tüm hakları saklı sayılır) |
| Yıldız | 22.781 (26 Kasım 2026) |
| Dil | — |
| Upstream boyutu | 11.3 MB |
| Son push | 2026-05-10 |
| Konular | awesome-lists, chatglm, chinese, llama, llm, nlp |

## Değerlendirmemiz

Henüz sınanmadı. Aşağıdakiler deponun kendi README beyanıdır [Doğrulanamadı]; kullanmadan önce lisansı ve son commit tarihini kontrol et.

## Ne yapar? (README girişi)

自ChatGPT为代表的大语言模型（Large Language Model, LLM）出现以后，由于其惊人的类通用人工智能（AGI）的能力，掀起了新一轮自然语言处理领域的研究和应用的浪潮。尤其是以ChatGLM、LLaMA等平民玩家都能跑起来的较小规模的LLM开源之后，业界涌现了非常多基于LLM的二次微调或应用的案例。本项目旨在收集和梳理中文LLM相关的开

## Hangi işte kullanılır?

- [01.3 · Yeni araç ve teknikleri taramak](../../01-ogrenme/GOREVLER.md#k01-3) (alternatif)

## README'deki ilk maddeler (özellik bölümü bulunamadı)

- 地址：https://github.com/THUDM/ChatGLM-6B
- 简介：中文领域效果最好的开源底座模型之一，针对中文问答和对话进行了优化。经过约 1T 标识符的中英双语训练，辅以监督微调、反馈自助、人类反馈强化学习等技术的加持
- 地址：https://github.com/THUDM/ChatGLM2-6B
- 简介：基于开源中英双语对话模型 ChatGLM-6B 的第二代版本，在保留了初代模型对话流畅、部署门槛较低等众多优秀特性的基础之上，引入了GLM 的混合目标函数，经过了 1.4T 中英标识符的预训练与人类偏好对齐训练；基座模型的上下文长度扩展到了 32K，并在对话阶段使用 8K 的上下文长度训练；基于 Multi-Query Attention 技术实现更高
- 地址：https://github.com/THUDM/ChatGLM3
- 简介：ChatGLM3-6B 是 ChatGLM3 系列中的开源模型，在保留了前两代模型对话流畅、部署门槛低等众多优秀特性的基础上，ChatGLM3-6B 引入了如下特性：更强大的基础模型： ChatGLM3-6B 的基础模型 ChatGLM3-6B-Base 采用了更多样的训练数据、更充分的训练步数和更合理的训练策略；更完整的功能支持： ChatGLM3-
- 地址：https://github.com/THUDM/GLM-4
- 简介：GLM-4-9B 是智谱 AI 推出的最新一代预训练模型 GLM-4 系列中的开源版本。 在语义、数学、推理、代码和知识等多方面的数据集测评中， GLM-4-9B 及其人类偏好对齐的版本 GLM-4-9B-Chat 均表现出超越 Llama-3-8B 的卓越性能。除了能进行多轮对话，GLM-4-9B-Chat 还具备网页浏览、代码执行、自定义工具调用（
- Qwen/Qwen1.5/Qwen2/Qwen2.5/Qwen-3
- 地址：https://github.com/QwenLM
- 简介：通义千问是阿里云研发的通义千问大模型系列。其中，Qwen-3是阿里云通义实验室推出的Qwen系列最新一代通用大模型的开源版本，涵盖了多种不同参数规模的模型，包括17亿（1.7B）、40亿（4B）、80亿（8B）、140亿（14B）、320亿（32B）、300亿（30B）和2350亿（235B）等版本。这些模型均包含基础模型Qwen和对话模型，适用于多种
- 地址：https://github.com/InternLM/InternLM-techreport
- 简介：商汤科技、上海AI实验室联合香港中文大学、复旦大学和上海交通大学发布千亿级参数大语言模型“书生·浦语”（InternLM）。据悉，“书生·浦语”具有1040亿参数，基于“包含1.6万亿token的多语种高质量数据集”训练而成。
- 地址：https://github.com/InternLM/InternLM
- 简介：商汤科技、上海AI实验室联合香港中文大学、复旦大学和上海交通大学发布千亿级参数大语言模型“书生·浦语”（InternLM2）。InternLM2 在数理、代码、对话、创作等各方面能力都获得了长足进步，综合性能达到开源模型的领先水平。InternLM2 包含两种模型规格：7B 和 20B。7B 为轻量级的研究和应用提供了一个轻便但性能不俗的模型，20B 
- 地址：https://github.com/deepseek-ai/DeepSeek-V2
- 简介：DeepSeek-V2：强大、经济、高效的专家混合语言模型
- 地址：https://github.com/baichuan-inc/Baichuan-7B
- 简介：由百川智能开发的一个开源可商用的大规模预训练语言模型。基于Transformer结构，在大约1.2万亿tokens上训练的70亿参数模型，支持中英双语，上下文窗口长度为4096。在标准的中文和英文权威benchmark（C-EVAL/MMLU）上均取得同尺寸最好的效果。
- 地址：https://github.com/baichuan-inc/baichuan-13B

## README başlıkları (içerik haritası)

- Awesome Chinese LLM
    - 1. 模型
      - 1.1 文本LLM模型
      - 1.2 多模态LLM模型
    - 2. 应用
      - 2.1 垂直领域微调
      - 2.2 LangChain应用
      - 2.3 其他应用
    - 3. 数据集
      - 预训练数据集
      - SFT数据集
      - 偏好数据集
    - 4. LLM训练微调框架
    - 5. LLM推理部署框架
    - 6. LLM评测
    - 7. LLM教程
      - LLM基础知识
      - 提示工程教程
      - LLM应用教程
      - LLM实战教程
    - 8. 相关仓库

## Nasıl kullanılır?

- Bu repodan dosya kopyalanmadı. Gerekirse kodu kendi sorumluluğunla aşağıdaki komutla çek.
- Kodun tamamını sabit sürümle çekmek (repo kökünden):

```powershell
git submodule update --init --checkout --depth 1 -- dallar/01-ogrenme/AiHubCN__Awesome-Chinese-LLM/kaynak
```

- Güncel sürüme geçirmek: `.\araclar\guncelle.ps1 -Yenile AiHubCN/Awesome-Chinese-LLM`

> **Uyarı:** Lisans dosyası yok: kopyalama izni belirsiz. Yalnızca izinli, ayrı bir ortamda ve şartları okuyarak kullan.
