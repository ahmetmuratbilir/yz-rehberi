# 08 · Tasarım ve medya

> **Görev kartları:** [GOREVLER.md](GOREVLER.md). Bu daldaki işler adım adım ve görev dağılımıyla anlatılır.

**Ne zaman bu dal?** Şu işlerde bu dala gelirsin:
- arayüz tasarımı
- görsel, video ya da ses üretimi
- görüntü anlama (computer vision)
- çok kipli (multimodal) modeller

## Arayüz

| İhtiyaç | Önerilen (★) | Alternatifler |
|---|---|---|
| Bileşen kütüphanesi | shadcn-ui/ui | — |
| Claude Code tasarım skill'i | Nutlope/hallmark, pbakaus/impeccable | nextlevelbuilder/ui-ux-pro-max-skill, Leonxlnx/taste-skill. **En fazla iki tane.** Kuralları çatışabilir |

## Görsel üretimi

| İhtiyaç | Önerilen (★) | Alternatifler |
|---|---|---|
| En esnek, düğüm tabanlı iş akışı | Comfy-Org/ComfyUI | AUTOMATIC1111/stable-diffusion-webui (klasik), invoke-ai/InvokeAI (profesyonel arayüz) |
| Kolay kurulum | LykosAI/StabilityMatrix (paket yöneticisi) | divamgupta/diffusionbee (Mac), camenduru/stable-diffusion-webui-colab |
| Kodla üretim | huggingface/diffusers | — |
| Çizim programında | Acly/krita-ai-diffusion | Sanster/IOPaint (nesne silme, rötuş) |
| Kontrol: poz, kenar, stil | lllyasviel/ControlNet, cloneofsimo/lora, rinongal/textual_inversion | Makale kodları |
| Temel modeller | CompVis/stable-diffusion, Stability-AI/generative-models | — |
| 3B | ahujasid/mcp-for-blender | — |
| Keşif | freestylefly/awesome-gpt-image-2, hua1995116/awesome-ai-painting, Baiyuetribe/paper2gui | — |

## Video ve ses

| İhtiyaç | Önerilen | Not |
|---|---|---|
| Konudan kısa video | harry0703/MoneyPrinterTurbo | Stok görsel ve müzik lisanslarını kontrol et |
| Ajanlı video üretim hattı | OpenMontageInc/OpenMontage | — |
| Konuşmayı metne çevirme | openai/whisper (★) | Türkçe destekler; kalite model boyutuna göre değişir [Genel Bilgi] |
| Metinden ses | QwenAudio/CosyVoice | — |
| Sesli ajan platformu | dograh-hq/dograh | — |
| **Karantina** | CorentinJ/Real-Time-Voice-Cloning, hypit-ai/hypit, Anil-matcha/Open-Generative-AI | Ses klonlama, viral video kopyalama, "sansürsüz" üretim. Rıza ve telif |

## Görme ve çok kipli modeller

- **Klasik görme:** opencv/opencv. Nesne tespiti için ultralytics/ultralytics (YOLO). Ultralytics AGPL-3.0 lisanslıdır; kapalı kaynak ticari üründe ticari lisans gerekebilir.
- **Görüntü-metin:** openai/CLIP ve mlfoundations/open_clip. Görsel soru-cevap için haotian-liu/LLaVA ve deepseek-ai/Janus.
- **Diğer:**
  - rerun-io/rerun: çok kipli veri görselleştirme.
  - ruvnet/RuView: Wi-Fi sinyaliyle algılama. Deneysel ve gizlilik açısından hassas.

## Kurallar

- **Model lisansı kod lisansından ayrıdır.** Ağırlıklar çoğunlukla OpenRAIL ya da benzeri lisansla gelir; kullanım kısıtları içerebilir.
- **Gerçek kişinin yüzü ve sesi** için açık rıza al. Üretilen içerikte köken bilgisi (C2PA) eklemeyi düşün ([10](../10-guvenlik-degerlendirme/README.md)).

## Kaynaklar

- Rombach, R. ve ark. (2022). High-Resolution Image Synthesis with Latent Diffusion Models. *CVPR*.
- Zhang, L., Rao, A. ve Agrawala, M. (2023). Adding Conditional Control to Text-to-Image Diffusion Models (ControlNet). *ICCV*.
- Gal, R. ve ark. (2023). An Image is Worth One Word (Textual Inversion). *ICLR*.
- Radford, A. ve ark. (2021). CLIP. *ICML*. · Radford, A. ve ark. (2023). Whisper. *ICML*.
- Liu, H. ve ark. (2023). Visual Instruction Tuning (LLaVA). *NeurIPS*.

## Repolar

<!-- REPOLAR:BAS -->

