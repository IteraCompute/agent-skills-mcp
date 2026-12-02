# IteraCompute AI Agent Skills 与 MCP 安全精选库

🌐 [English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

由 [IteraCompute](https://github.com/IteraCompute) 每日维护的公开、经安全审计的高评分 **AI Agent Skills** 与 **MCP（Model Context Protocol）服务** 精选目录。所有人均可自由克隆、下载使用、提 Issue 推荐或提交 PR。

<!-- CATALOG:STATS:START -->
**实时收录统计**：`118` 个已审计 Skills · `2` 个已审计 MCP Servers · `24` 个已启用细分领域（共注册 `28` 个细分分类，支持按需自动扩类）
<!-- CATALOG:STATS:END -->

> **安全优先承诺**：每一个进入本仓库的 Skill 或 MCP，均在**锁定上游精确 Commit / 版本号**的前提下，先后通过确定性静态安全扫描（`scripts/security_preflight.py`）与逐文件 AI 安全审计，并由维护者人工审核合并。未经扫描与附带 `AUDIT.md` / `SOURCE.json` 的条目一律禁止入库。

**快速导航**：[Agent Skills 分类目录](#catalog-skills) · [MCP Servers 分类目录](#catalog-mcps) · [细粒度分类与自动同步](#taxonomy) · [使用方法](#how-to-use) · [参与贡献](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills（按细分领域分类）

对于采用宽松开源协议（`MIT`、`Apache-2.0`、`BSD`、`ISC` 等）的高质量 Skill，经逐文件审计后**直接完整收录**至 `skills/<slug>/`（保留上游 `LICENSE`、每文件 SHA-256 校验值与安全审计报告 `AUDIT.md`），下载文件夹即可放入本地 Agent 使用。

<!-- CATALOG:SKILLS:START -->
**细分领域导航（点击直达）：**

- [🏗️ 架构设计与方案规划 (`5`)](#skills-architecture-planning) — 需求拆解、头脑风暴、系统架构设计与实施计划制定。
- [🐛 调试排错与测试验证 (`5`)](#skills-debugging-testing) — 根因定位、测试驱动开发、不稳定测试排查与质量回归验证。
- [🔍 代码评审与重构优化 (`2`)](#skills-code-review-refactoring) — 代码审查、结构重构、性能剖析与可维护性提升。
- [🎨 前端开发与界面设计 (`10`)](#skills-frontend-ui-design) — Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。
- [🎬 视频创作与剪辑 (`14`)](#skills-video-creation) — AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。
- [🖼️ 图像生成与视觉素材 (`5`)](#skills-image-generation-design) — AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。
- [📝 文档办公与内容发布 (`7`)](#skills-document-writing-publishing) — PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。
- [📊 数据分析与图表可视化 (`2`)](#skills-data-analysis-visualization) — 表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。
- [🗄️ 数据库与云端存储 (`2`)](#skills-database-storage) — 关系型与非关系型数据库、向量检索库、对象存储与云盘管理。
- [☁️ 运维部署与云基础设施 (`8`)](#skills-devops-cloud-infra) — 容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。
- [🌿 代码托管与项目管理 (`2`)](#skills-git-project-management) — GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。
- [🤖 AI 模型与训练评测 (`13`)](#skills-ai-ml-model-ops) — 模型仓库、数据集管理、微调训练、评测基准与推理服务接入。
- [work 智能体工作流与编排 (`1`)](#skills-agent-workflow-orchestration) — 技能路由规范、多宿主工具映射以及智能体执行编排工作流。
- [🧩 Agent 技能编写与测试 (`1`)](#skills-agent-skill-authoring) — AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。
- [🎓 教学引导与学习资源 (`1`)](#skills-education-learning-guides) — 产品新手引导、交互式教程推荐、课程检索与学习资源导航。
- [🧐 批判性思考与事实验证 (`1`)](#skills-critical-thinking-verification) — 事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。
- [plug MCP 服务器开发 (`1`)](#skills-mcp-server-development) — 专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。
- [spar 提示词工程与评测优化 (`1`)](#skills-prompt-engineering-evals) — 面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。
- [smar 移动应用开发 (`19`)](#skills-mobile-app-development) — iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。
- [book 学术研究与论文 (`1`)](#skills-academic-research-papers) — 学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。
- [acti 监控与可观测性 (`1`)](#skills-monitoring-observability) — 应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。
- [cred 支付与电商交易 (`16`)](#skills-payment-ecommerce) — 支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。

<a id="skills-architecture-planning"></a>
#### 🏗️ 架构设计与方案规划 (5)

_需求拆解、头脑风暴、系统架构设计与实施计划制定。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [并行智能体任务分发](skills/dispatching-parallel-agents) | 指导将无共享状态和顺序依赖的多个独立任务拆分，并在隔离上下文中并发分派给多个子智能体执行与汇总。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/dispatching-parallel-agents` |
| [计划内联执行](skills/executing-plans) | 用于在当前会话中按任务顺序执行既定实现计划，结合 TDD 门禁、进度台账脚本与最终代码审查完成交付。 | `MIT` | 330,792 | `PASS_WITH_NOTES` (2026-12-02) | `skills/executing-plans` |
| [子智能体驱动开发](skills/subagent-driven-development) | 通过为每个任务派发独立实现子智能体、逐任务规范与质量审查门禁、有界修复循环及全分支终审来执行实现计划。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/subagent-driven-development` |
| [编写实现计划](skills/writing-plans) | 编写结构化、细粒度的实现计划，包含精确文件路径、接口签名、TDD 验证步骤、自检清单及执行交接流程。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-plans` |
| [Superpowers 方案构思与头脑风暴](skills/brainstorming) | 开发前的结构化需求澄清、多方案对比与设计文档确认工作流，附带可选本地可视化画板。 | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 调试排错与测试验证 (5)

_根因定位、测试驱动开发、不稳定测试排查与质量回归验证。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 会话诊断](skills/diagnosing-superpowers) | 基于本地会话记录进行循证排查，支持在人工确认后生成故障报告、检索 GitHub Issue 及导出脱敏诊断包。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/diagnosing-superpowers` |
| [测试驱动开发 (TDD)](skills/test-driven-development) | 严格执行红-绿-重构测试驱动开发流程，包括先写失败测试门禁、真实行为断言及代码变异检查。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/test-driven-development` |
| [完成前验证门禁](skills/verification-before-completion) | 要求在声明任务、测试、构建或缺陷修复完成前，必须重新运行验证命令并核对完整输出。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/verification-before-completion` |
| [Superpowers 系统化调试与根因定位](skills/systematic-debugging) | 四阶段根因排查方法论，覆盖调用链回溯、纵深校验、条件轮询与测试污染源二分定位。 | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
| [Playwright Web 应用测试工具包](skills/webapp-testing) | 使用 Playwright 对本地 Web 应用进行功能验证与 UI 调试，支持多服务生命周期管理、DOM 探测、截图与控制台日志捕获。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/webapp-testing` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 代码评审与重构优化 (2)

_代码审查、结构重构、性能剖析与可维护性提升。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [代码评审反馈处理](skills/receiving-code-review) | 规范如何技术性核验代码评审意见，强调先查证代码现状、遵循 YAGNI 并逐项验证修复，避免盲目迎合修改。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/receiving-code-review` |
| [发起代码评审](skills/requesting-code-review) | 在任务完成或合并前，使用标准化只读评审模板向子智能体分派精确 Git 变更范围与需求进行代码审查。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/requesting-code-review` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 前端开发与界面设计 (10)

_Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [前端视觉设计指南](skills/frontend-design) | 强调独特视觉方向、刻意排版与配色规划、克制动效以及简洁 UX 文案的前端界面设计规范。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/frontend-design` |
| [Theme Factory 主题配色与排版工厂](skills/theme-factory) | 提供 10 套精选配色与字体主题（或按需生成自定义主题），为幻灯片、文档及 HTML 网页产出应用一致的视觉风格。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/theme-factory` |
| [Web Artifacts 构建器（React + shadcn/ui）](skills/web-artifacts-builder) | 基于 React、TypeScript、Tailwind CSS 与 shadcn/ui 初始化多组件前端应用，并将其打包为单文件 HTML 产物。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/web-artifacts-builder` |
| [React 组合设计模式](skills/composition-patterns) | 面向可扩展 React 组件架构的组合模式指南，涵盖复合组件、Context 状态解耦与 React 19 API 变更。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/composition-patterns` |
| [Vercel React 最佳实践](skills/react-best-practices) | 包含 70 条规则的 React 与 Next.js 性能优化指南，涵盖消除请求瀑布、包体积优化、服务端渲染与重渲染优化。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-best-practices` |
| [React 视图过渡动画指南](skills/react-view-transitions) | 使用 React View Transition API（`<ViewTransition>`、`addTransitionType`、CSS 配方与 Next.js 集成）实现流畅过渡动画的指南。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/react-view-transitions` |
| [Web 界面设计规范评审](skills/web-design-guidelines) | 依据本地内置的 Vercel Web Interface Guidelines，审查 UI 代码在无障碍、焦点、表单、动效、性能与国际化方面的合规性。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/web-design-guidelines` |
| [Hugging Face Gradio 界面开发](skills/huggingface-gradio) | 使用 Interface、Blocks、ChatInterface、自定义 HTML 组件、工作流与 MCP 服务模式构建交互式 Python Web 界面与机器学习演示。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-gradio` |
| [Expo 设计系统](skills/expo-design-system) | 使用语义化令牌、排版规范、可复用组件约定及原生反模式审计来构建与维护 Expo 应用设计系统。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-design-system` |
| [Expo 原生界面](skills/expo-native-ui) | 遵循 Apple HIG 与 Material 3 规范，使用语义化颜色、SF Symbols、原生控件、媒体能力与视觉效果构建原生感 Expo 界面。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-native-ui` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-video-creation"></a>
#### 🎬 视频创作与剪辑 (14)

_AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Remotion 视频开发最佳实践](skills/remotion-best-practices) | Remotion 官方技能路由集合，涵盖 React 视频合成、Studio 实时预览、字幕生成、地图动效、多媒体处理及 SaaS 云渲染。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-best-practices` |
| [Remotion 字幕与转录](skills/remotion-captions) | 官方 Remotion 技能，用于通过 Whisper WebGPU 转录音频、导入 SRT 字幕以及在视频中展示和制作可编辑字幕动画。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-captions` |
| [Remotion 项目创建](skills/remotion-create) | 官方 Remotion 技能，用于使用 create-video 脚手架创建新视频项目、打开 Remotion Studio 预览并设计视频布局。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-create` |
| [Remotion 文档检索](skills/remotion-docs) | 官方 Remotion 技能，用于通过 Algolia 搜索最新 Remotion 文档并获取 Markdown 格式的 API 参考页面。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-docs` |
| [Remotion Elements 组件管理](skills/remotion-elements) | 官方 Remotion 技能，用于发现、注册组件库并将可复用的视频 Element 组件安装到 Remotion 合成中。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-elements` |
| [Remotion 交互式编辑规范](skills/remotion-interactivity) | 官方 Remotion 技能，用于使用 Interactive Schema、内联样式、关键帧及时间线结构编写可在 Remotion Studio 中编辑的代码。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-interactivity` |
| [Remotion 许可证指南](skills/remotion-license) | 官方 Remotion 技能，用于引导智能体查阅 Remotion 官方授权许可文档、常见问题、条款及定价页面。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-license` |
| [Remotion 地图动画](skills/remotion-maps) | 用于在 Remotion 视频中构建确定性 2D 与 3D 地图动画的指南及可复用组件，涵盖静态地图、Mapbox、MapLibre、MapTiler 与 CesiumJS。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-maps` |
| [Remotion 标记与动画最佳实践](skills/remotion-markup) | 编写确定性 Remotion React 视频代码的最佳实践指南，涵盖帧驱动动画、媒体组件、视觉特效、音频、字体及 FFmpeg 工具用法。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-markup` |
| [Remotion 多媒体元数据 (Mediabunny)](skills/remotion-multimedia) | 使用 Mediabunny 库在浏览器、Node.js 和 Bun 环境中获取音频时长、视频时长与视频分辨率的 Remotion 指南。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-multimedia` |
| [Remotion 渲染与时间线导出](skills/remotion-render) | 使用 Remotion 导出视频、静态帧、透明通道 ProRes/WebM 视频以及面向 DaVinci Resolve/Premiere 的可编辑 OpenTimelineIO (.otio) 时间线指南。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-render` |
| [Remotion SaaS 应用架构指南](skills/remotion-saas) | 基于 React 框架、@remotion/player、Node.js SSR 与 AWS Lambda 构建 Remotion 视频 Web 应用及 SaaS 平台的架构指南。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-saas` |
| [Remotion Studio 预览指南](skills/remotion-studio) | 用于在浏览器或内置浏览器中启动 Remotion Studio 并验证视频预览的工作流指南，包含端口、日志和实例控制等 CLI 参数说明。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-studio` |
| [Remotion 升级](skills/remotion-upgrade) | 统一升级 Remotion、@remotion/* 依赖、配套辅助包、锁文件以及本地 Remotion 技能。 | `NOASSERTION` | 8,577 | `PASS_WITH_NOTES` (2026-12-02) | `skills/remotion-upgrade` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-image-generation-design"></a>
#### 🖼️ 图像生成与视觉素材 (5)

_AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [算法艺术生成器 (p5.js)](skills/algorithmic-art) | 结合计算美学理念与随机种子可复现的 p5.js 算法，生成可交互调节参数的独立 HTML 生成艺术作品。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/algorithmic-art` |
| [Anthropic 品牌视觉规范](skills/brand-guidelines) | 为文档与各类视觉成果物应用 Anthropic 官方色彩体系及 Poppins/Lora 字体排版标准的品牌风格指南。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/brand-guidelines` |
| [画布视觉设计](skills/canvas-design) | 结合视觉设计哲学与内置 81 个 OFL 开源字体资产，创作高水准的 PNG 与 PDF 海报及静态视觉艺术作品。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/canvas-design` |
| [Slack 动态 GIF 与表情制作工具](skills/slack-gif-creator) | 利用 Pillow 帧绘制、缓动曲线、全局调色板量化与规格校验器，制作适配 Slack 的动态 GIF 与自定义表情。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/slack-gif-creator` |
| [Expo 吉祥物设计与 Rive 动画](skills/expo-mascot) | 为 Expo 应用创建可定制 2D 吉祥物，涵盖概念九宫格、透明 WebP 素材、Rive 骨骼绑定、换装及 React Native 集成。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-mascot` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 文档办公与内容发布 (7)

_PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [文档协同撰写工作流](skills/doc-coauthoring) | 结构化三阶段文档协作指南，通过上下文收集、逐节迭代精修与无上下文读者测试撰写技术方案、PRD 和提案。 | `NOASSERTION` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/doc-coauthoring` |
| [DOCX 文档创建与编辑](skills/docx) | 支持 Word (.docx/.dotx) 创建、XML 解包编辑、批注插入、修订比对校验及 OOXML XSD 验证的完整工具集。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/docx` |
| [企业内部沟通撰写指南](skills/internal-comms) | 用于撰写公司内部沟通内容（3P 周报、全员简报、常见问题解答及常规公告）的格式规范与示例模板。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/internal-comms` |
| [PDF 处理与表单填写工具集](skills/pdf) | 基于 Python 与命令行工具的全面 PDF 处理方案，涵盖文本/表格提取、合并拆分、OCR 识别、生成及可填/批注表单填写。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pdf` |
| [PPTX 幻灯片创建与编辑](skills/pptx) | 基于 pptxgenjs、OOXML 脚本与 LibreOffice 渲染，创建、编辑、校验并提取 PowerPoint（.pptx/.potx）演示文稿内容。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pptx` |
| [XLSX 电子表格创建与编辑](skills/xlsx) | 使用 openpyxl、pandas 及 LibreOffice 公式重算功能创建、编辑、格式化并校验 .xlsx/.xlsm/.csv 电子表格。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/xlsx` |
| [写作规范文档审查](skills/writing-guidelines) | 从 Vercel writing-guidelines 仓库获取规则，审查文档和文案是否符合写作规范与语气要求。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/writing-guidelines` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 数据分析与图表可视化 (2)

_表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Stripe BFCM 销售看板](skills/stripe-bfcm-dashboard) | 通过 Stripe MCP 的 Analytics 与 Query Runs API 构建 2026 黑五网一支付、客户与订阅收入可视化看板。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-bfcm-dashboard` |
| [Stripe BFCM 大促分析看板](skills/stripe-stripe-bfcm-dashboard) | 通过已连接的 Stripe MCP 账户执行只读分析查询，生成包含交易额、新增客户与 MRR/ARR 指标的黑五/网一分析看板（Artifact 或单页 HTML）。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-bfcm-dashboard` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ 数据库与云端存储 (2)

_关系型与非关系型数据库、向量检索库、对象存储与云盘管理。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Supabase 全栈开发与排错指南](skills/supabase) | Supabase 官方技能，涵盖 Postgres、Auth、RLS 安全审计、Edge Functions、Storage、CLI 迁移及 MCP 排查。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase` |
| [Supabase Postgres 最佳实践](skills/supabase-postgres-best-practices) | Supabase 官方 PostgreSQL 性能与安全指南，涵盖索引、连接池、RLS、表结构设计、锁并发及 EXPLAIN 调优。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase-postgres-best-practices` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ 运维部署与云基础设施 (8)

_容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [部署到 Vercel](skills/deploy-to-vercel) | 通过 Git 推送、Vercel CLI 或免登录临时预览部署将应用与网站发布至 Vercel。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/deploy-to-vercel` |
| [Vercel CLI（令牌认证）](skills/vercel-cli-with-tokens) | 使用基于 `VERCEL_TOKEN` 的令牌认证通过 Vercel CLI 部署和管理项目、环境变量、域名与日志。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-cli-with-tokens` |
| [Vercel 成本与性能优化审计](skills/vercel-optimize) | 基于 Vercel CLI 指标与静态扫描器，为 Next.js、SvelteKit、Nuxt、Astro 应用提供成本与性能优化审计。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-optimize` |
| [AWS 本地上下文探测（Hugging Face Cloud）](skills/hf-cloud-aws-context-discovery) | 在执行 AWS 或 SageMaker 任务前，自动探测本地生效的 AWS Profile、区域、账号 ID、调用者 ARN 及 SSO 角色权限约束。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-cloud-aws-context-discovery` |
| [SageMaker Python 隔离环境配置](skills/hf-cloud-python-env-setup) | 使用 uv 或 venv 为 AWS SageMaker 工作流创建隔离的 Python 3.10–3.12 虚拟环境，并安装最新 boto3 与 awscli。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-python-env-setup` |
| [SageMaker IAM 预检](skills/hf-cloud-sagemaker-iam-preflight) | 在部署 SageMaker 前发现、排序并验证现有执行角色，仅在必要时创建最小权限执行角色。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-iam-preflight` |
| [EAS Hosting 部署](skills/eas-hosting) | 将 Expo Web 应用与 Expo Router +api.ts 接口部署到 EAS Hosting（Cloudflare Workers），并管理环境变量与自定义域名。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-hosting` |
| [EAS 工作流](skills/eas-workflows) | 基于官方 Schema 与文档，帮助编写、编辑和校验 Expo 项目的 EAS CI/CD 工作流 YAML 配置文件。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-workflows` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 代码托管与项目管理 (2)

_GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [开发分支收尾集成](skills/finishing-a-development-branch) | 在确认测试全部通过后，检测 Git/Worktree 环境并提供本地合并、推送创建 PR 或保留分支等安全收尾流程。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/finishing-a-development-branch` |
| [Git Worktree 隔离工作区](skills/using-git-worktrees) | 通过检测现有 worktree 或子模块、优先使用原生工具或回退至 git worktree 来创建隔离工作区并验证基线测试。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-git-worktrees` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-ai-ml-model-ops"></a>
#### 🤖 AI 模型与训练评测 (13)

_模型仓库、数据集管理、微调训练、评测基准与推理服务接入。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [SageMaker 部署规划器](skills/hf-cloud-sagemaker-deployment-planner) | 为 Amazon SageMaker 模型部署规划推理模式（实时、缩容至零、异步等），并检查 GPU 实例配额。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-deployment-planner` |
| [SageMaker 生产默认配置部署](skills/hf-cloud-sagemaker-production-defaults) | 部署带自动扩缩容和 CloudWatch 告警的实时、缩容至零或异步 SageMaker 端点，并提供测试与清理脚本。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-production-defaults` |
| [SageMaker 推理镜像选择](skills/hf-cloud-serving-image-selection) | 为 SageMaker 上的 LLM、嵌入、重排和扩散模型选择 AWS Deep Learning Container 镜像 URI、CUDA AMI 与配置。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-serving-image-selection` |
| [Hugging Face 模型显存估算 (hf-mem)](skills/hf-mem) | 无需下载模型权重，即可估算 Safetensors、GGUF 与 ONNX 模型所需的 GPU 显存及多卡适配情况。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-mem` |
| [Hugging Face 最佳模型推荐](skills/huggingface-best) | 通过官方基准榜单、参数规模、许可证和本地设备显存/内存预算，查找并对比最适合特定任务的 Hugging Face 模型。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-best` |
| [Hugging Face 数据集浏览与上传](skills/huggingface-datasets) | 通过 Dataset Viewer API 检索、过滤、分页浏览 Hugging Face 数据集并获取 Parquet 分片，支持创建与上传数据集或会话轨迹。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-datasets` |
| [Hugging Face LoRA Space 构建器](skills/huggingface-lora-space-builder) | 为图像与视频扩散模型 LoRA 权重定制设计、编写、发布并冒烟测试 ZeroGPU Gradio Space 演示应用。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-lora-space-builder` |
| [Hugging Face Spaces 开发与部署](skills/huggingface-spaces) | 结合 ZeroGPU、持久化存储桶与 Inference Providers，在 Hugging Face Spaces 上创建、配置、部署和调试 Gradio、Docker 与 Static 应用。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-spaces` |
| [Hugging Face Trackio 实验追踪](skills/huggingface-trackio) | 使用 Trackio Python API 与 CLI 记录和可视化机器学习训练指标、触发诊断告警并同步仪表板至 Hugging Face Spaces。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/huggingface-trackio` |
| [Hugging Face 视觉模型训练](skills/huggingface-vision-trainer) | 借助 Transformers 在 Hugging Face Jobs 云端 GPU 上训练与微调目标检测、图像分类及 SAM/SAM2 分割模型。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-vision-trainer` |
| [Hugging Face ZeroGPU 开发指南](skills/huggingface-zerogpu) | 面向 Hugging Face Spaces ZeroGPU Gradio 演示的工程指南，涵盖 @spaces.GPU、配额控制、Pickle 进程隔离、并发安全与 CUDA 依赖约束。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-zerogpu` |
| [Transformers.js 前端与 JS 推理指南](skills/transformers-js) | 使用 Transformers.js 在浏览器及 Node.js/Bun/Deno 中通过 WebGPU 或 WASM 直接运行文本、视觉、音频与多模态机器学习模型。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/transformers-js` |
| [TRL 大模型后训练](skills/trl-training) | 使用 Hugging Face TRL 的 Python API 与 CLI 开展 SFT、DPO、GRPO、KTO、奖励模型训练及结合 vLLM 的强化学习微调。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/trl-training` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### work 智能体工作流与编排 (1)

_技能路由规范、多宿主工具映射以及智能体执行编排工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 技能路由规范](skills/using-superpowers) | 定义响应前的技能优先调用与执行优先级规则，并提供 Claude Code、Codex、Gemini CLI、Antigravity 等宿主的映射指引。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-superpowers` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent 技能编写与测试 (1)

_AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 技能编写指南](skills/writing-skills) | 基于测试驱动（TDD）理念编写、组织、优化检索与通过子智能体压力测试 AI 技能的方法论，附带可选 Graphviz 流程图渲染脚本。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-skills` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 教学引导与学习资源 (1)

_产品新手引导、交互式教程推荐、课程检索与学习资源导航。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Claude Academy 学习指南](skills/academy-guide) | 当用户询问如何学习或使用 Claude 系列产品时，从 Anthropic 官方课程目录匹配并推荐教程、课程与应用案例。 | `Apache-2.0` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/academy-guide` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 批判性思考与事实验证 (1)

_事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [审慎核查提示 (Discernment Nudge)](skills/discernment-nudge) | 在给出实质性建议或分析后附带 2-3 个具体追问，引导用户核查关键事实、审视推理假设并补充缺失上下文。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/discernment-nudge` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### plug MCP 服务器开发 (1)

_专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [MCP 服务器开发与评测指南](skills/mcp-builder) | 指导使用 TypeScript (SDK v1/v2) 或 Python (FastMCP) 设计、实现并评测高质量 MCP 服务器的完整开发指南与评测脚本。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/mcp-builder` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### spar 提示词工程与评测优化 (1)

_面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Agent Skill 创建与评测优化器](skills/skill-creator) | 通过结构化评测、盲测对比、HTML 审阅器与触发描述调优，创建、基准测试并持续迭代优化 Agent Skill。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/skill-creator` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### smar 移动应用开发 (19)

_iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [React Native 与 Expo 最佳实践](skills/react-native-skills) | 面向 React Native 与 Expo 应用的性能与工程指南，涵盖 FlashList 虚拟列表、Reanimated 动画、原生导航与 UI 优化。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-native-skills` |
| [EAS 应用商店发布](skills/eas-app-stores) | 使用 EAS 构建并将 iOS 和 Android 应用提交至 TestFlight、App Store 和 Google Play。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-app-stores` |
| [Expo 云端模拟器 (EAS Simulator)](skills/eas-simulator) | 在云端远程 iOS/Android 模拟器中运行与操控应用，支持浏览器实时预览和热更新调试。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-simulator` |
| [EAS Update (热更新)](skills/eas-update) | 使用 expo-updates 和 EAS CLI 配置、发布、测试并排查 OTA JavaScript 与资源热更新。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-update` |
| [EAS Update 洞察](skills/eas-update-insights) | 查询已发布 EAS Update 的健康状况，包括崩溃率、安装启动次数、独立用户数、包体积及渠道内嵌与 OTA 用户占比。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-update-insights` |
| [Expo 动画开发](skills/expo-animation) | 使用 Reanimated、Gesture Handler、Expo Router 与 expo-haptics 构建流畅、可中断且支持无障碍的 Expo 移动应用动效。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-animation` |
| [Expo App Clip 集成](skills/expo-app-clip) | 为 Expo 应用添加 iOS App Clip 目标，涵盖关联域名、AASA 文件托管、智能应用横幅、元数据配置与 TestFlight 分发。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/expo-app-clip` |
| [Expo 原生混编集成](skills/expo-brownfield) | 指导将 Expo 与 React Native 集成到现有原生 iOS/Android 应用中，覆盖独立 AAR/XCFramework 与直接嵌入两种方案。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-brownfield` |
| [Expo 数据请求与联网](skills/expo-data-fetching) | 指导 Expo 应用中的网络请求实现与调试，涵盖 fetch、React Query、鉴权令牌管理、离线缓存、请求取消及路由数据加载器。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-data-fetching` |
| [Expo 开发客户端](skills/expo-dev-client) | 通过本地构建或 EAS Build 与 TestFlight 构建并分发 Expo 开发客户端，用于真机原生代码测试。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dev-client` |
| [Expo DOM 组件](skills/expo-dom) | 使用 Expo 的 'use dom' 指令在原生 WebView 与 Web 端直接运行 React Web 代码及仅限 DOM 的库。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-dom` |
| [Expo 官方示例](skills/expo-examples) | 查找、查阅并适配官方 expo/examples 集成模板，或使用 @expo/agent-cli 基于示例脚手架创建新 Expo 应用。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-examples` |
| [Expo 原生模块](skills/expo-module) | 使用 Swift、Kotlin 和 TypeScript 基于 Expo Modules API 编写与脚手架生成原生模块、原生视图、生命周期钩子及配置插件。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-module` |
| [Expo 概览与任务路由](skills/expo-overview) | Expo 与 EAS 任务的入口路由技能，负责识别目标、检测 SDK 版本、应用通用环境规则并分发至对应子技能。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-overview` |
| [Expo 项目目录结构](skills/expo-project-structure) | 新建 Expo Router 应用的目录结构规范，涵盖纯路由 src/app、页面 screens、组件、服务端代码与平台文件组织。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-project-structure` |
| [Expo Router 路由导航](skills/expo-router) | Expo Router 导航与路由指南，涵盖文件路由、NativeTabs、原生 Stack、弹窗、表单页、上下文菜单与搜索栏。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-router` |
| [Expo UI 原生界面组件](skills/expo-ui) | 使用 @expo/ui 构建 iOS SwiftUI 与 Android Jetpack Compose 原生界面的指南，包含跨平台通用组件及本地组件列表脚本。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-ui` |
| [Expo SDK 升级指南](skills/expo-upgrade) | Expo SDK 版本升级与依赖修复指南，覆盖 React 19、新架构、React Compiler 适配及废弃包迁移步骤。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-upgrade` |
| [Web React 迁移至 Expo 原生应用](skills/expo-web-to-native) | 将 Next.js/Vite/CRA 等 Web React 应用渐进式迁移并重构为 Expo 原生 iOS/Android 应用的全流程指南。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-web-to-native` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-academic-research-papers"></a>
#### book 学术研究与论文 (1)

_学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Hugging Face 论文页面检索与分析](skills/huggingface-papers) | 以 Markdown 格式读取 Hugging Face 论文页面与 arXiv 论文，查询结构化元数据并检索关联的模型、数据集与 Space。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-papers` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-monitoring-observability"></a>
#### acti 监控与可观测性 (1)

_应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [EAS Observe 可观测性](skills/eas-observe) | 为 Expo 项目接入 expo-observe，并通过 EAS CLI 查询启动、路由、自定义事件、报错与网络链路追踪数据。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-observe` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### cred 支付与电商交易 (16)

_支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Stripe Connect 方案推荐](skills/connect-recommend) | 分析业务模式与代码库，推荐合适的 Stripe Connect 账户配置、收款模式、负余额责任及嵌入式组件方案。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-recommend` |
| [Stripe Connect 认证资料查询](skills/connect-required-verification-information) | 按平台国家、账户国家、主体类型和能力组合查询 Stripe Connect 入驻与 KYC 所需验证资料及限制。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/connect-required-verification-information` |
| [Metronome 用量计费与 Stripe 集成指南](skills/metronome) | 指导 Metronome 用量计费集成，涵盖事件上报、计费指标、合同与费率卡、额度管理及 Stripe 账单同步。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/metronome` |
| [Stripe Apps 应用开发指南](skills/stripe-apps) | 指导构建、修改与审查 Stripe Apps、控制台 UI 扩展、脚本扩展、后端服务、Webhook 及 Secret Store 集成。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-apps` |
| [Stripe 集成最佳实践](skills/stripe-best-practices) | 官方 Stripe 集成架构与安全指南，涵盖 Checkout、PaymentIntents、Connect v2、Billing、Metronome、Stripe Tax 与 Treasury。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-best-practices` |
| [Stripe Connect 方案推荐](skills/stripe-connect-recommend) | 根据业务网址、描述或代码库信号，推荐合适的 Stripe Connect v2 架构配置、收款分账模式、手续费归属与嵌入式组件。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-recommend` |
| [Stripe Connect 认证资料查询](skills/stripe-connect-required-verification-information) | 调用 Stripe 官方文档公开接口，按平台国家、账户国家、主体类型与能力精准查询 Connect 账户所需的 KYC/KYB 核验资料。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-connect-required-verification-information` |
| [Stripe 文档查询](skills/stripe-docs) | 通过 Stripe CLI 直接在终端检索和阅读 Stripe 官方文档与 API 参考（含权限受限文档）。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-docs` |
| [Stripe 集成方案规划师](skills/stripe-implementation-planner) | 基于业务与收款模式，通过 `stripe tools plan` CLI 或 MCP 规划 Stripe 产品选型与集成架构。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-implementation-planner` |
| [Stripe 与 Metronome 用量计费指南](skills/stripe-metronome) | 指导 Metronome 按量计费集成设计，涵盖用量事件上报、合同与费率卡、抵扣额度管理以及与 Stripe Billing 发票同步。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-metronome` |
| [Stripe Pay 企业间付款](skills/stripe-pay) | 借助 `stripe pay` 与 Stripe Directory，在严格确认与 dry-run 保护下向其他 Stripe 企业付款或获取支付链接。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-pay` |
| [Stripe Apps 与扩展开发](skills/stripe-stripe-apps) | 指导开发、测试与发布 Stripe Apps、Dashboard UI 扩展、脚本扩展、自定义工作流动作及 Secret Store 密钥认证。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-apps` |
| [Stripe 集成最佳实践](skills/stripe-stripe-best-practices) | 指导 Stripe 支付集成架构选型，涵盖 Checkout Sessions、PaymentIntents、Connect v2、Billing、税务、Treasury 与密钥/Webhook 安全规范。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-best-practices` |
| [Stripe 文档查询](skills/stripe-stripe-docs) | 通过官方 Stripe CLI 在终端中检索与阅读 Stripe 文档、API 参考及受限文档。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-docs` |
| [Stripe 集成规划师](skills/stripe-stripe-implementation-planner) | 根据业务模式与支付需求，调用 `stripe tools plan` CLI 规划 Stripe 产品选型与集成架构。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-stripe-implementation-planner` |
| [Stripe Pay 企业付款](skills/stripe-stripe-pay) | 通过官方 Stripe CLI（`stripe directory` 与 `stripe pay`）在严格预演与人工确认下向其他 Stripe 企业商户发起转账付款。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-pay` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<details>
<summary>更多已注册的细分领域分类（待收录 6 个，点击展开 / 欢迎推荐）</summary>

新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)。

- 🌐 **浏览器自动化** (`browser-automation`) — 无头或可视浏览器控制、页面交互、表单流程与端到端自动化。
- 🔎 **网页检索与内容抓取** (`web-search-scraping`) — 实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。
- 🎙️ **音频语音与音乐处理** (`audio-speech-music`) — 语音转写、语音合成（TTS）、播客剪辑与音频处理工具。
- 📚 **知识库与团队协作** (`knowledge-base-notes`) — 企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。
- 🛡️ **安全扫描与合规审计** (`security-compliance-audit`) — 静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。
- 📈 **金融投研与市场分析** (`finance-research-quant`) — 财报解析、估值建模、行情数据获取与行业投研报告。

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers（按细分领域分类）

对于高评分且活跃维护的 MCP 服务，每日任务会在隔离暂存目录拉取其锁定版本源码完成全量预检与关键代码审计，并在 `mcps/<slug>/` 下提供**开箱即用且锁定版本号的标准化配置包**（`mcp.json`、`README.md`、`SOURCE.json`、`AUDIT.md`），避免夹带臃肿第三方源码树。

<!-- CATALOG:MCPS:START -->
**细分领域导航（点击直达）：**

- [🌐 浏览器自动化 (`1`)](#mcps-browser-automation) — 无头或可视浏览器控制、页面交互、表单流程与端到端自动化。
- [🔎 网页检索与内容抓取 (`1`)](#mcps-web-search-scraping) — 实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。

<a id="mcps-browser-automation"></a>
#### 🌐 浏览器自动化 (1)

_无头或可视浏览器控制、页面交互、表单流程与端到端自动化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Playwright MCP（微软官方浏览器自动化）](mcps/playwright-mcp) | 微软官方 Playwright MCP 服务，基于结构化无障碍快照实现高效浏览器交互与自动化测试。 | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 网页检索与内容抓取 (1)

_实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Firecrawl MCP（网页检索与抓取）](mcps/firecrawl-mcp) | Firecrawl 官方 MCP 服务，支持联网搜索、网页转 Markdown、整站爬取映射与文档解析。 | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<details>
<summary>更多已注册的细分领域分类（待收录 26 个，点击展开 / 欢迎推荐）</summary>

新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)。

- 🏗️ **架构设计与方案规划** (`architecture-planning`) — 需求拆解、头脑风暴、系统架构设计与实施计划制定。
- 🐛 **调试排错与测试验证** (`debugging-testing`) — 根因定位、测试驱动开发、不稳定测试排查与质量回归验证。
- 🔍 **代码评审与重构优化** (`code-review-refactoring`) — 代码审查、结构重构、性能剖析与可维护性提升。
- 🎨 **前端开发与界面设计** (`frontend-ui-design`) — Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。
- 🎬 **视频创作与剪辑** (`video-creation`) — AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。
- 🖼️ **图像生成与视觉素材** (`image-generation-design`) — AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。
- 🎙️ **音频语音与音乐处理** (`audio-speech-music`) — 语音转写、语音合成（TTS）、播客剪辑与音频处理工具。
- 📝 **文档办公与内容发布** (`document-writing-publishing`) — PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。
- 📚 **知识库与团队协作** (`knowledge-base-notes`) — 企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。
- 📊 **数据分析与图表可视化** (`data-analysis-visualization`) — 表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。
- 🗄️ **数据库与云端存储** (`database-storage`) — 关系型与非关系型数据库、向量检索库、对象存储与云盘管理。
- ☁️ **运维部署与云基础设施** (`devops-cloud-infra`) — 容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。
- 🌿 **代码托管与项目管理** (`git-project-management`) — GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。
- 🤖 **AI 模型与训练评测** (`ai-ml-model-ops`) — 模型仓库、数据集管理、微调训练、评测基准与推理服务接入。
- 🛡️ **安全扫描与合规审计** (`security-compliance-audit`) — 静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。
- 📈 **金融投研与市场分析** (`finance-research-quant`) — 财报解析、估值建模、行情数据获取与行业投研报告。
- work **智能体工作流与编排** (`agent-workflow-orchestration`) — 技能路由规范、多宿主工具映射以及智能体执行编排工作流。
- 🧩 **Agent 技能编写与测试** (`agent-skill-authoring`) — AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。
- 🎓 **教学引导与学习资源** (`education-learning-guides`) — 产品新手引导、交互式教程推荐、课程检索与学习资源导航。
- 🧐 **批判性思考与事实验证** (`critical-thinking-verification`) — 事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。
- plug **MCP 服务器开发** (`mcp-server-development`) — 专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。
- spar **提示词工程与评测优化** (`prompt-engineering-evals`) — 面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。
- smar **移动应用开发** (`mobile-app-development`) — iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。
- book **学术研究与论文** (`academic-research-papers`) — 学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。
- acti **监控与可观测性** (`monitoring-observability`) — 应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。
- cred **支付与电商交易** (`payment-ecommerce`) — 支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。

</details>
<!-- CATALOG:MCPS:END -->

---

<a id="taxonomy"></a>
## 两级细粒度分类与多语言自动同步

本仓库采用清晰的两级分类结构，确保用户点击任意细分领域即可直达对应工具：
1. **一级大类**：区分 **Agent Skills**（`skills/`）与 **MCP Servers**（`mcps/`）。
2. **二级细分领域**：统一维护在 [`catalog/categories.json`](catalog/categories.json) 中，包含四语名称与说明（`en`、`zh-CN`、`ja`、`ko`）。校验器严格禁止使用 `other`、`misc`、`general` 等模糊兜底分类。
3. **自动创建新分类与同步**：每当每日任务或社区 PR 新增的 Skill / MCP 无法精准归入现有细分领域时，会自动在 `catalog/categories.json` 创建更精细的新分类，并运行 `python -X utf8 scripts/validate_repo.py --sync-index`，一次性同步更新 `catalog/index.json` 以及全部 4 份多语言 README（`README.md`、`README.zh-CN.md`、`README.ja.md`、`README.ko.md`）。

---

<a id="how-to-use"></a>
## 使用方法

### 使用 Agent Skill

克隆本仓库或单独下载 `skills/<slug>/` 目录，复制到您的 Agent 技能目录（例如 `~/.agents/skills/<slug>/` 或 `.claude/skills/<slug>/`）。使用前建议先阅读对应目录内的 `AUDIT.md` 了解可选脚本与权限说明。

### 配置 MCP Server

打开 `mcps/<slug>/README.md`，将 `mcps/<slug>/mcp.json` 中已锁定版本的配置复制到您的 MCP 客户端（Antigravity、Claude Desktop、Cursor、VS Code、Windsurf 等），并按文档替换所需的环境变量占位符。

---

<a id="contribute"></a>
## 社区协作与审核机制

- **自由下载与使用**：公开仓库，工具脚本与目录元数据采用 [MIT 协议](LICENSE)，收录的第三方 Skill 遵循各自目录内的上游开源协议。
- **推荐高分 Skill / MCP**：欢迎提交 [推荐模板 Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)，每日定时任务会自动将其纳入候选扫描队列。
- **举报安全风险**：如发现提示词注入、密钥外传或上游投毒风险，请提交 [安全举报 Issue](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=security-report.yml)，安全红线详见 [SECURITY.md](SECURITY.md)。
- **提交 PR**：请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。所有社区 PR 会先由定时任务自动扫描并发表审计评审意见，最终由 `@K-3-LT` / `@aikevan` 人工审核合并。

## 本地校验与扫描工具

```bash
# 同步 catalog/index.json 与全部 4 份多语言 README 目录
python -X utf8 scripts/validate_repo.py --sync-index

# 严格校验（字段规范、细粒度分类、开源协议、SHA-256 防篡改、静态安全门禁、多语言 README 一致性）
python -X utf8 scripts/validate_repo.py

# 对本地候选目录执行静态安全预检
python -X utf8 scripts/security_preflight.py /path/to/candidate

# 拉取未收录的高评分 Skills 与 MCP 候选清单
python -X utf8 scripts/discover_candidates.py --limit 10
```