| | Repo | Durum | Tür | Halka | Arşiv | Lisans | Yıldız | Ne işe yarar? |
|---|---|---|---|---|---|---|---|---|
| ★ | [Comfy-Org/ComfyUI](./Comfy-Org__ComfyUI/KART.md) | Önerilir | platform | B | tam | GPL-3.0 | 148.619 | The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest l |
| ★ | [pbakaus/impeccable](./pbakaus__impeccable/KART.md) | Önerilir | skill | B | belge | Apache-2.0 | 116.898 | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, cat |
| ★ | [openai/whisper](./openai__whisper/KART.md) | Önerilir | makale | C | tam | MIT | 113.538 | Robust Speech Recognition via Large-Scale Weak Supervision |
| ★ | [Nutlope/hallmark](./Nutlope__hallmark/KART.md) | Önerilir | skill | B | belge | MIT | 61.101 | Anti-AI-slop design skill for Claude Code, Cursor, and Codex. |
| ★ | [huggingface/diffusers](./huggingface__diffusers/KART.md) | Önerilir | kutuphane | B | belge | Apache-2.0 | 34.976 | 🤗 Diffusers: State-of-the-art diffusion models for image, video, and audio generation in PyTorch. |
|  | [AUTOMATIC1111/stable-diffusion-webui](./AUTOMATIC1111__stable-diffusion-webui/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 165.390 | Stable Diffusion web UI |
|  | [nextlevelbuilder/ui-ux-pro-max-skill](./nextlevelbuilder__ui-ux-pro-max-skill/KART.md) | Dikkatli | skill | B | tam | MIT | 154.213 | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. |
|  | [harry0703/MoneyPrinterTurbo](./harry0703__MoneyPrinterTurbo/KART.md) | Kullanılabilir | platform | B | tam | MIT | 145.709 | 利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频。Generate HD short videos from a topic or keyword with an automated AI workf |
|  | [shadcn-ui/ui](./shadcn-ui__ui/KART.md) | Kullanılabilir | kutuphane | B | belge | MIT | 129.094 | Composable, accessible components with thoughtful defaults. Build your own component library with code you can |
|  | [Leonxlnx/taste-skill](./Leonxlnx__taste-skill/KART.md) | Dikkatli | skill | B | belge | MIT | 121.567 | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of gen |
|  | [ruvnet/RuView](./ruvnet__RuView/KART.md) | Kullanılabilir | platform | B | belge | MIT | 105.196 | π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence |
|  | [opencv/opencv](./opencv__opencv/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 91.733 | Open Source Computer Vision Library |
|  | [OpenMontageInc/OpenMontage](./OpenMontageInc__OpenMontage/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 83.344 | World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent sk |
|  | [CompVis/stable-diffusion](./CompVis__stable-diffusion/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 73.610 | A latent text-to-image diffusion model |
|  | [ultralytics/ultralytics](./ultralytics__ultralytics/KART.md) | Kullanılabilir | kutuphane | B | tam | AGPL-3.0 | 63.751 | Ultralytics YOLO27, YOLO26, YOLO11, YOLOv8 — object detection, instance segmentation, semantic segmentation, i |
| ⚠ | [CorentinJ/Real-Time-Voice-Cloning](./CorentinJ__Real-Time-Voice-Cloning/KART.md) | Karantina | makale | C | submodul | NOASSERTION | 60.253 | Clone a voice in 5 seconds to generate arbitrary speech in real-time |
| ⚠ | [Anil-matcha/Open-Generative-AI](./Anil-matcha__Open-Generative-AI/KART.md) | Karantina | platform | C | submodul | MIT | 36.309 | Uncensored AI Image & Video Generator — Free AI image & video generation studio with 800+ models (Flux, Midjou |
|  | [freestylefly/awesome-gpt-image-2](./freestylefly__awesome-gpt-image-2/KART.md) | Kullanılabilir | liste | C | belge | MIT | 36.136 | Prompt as Code / GPT Image 2 / 2.5 提示词与案例库，530+ 个案例、20+ 套工业级模板与可复用 Skills，新增 2.5 同提示词对比专区，附完整提示词与生成记录，持续更新。 |
|  | [ahujasid/mcp-for-blender](./ahujasid__mcp-for-blender/KART.md) | Kullanılabilir | skill | B | tam | MIT | 35.797 | Community plugin to control Blender 3D with any LLM of your choice. Not affiliated with the official Blender F |
|  | [openai/CLIP](./openai__CLIP/KART.md) | Kullanılabilir | makale | C | tam | MIT | 34.660 | CLIP (Contrastive Language-Image Pretraining),  Predict the most relevant text snippet given an image |
|  | [lllyasviel/ControlNet](./lllyasviel__ControlNet/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 34.160 | Let us control diffusion models! |
| ⚠ | [hypit-ai/hypit](./hypit-ai__hypit/KART.md) | Karantina | platform | C | submodul | NOASSERTION | 31.513 | Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-r |
|  | [invoke-ai/InvokeAI](./invoke-ai__InvokeAI/KART.md) | Kullanılabilir | platform | B | belge | Apache-2.0 | 29.161 | Invoke is a leading creative engine that uses image and video generation models to empower professionals, arti |
|  | [Stability-AI/generative-models](./Stability-AI__generative-models/KART.md) | Kullanılabilir | makale | C | tam | MIT | 27.345 | Generative Models by Stability AI |
|  | [haotian-liu/LLaVA](./haotian-liu__LLaVA/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 25.091 | [NeurIPS'23 Oral] Visual Instruction Tuning (LLaVA) built towards GPT-4V level capabilities and beyond. |
|  | [QwenAudio/CosyVoice](./QwenAudio__CosyVoice/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 24.507 | Multi-lingual large voice generation model, providing inference, training and deployment full-stack ability. |
|  | [Sanster/IOPaint](./Sanster__IOPaint/KART.md) | Eskimiş | platform | B | tam | Apache-2.0 | 23.282 | Image inpainting tool powered by SOTA AI Model. Remove any unwanted object, defect, people from your pictures  |
|  | [deepseek-ai/Janus](./deepseek-ai__Janus/KART.md) | Kullanılabilir | makale | C | tam | MIT | 17.778 | Janus-Series: Unified Multimodal Understanding and Generation Models |
|  | [camenduru/stable-diffusion-webui-colab](./camenduru__stable-diffusion-webui-colab/KART.md) | Kullanılabilir | kurs | C | tam | Unlicense | 15.880 | stable diffusion webui colab |
|  | [mlfoundations/open_clip](./mlfoundations__open_clip/KART.md) | Kullanılabilir | makale | C | tam | NOASSERTION | 14.288 | An open source implementation of CLIP. |
|  | [divamgupta/diffusionbee-stable-diffusion-ui](./divamgupta__diffusionbee-stable-diffusion-ui/KART.md) | Eskimiş | platform | B | tam | AGPL-3.0 | 13.594 | Diffusion Bee is the easiest way to run Stable Diffusion locally on your M1 Mac. Comes with a one-click instal |
|  | [rerun-io/rerun](./rerun-io__rerun/KART.md) | Kullanılabilir | kutuphane | B | belge | Apache-2.0 | 11.867 | Visualize, query, and stream to train on multimodal robotics data. |
| ⚠ | [hua1995116/awesome-ai-painting](./hua1995116__awesome-ai-painting/KART.md) | Eskimiş | liste | C | submodul | yok | 11.769 | AI绘画资料合集（包含国内外可使用平台、使用教程、参数教程、部署教程、业界新闻等等） Stable diffusion、AnimateDiff、Stable Cascade 、Stable SDXL Turbo |
|  | [Acly/krita-ai-diffusion](./Acly__krita-ai-diffusion/KART.md) | Kullanılabilir | platform | B | tam | GPL-3.0 | 10.953 | Streamlined interface for generating images with AI in Krita. Inpaint and outpaint with optional text prompt,  |
|  | [Baiyuetribe/paper2gui](./Baiyuetribe__paper2gui/KART.md) | Eskimiş | liste | C | tam | MIT | 10.692 | Convert AI papers to GUI，Make it easy and convenient for everyone to use artificial intelligence technology。让每 |
|  | [LykosAI/StabilityMatrix](./LykosAI__StabilityMatrix/KART.md) | Kullanılabilir | platform | B | tam | AGPL-3.0 | 9.080 | Multi-Platform Package Manager for Stable Diffusion |
|  | [cloneofsimo/lora](./cloneofsimo__lora/KART.md) | Kullanılabilir | makale | C | tam | Apache-2.0 | 7.555 | Using Low-rank adaptation to quickly fine-tune diffusion models. |
|  | [dograh-hq/dograh](./dograh-hq__dograh/KART.md) | Kullanılabilir | platform | B | belge | BSD-2-Clause | 6.271 | Open source voice AI platform. Self-hosted alternative to Vapi and Retell. On Prem, BYOK across  Speech to Spe |
|  | [roboflow/trackers](./roboflow__trackers/KART.md) | Kullanılabilir | kutuphane | B | tam | Apache-2.0 | 4.043 | Trackers gives you clean, modular re-implementations of leading multi-object tracking algorithms released unde |
|  | [rinongal/textual_inversion](./rinongal__textual_inversion/KART.md) | Kullanılabilir | makale | C | tam | MIT | 3.054 |  |

<!-- REPOLAR:SON -->
