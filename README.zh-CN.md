# IteraCompute AI Agent Skills 与 MCP 安全精选库

🌐 [English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

由 [IteraCompute](https://github.com/IteraCompute) 每日维护的公开、经安全审计的高评分 **AI Agent Skills** 与 **MCP（Model Context Protocol）服务** 精选目录。所有人均可自由克隆、下载使用、提 Issue 推荐或提交 PR。

<!-- CATALOG:STATS:START -->
**实时收录统计**：`422` 个已审计 Skills · `257` 个已审计 MCP Servers · `85` 个已启用细分领域（共注册 `89` 个细分分类，支持按需自动扩类）
<!-- CATALOG:STATS:END -->

> **安全优先承诺**：每一个进入本仓库的 Skill 或 MCP，均在**锁定上游精确 Commit / 版本号**的前提下，先后通过确定性静态安全扫描（`scripts/security_preflight.py`）与逐文件 AI 安全审计，并由维护者人工审核合并。未经扫描与附带 `AUDIT.md` / `SOURCE.json` 的条目一律禁止入库。

**快速导航**：[Agent Skills 分类目录](#catalog-skills) · [MCP Servers 分类目录](#catalog-mcps) · [细粒度分类与自动同步](#taxonomy) · [使用方法](#how-to-use) · [参与贡献](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills（按细分领域分类）

对于采用宽松开源协议（`MIT`、`Apache-2.0`、`BSD`、`ISC` 等）的高质量 Skill，经逐文件审计后**直接完整收录**至 `skills/<slug>/`（保留上游 `LICENSE`、每文件 SHA-256 校验值与安全审计报告 `AUDIT.md`），下载文件夹即可放入本地 Agent 使用。

<!-- CATALOG:SKILLS:START -->
**细分领域导航（点击直达）：**

- [🏗️ 架构设计与方案规划 (`19`)](#skills-architecture-planning) — 需求拆解、头脑风暴、系统架构设计与实施计划制定。
- [🐛 调试排错与测试验证 (`15`)](#skills-debugging-testing) — 根因定位、测试驱动开发、不稳定测试排查与质量回归验证。
- [🔍 代码评审与重构优化 (`12`)](#skills-code-review-refactoring) — 代码审查、结构重构、性能剖析与可维护性提升。
- [🎨 前端开发与界面设计 (`24`)](#skills-frontend-ui-design) — Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。
- [🌐 浏览器自动化 (`7`)](#skills-browser-automation) — 无头或可视浏览器控制、页面交互、表单流程与端到端自动化。
- [🔎 网页检索与内容抓取 (`13`)](#skills-web-search-scraping) — 实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。
- [🎬 视频创作与剪辑 (`14`)](#skills-video-creation) — AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。
- [🖼️ 图像生成与视觉素材 (`7`)](#skills-image-generation-design) — AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。
- [📝 文档办公与内容发布 (`28`)](#skills-document-writing-publishing) — PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。
- [📚 知识库与团队协作 (`13`)](#skills-knowledge-base-notes) — 企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。
- [📊 数据分析与图表可视化 (`5`)](#skills-data-analysis-visualization) — 表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。
- [🗄️ 数据库与云端存储 (`6`)](#skills-database-storage) — 关系型与非关系型数据库、向量检索库、对象存储与云盘管理。
- [☁️ 运维部署与云基础设施 (`12`)](#skills-devops-cloud-infra) — 容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。
- [🌿 代码托管与项目管理 (`5`)](#skills-git-project-management) — GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。
- [🤖 AI 模型与训练评测 (`13`)](#skills-ai-ml-model-ops) — 模型仓库、数据集管理、微调训练、评测基准与推理服务接入。
- [🛡️ 安全扫描与合规审计 (`26`)](#skills-security-compliance-audit) — 静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。
- [📈 金融投研与市场分析 (`12`)](#skills-finance-research-quant) — 财报解析、估值建模、行情数据获取与行业投研报告。
- [work 智能体工作流与编排 (`12`)](#skills-agent-workflow-orchestration) — 技能路由规范、多宿主工具映射以及智能体执行编排工作流。
- [🧩 Agent 技能编写与测试 (`13`)](#skills-agent-skill-authoring) — AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。
- [🎓 教学引导与学习资源 (`2`)](#skills-education-learning-guides) — 产品新手引导、交互式教程推荐、课程检索与学习资源导航。
- [🧐 批判性思考与事实验证 (`3`)](#skills-critical-thinking-verification) — 事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。
- [plug MCP 服务器开发 (`1`)](#skills-mcp-server-development) — 专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。
- [spar 提示词工程与评测优化 (`2`)](#skills-prompt-engineering-evals) — 面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。
- [smar 移动应用开发 (`22`)](#skills-mobile-app-development) — iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。
- [book 学术研究与论文 (`1`)](#skills-academic-research-papers) — 学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。
- [acti 监控与可观测性 (`2`)](#skills-monitoring-observability) — 应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。
- [cred 支付与电商交易 (`17`)](#skills-payment-ecommerce) — 支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。
- [mega 营销与广告投放 (`1`)](#skills-marketing-advertising) — 付费广告创意策划、投放策略、营销文案及效果营销工作流。
- [📣 数字营销与增长运营 (`3`)](#skills-digital-marketing-growth) — 付费广告投放、联合营销合作、客户留存、流失挽回及增长策略运营。
- [🧭 搜索引擎与 AI/应用商店优化 (`6`)](#skills-seo-search-marketing) — 搜索引擎优化、AI 回答引用可见性（AEO/GEO）以及应用商店列表优化。
- [📈 营销分析与归因追踪 (`2`)](#skills-marketing-analytics) — 事件埋点规划、GA4/GTM/PostHog 追踪实施、UTM 规范治理及营销归因建模。
- [tren 营销与增长运营 (`3`)](#skills-marketing-growth) — 涵盖 B2B 冷启动外联、社区增长、竞品情报分析、SEO 优化、文案撰写与增长营销的工作流。
- [chec 个人效率与专注辅助 (`1`)](#skills-personal-productivity) — 认知无障碍、ADHD 友好排版、专注力辅助与个人任务执行工作流。
- [serv 后端与 API 开发 (`4`)](#skills-backend-api-development) — 后端服务脚手架、REST/GraphQL API 设计、路由校验与服务端框架实践。
- [comp 产品管理与战略 (`3`)](#skills-product-management) — 产品战略规划、PRD 撰写、OKR 制定、JTBD 需求洞察与产品全周期执行。
- [hard 系统工具与磁盘维护 (`1`)](#skills-os-system-utilities) — 本地操作系统诊断、磁盘存储分析、缓存清理与桌面环境维护工具。
- [shar 社交媒体与内容分发 (`35`)](#skills-social-media-marketing) — 社交媒体账号管理、视频与图文发布、定时排期及创作者内容分发工作流。
- [term CLI 与终端工具开发 (`1`)](#skills-cli-terminal-tooling) — 命令行框架、终端交互界面、参数解析、Shell 自动补全及跨平台 CLI 应用开发。
- [cpu 系统编程与原生开发 (`1`)](#skills-systems-programming) — 底层系统编程、现代 C/C++ 与原生代码开发、内存管理、SIMD 优化、并发编程及原生构建工具链。
- [shie 渗透测试与红队评估 (`3`)](#skills-penetration-testing) — 授权渗透测试、红队评估方法论、攻防演练工具手册与对抗模拟。
- [shie 渗透测试与红队评估 (`5`)](#skills-penetration-testing-red-team) — 红队评估、渗透测试剧本、攻击面枚举及授权对抗演练方法论。
- [rock 产品定位、品牌与上线发布 (`3`)](#skills-product-marketing-launch) — 用户反馈调研、产品定位、命名与品牌重塑、定价策略、着陆页及应用商店上线发布工作流。
- [grad 升学与职业规划 (`1`)](#skills-career-education-advising) — 高考志愿、专业选择、考研深造与务实职业路径规划建议。
- [Sear SEO 与增长营销 (`4`)](#skills-seo-growth-marketing) — 关键词研究、排名追踪、技术 SEO 审计、Search Console 数据分析及自然搜索与付费广告协同优化。
- [book 小说创作与故事写作 (`8`)](#skills-creative-writing-fiction) — 网络小说与虚构文学创作、文本润色去AI味、剧情人物追踪及叙事结构分析。
- [📣 数字营销与广告投放 (`12`)](#skills-digital-marketing-ads) — 面向 Google、Meta 等效果营销平台的广告账户结构审计、广告文案变体生成、附加信息核查与 A/B 测试分析。
- [🧭 产品管理与探索验证 (`5`)](#skills-product-management-discovery) — 产品探索、Lean UX、假设验证、风险评估、竞品战斗卡与轻量验证实验工作流。
- [targ 产品管理与战略 (`4`)](#skills-product-management-strategy) — 产品定位、假设验证、发现画布、风险评估与商业化策略等产品管理框架。
- [brie 创业评估与商业策略 (`1`)](#skills-startup-business-strategy) — 商业创意压力测试、市场定位、定价策略、竞品分析与创业冷启动规划。
- [mega 营销与品牌增长 (`2`)](#skills-marketing-brand-growth) — 品牌识别、市场定位、营销活动策划、广告钩子与获客渠道规划。
- [rock 创业与商业验证 (`4`)](#skills-startup-business-validation) — 市场空白分析、客户需求验证、产品方案设计与上市启动规划。
- [brie 商业策略与运营规划 (`3`)](#skills-business-strategy-ops) — 商业计划编制、首日运营流程、SOP、供应商寻源、定价策略与单位经济效益综合分析。

<a id="skills-architecture-planning"></a>
#### 🏗️ 架构设计与方案规划 (19)

_需求拆解、头脑风暴、系统架构设计与实施计划制定。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [并行智能体任务分发](skills/dispatching-parallel-agents) | 指导将无共享状态和顺序依赖的多个独立任务拆分，并在隔离上下文中并发分派给多个子智能体执行与汇总。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/dispatching-parallel-agents` |
| [计划内联执行](skills/executing-plans) | 用于在当前会话中按任务顺序执行既定实现计划，结合 TDD 门禁、进度台账脚本与最终代码审查完成交付。 | `MIT` | 330,792 | `PASS_WITH_NOTES` (2026-12-02) | `skills/executing-plans` |
| [子智能体驱动开发](skills/subagent-driven-development) | 通过为每个任务派发独立实现子智能体、逐任务规范与质量审查门禁、有界修复循环及全分支终审来执行实现计划。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/subagent-driven-development` |
| [编写实现计划](skills/writing-plans) | 编写结构化、细粒度的实现计划，包含精确文件路径、接口签名、TDD 验证步骤、自检清单及执行交接流程。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-plans` |
| [Superpowers 方案构思与头脑风暴](skills/brainstorming) | 开发前的结构化需求澄清、多方案对比与设计文档确认工作流，附带可选本地可视化画板。 | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |
| [API 与接口设计](skills/api-and-interface-design) | 指导契约优先的 REST、GraphQL 与 TypeScript 接口设计，涵盖边界校验、统一错误语义及原子化幂等键规范。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/api-and-interface-design` |
| [弃用与系统迁移](skills/deprecation-and-migration) | 系统弃用与安全迁移指南，涵盖绞杀者/适配器模式、特性开关迁移以及零停机的扩展-迁移-收缩（Expand/Contract）数据库变更规范。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/deprecation-and-migration` |
| [后端架构模式（整洁架构与 DDD）](skills/architecture-patterns) | 提供整洁架构、六边形端口适配器及领域驱动设计（DDD）工程模式与 Python 示例的后端架构指南。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/architecture-patterns` |
| [EGM Brainstorm（多视角头脑风暴）](skills/egm-brainstorm) | 通过多轮澄清提问与 7 路独立 Goldfish 子智能体压力测试，将初步构想打磨为结构化的 concepts_brief.md 提案。 | `Apache-2.0` | 24,448 | `PASS_WITH_NOTES` (2026-12-02) | `skills/egm-brainstorm` |
| [EGM Draft（技术设计文档起草）](skills/egm-draft) | 基于前置构想简报逐节起草纯正简明的技术设计文档，强制架构决策由作者拍板并自动核对前后矛盾。 | `Apache-2.0` | 24,448 | `PASS_WITH_NOTES` (2026-12-02) | `skills/egm-draft` |
| [EGM-Lite 快速迭代协议](skills/egm-lite) | 用于小型规格修订、代码重构与缺陷修复的轻量 5 步双视角迭代协议，支持独立上下文子智能体评审。 | `Apache-2.0` | 24,448 | `PASS` (2026-12-02) | `skills/egm-lite` |
| [EGM Goldfish 评审裁决与修复](skills/egm-resolve) | 将 Goldfish 评审员的缺陷报告分类为 CONTEST、ESCALATE、PROPOSE FIX 或 DECLINE，并通过交互确认门应用批准的修改。 | `Apache-2.0` | 24,448 | `PASS` (2026-12-02) | `skills/egm-resolve` |
| [EGM 设计文档评审](skills/egm-review) | 编排 5 阶段 EGM Goldfish 设计评审流程，涵盖全局缩放、可理解性测试、设计批判、中期缩放与实现就绪度检查。 | `Apache-2.0` | 24,448 | `PASS_WITH_NOTES` (2026-12-02) | `skills/egm-review` |
| [API 架构设计师](skills/api-designer) | 使用 OpenAPI 3.1 规范设计 REST 与 GraphQL API，涵盖资源建模、版本控制、分页模式及 RFC 7807 错误处理。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/api-designer` |
| [系统架构设计师](skills/architecture-designer) | 设计可扩展系统架构、编写架构决策记录（ADR）、评估技术权衡并规划分布式组件交互。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/architecture-designer` |
| [Replica 架构与数据模型规划](skills/replica-architect) | 基于应用调研产出规划技术栈、带 RLS 访问控制的 PostgreSQL 表结构、API 路由清单、边界问题与垂直切片构建顺序。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-architect` |
| [Replica Recon（应用侦察测绘）](skills/replica-recon) | 基于公开资料与用户自有界面，以净室方式梳理应用页面清单、用户流程、组件列表、推断数据模型及功能矩阵。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-recon` |
| [Think（架构设计与实施规划）](skills/think) | 在编码前将模糊想法转化为决策完备的架构与实施方案，支持轻量化修复规划、价值评估、需求分诊及可执行交接。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/think` |
| [架构设计](skills/architect) | 编码前先梳理受影响系统并对比两套类型与模块边界方案，确保状态单一归属与最小调用方认知负担的架构设计技能。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/architect` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 调试排错与测试验证 (15)

_根因定位、测试驱动开发、不稳定测试排查与质量回归验证。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 会话诊断](skills/diagnosing-superpowers) | 基于本地会话记录进行循证排查，支持在人工确认后生成故障报告、检索 GitHub Issue 及导出脱敏诊断包。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/diagnosing-superpowers` |
| [测试驱动开发 (TDD)](skills/test-driven-development) | 严格执行红-绿-重构测试驱动开发流程，包括先写失败测试门禁、真实行为断言及代码变异检查。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/test-driven-development` |
| [完成前验证门禁](skills/verification-before-completion) | 要求在声明任务、测试、构建或缺陷修复完成前，必须重新运行验证命令并核对完整输出。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/verification-before-completion` |
| [Superpowers 系统化调试与根因定位](skills/systematic-debugging) | 四阶段根因排查方法论，覆盖调用链回溯、纵深校验、条件轮询与测试污染源二分定位。 | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |
| [Playwright Web 应用测试工具包](skills/webapp-testing) | 使用 Playwright 对本地 Web 应用进行功能验证与 UI 调试，支持多服务生命周期管理、DOM 探测、截图与控制台日志捕获。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/webapp-testing` |
| [约束驱动开发](skills/constraint-driven-development) | 在 CONSTRAINTS.md 中确立可量化的项目质量基线，并通过 diff 级防线守卫与 Semgrep/axe 门禁脚本防止标准被悄悄降低。 | `MIT` | 121,920 | `PASS_WITH_NOTES` (2026-12-02) | `skills/constraint-driven-development` |
| [调试与错误恢复](skills/debugging-and-error-recovery) | 系统化根因调试指南，涵盖故障复现、git bisect 定位、最小化复现、回归测试防护及将外部错误输出视为不可信数据的安全规范。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/debugging-and-error-recovery` |
| [并行调试与根因仲裁](skills/parallel-debugging) | 基于竞争性假设分析（ACH）、并行调查模板、代码行级证据标准与根因仲裁协议，系统化排查复杂故障。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/parallel-debugging` |
| [屏幕阅读器测试](skills/screen-reader-testing) | 使用 VoiceOver、NVDA、JAWS 和 TalkBack 测试 Web 应用无障碍兼容性，提供 ARIA 测试场景、快捷键与 QA 检查清单。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/screen-reader-testing` |
| [测试虚拟数据集生成](skills/dummy-dataset) | 按自定义字段与业务约束生成逼真的测试模拟数据集及 Python 生成脚本，支持 CSV、JSON 与 SQL INSERT 格式。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/dummy-dataset` |
| [Replica Diff（功能对等与布局对比）](skills/replica-diff) | 通过功能矩阵 CSV 评估核心功能覆盖率，并使用纯标准库图像边缘结构对比工具检查界面布局差异（自动忽略品牌换色）。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-diff` |
| [Replica Test（端到端与QA测试）](skills/replica-test) | 针对本地克隆应用生成测试计划、Playwright 与 axe-core 无障碍端到端测试及分级缺陷报告的 QA 技能。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-test` |
| [Hunt 根因定位与调试](skills/hunt) | 要求先定位根因再动手修复，结合源码追踪、可复现验证、隔离 git bisect、举一反三扫描与回归测试守卫。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/hunt` |
| [Hunt 根因排查调试](skills/tw93-hunt) | 强调先定位根因再修复的系统化调试技能，涵盖单句假设验证、git bisect 工作树保护、运行时证据阶梯及同类问题举一反三排查。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/tw93-hunt` |
| [问题复现与修复](skills/reproduce-and-fix-issues) | 通过应用控制适配器在真实 UI 中双重复现已分诊的 Slack 缺陷，验证现有修复并在取得前后实证后创建受限草稿 PR。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/reproduce-and-fix-issues` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-code-review-refactoring"></a>
#### 🔍 代码评审与重构优化 (12)

_代码审查、结构重构、性能剖析与可维护性提升。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [代码评审反馈处理](skills/receiving-code-review) | 规范如何技术性核验代码评审意见，强调先查证代码现状、遵循 YAGNI 并逐项验证修复，避免盲目迎合修改。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/receiving-code-review` |
| [发起代码评审](skills/requesting-code-review) | 在任务完成或合并前，使用标准化只读评审模板向子智能体分派精确 Git 变更范围与需求进行代码审查。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/requesting-code-review` |
| [代码评审与质量保障](skills/code-review-and-quality) | 提供涵盖正确性、可读性、架构、安全与性能的五维代码评审框架，并附带安全与性能核查清单。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/code-review-and-quality` |
| [代码简化重构](skills/code-simplification) | 在严格保持原有行为与测试不变的前提下，遵循项目规范逐步简化复杂代码逻辑，提升可读性。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/code-simplification` |
| [多评审员并行代码审查模式](skills/multi-reviewer-patterns) | 通过多维度审查清单、问题去重规则、严重程度校准和汇总报告模板，协调并行多维度代码审查。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/multi-reviewer-patterns` |
| [EGM 设计代码漂移检测](skills/egm-drift-report) | 检测设计文档或 README 与源码之间的一致性漂移，并生成可操作的 {YYYY-MM-DD}_DRIFT_REPORT.md 差异报告。 | `Apache-2.0` | 24,448 | `PASS` (2026-12-02) | `skills/egm-drift-report` |
| [代码评审专家](skills/code-reviewer) | 执行结构化 PR 与代码评审，涵盖需求一致性、缺陷、OWASP 安全风险、N+1 查询及可落地改进建议。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/code-reviewer` |
| [Check 代码审查与发布门禁](skills/check) | 用于代码变更与 PR 审查、项目质量体检评分及发布就绪门禁检查，具备严格工作区保护与授权边界。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/check` |
| [Check（代码审查与发布门禁）](skills/tw93-check) | 执行代码 Diff 与 PR 审查、Issue 分诊、Release Gate 2.0 发布前检查及项目体检评分，内置纯标准库只读审计与事故台账校验脚本。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/tw93-check` |
| [性能基准测试核查清单](skills/benchmark-checklist) | 通过瓶颈定位、配置调优、理论上限、错误计数、可重复性与真实执行等7项核查，严格验证性能基准测试结果。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/benchmark-checklist` |
| [变更影响面分析](skills/blast-radius) | 排查代码改动在差异之外可能引发的下游破坏，并通过运行真实代码或脚本验证核心安全性前提。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/blast-radius` |
| [纠偏与防错加固](skills/correct) | 归纳 AI 智能体在仓库中反复犯的错误，按架构、类型、Lint、测试与规则表的优先级彻底根除隐患。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/correct` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-frontend-ui-design"></a>
#### 🎨 前端开发与界面设计 (24)

_Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [前端视觉设计指南](skills/frontend-design) | 强调独特视觉方向、刻意排版与配色规划、克制动效以及简洁 UX 文案的前端界面设计规范。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/frontend-design` |
| [Theme Factory 主题配色与排版工厂](skills/theme-factory) | 提供 10 套精选配色与字体主题（或按需生成自定义主题），为幻灯片、文档及 HTML 网页产出应用一致的视觉风格。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/theme-factory` |
| [Web Artifacts 构建器（React + shadcn/ui）](skills/web-artifacts-builder) | 基于 React、TypeScript、Tailwind CSS 与 shadcn/ui 初始化多组件前端应用，并将其打包为单文件 HTML 产物。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/web-artifacts-builder` |
| [无障碍工程审计](skills/accessibility-engineering) | 结合 axe-core、pa11y 与键盘、读屏器及对比度人工测试，对前端界面进行 WCAG 2.2 AA 合规审计与修复。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/accessibility-engineering` |
| [Web UI 动效设计与实现](skills/animate) | 按触发频率门禁、动效目的、CSS/WAAPI/Motion 选型、合成器属性、缓动曲线与减弱动态效果规范构建 Web UI 动效。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/animate` |
| [Web 动效性能诊断与掉帧优化](skills/animation-performance) | 排查并修复网页动效卡顿掉帧，利用合成器属性、CSS/WAAPI 脱离主线程及避免每帧重渲染将耗时控制在 8–16ms 帧预算内。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/animation-performance` |
| [Web 动画术语反查词典](skills/animation-vocabulary) | 将模糊的动效描述精确反查为标准 CSS、物理弹簧与 UI 交互术语（如 Stagger、Rubber-banding 等）的参考指南。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/animation-vocabulary` |
| [Apple 流体交互设计指南（Web 版）](skills/apple-design) | 将 Apple WWDC 流体界面原则（弹簧物理、可中断手势、半透明材质与排版细节）转化为 Web CSS/JS 实践的设计指南。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/apple-design` |
| [Ask Emil（UI 技能路由指南）](skills/ask-emil) | 根据当前 UI 与动效开发场景，在 emilkowalski/skills 技能套件中推荐最合适工作流与子技能的路由指南。 | `MIT` | 61,969 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ask-emil` |
| [Sonner Toast 使用与 API 指南](skills/ask-sonner) | React 轻量提示库 Sonner 的安装配置、调用模式、样式定制、常见问题排查与完整 API 参数参考。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/ask-sonner` |
| [Emil 设计工程实践指南](skills/emil-design-eng) | 涵盖 UI 细节打磨、缓动曲线、弹簧动画、clip-path 技巧、渲染性能与代码评审清单的全面设计工程手册。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/emil-design-eng` |
| [手势驱动 UI 交互指南](skills/gestures) | 讲解如何构建 1:1 跟手拖拽、滑动关闭与抽屉面板，实现释放速度衔接与可中断物理动画的工程指南。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/gestures` |
| [WCAG 2.2 无障碍审计模式](skills/wcag-audit-patterns) | 提供 WCAG 2.2 无障碍审计指南，涵盖 POUR 检查清单、axe-core/Playwright 自动化示例及 HTML/CSS/ARIA 修复模式。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/wcag-audit-patterns` |
| [React 组合设计模式](skills/composition-patterns) | 面向可扩展 React 组件架构的组合模式指南，涵盖复合组件、Context 状态解耦与 React 19 API 变更。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/composition-patterns` |
| [Vercel React 最佳实践](skills/react-best-practices) | 包含 70 条规则的 React 与 Next.js 性能优化指南，涵盖消除请求瀑布、包体积优化、服务端渲染与重渲染优化。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-best-practices` |
| [React 视图过渡动画指南](skills/react-view-transitions) | 使用 React View Transition API（`<ViewTransition>`、`addTransitionType`、CSS 配方与 Next.js 集成）实现流畅过渡动画的指南。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/react-view-transitions` |
| [Web 界面设计规范评审](skills/web-design-guidelines) | 依据本地内置的 Vercel Web Interface Guidelines，审查 UI 代码在无障碍、焦点、表单、动效、性能与国际化方面的合规性。 | `NOASSERTION` | 35,322 | `PASS` (2026-12-02) | `skills/web-design-guidelines` |
| [Angular 架构师](skills/angular-architect) | 面向 Angular 21+ 的企业级架构技能，涵盖独立组件、Signals、RxJS、NgRx、路由与单元测试。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/angular-architect` |
| [Hugging Face Gradio 界面开发](skills/huggingface-gradio) | 使用 Interface、Blocks、ChatInterface、自定义 HTML 组件、工作流与 MCP 服务模式构建交互式 Python Web 界面与机器学习演示。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/huggingface-gradio` |
| [Replica Build（洁净室界面构建）](skills/replica-build) | 基于设计令牌与架构规划逐屏洁净室构建前端界面，覆盖垂直切片、全量交互状态、响应式布局、无障碍访问与功能矩阵追踪。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-build` |
| [Replica Design（设计系统与对比度检查）](skills/replica-design) | 将界面提炼为语义化设计令牌与组件规范，禁止盗用受保护素材与字体，并提供标准库实现的 WCAG 对比度检查脚本。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-design` |
| [UI（界面设计与视觉打磨）](skills/ui) | 构建具有鲜明设计主张的生产级 UI，并基于截图进行视觉精修，涵盖组件复用、排版色彩、微交互、数据看板及可访问性基线。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/ui` |
| [Expo 设计系统](skills/expo-design-system) | 使用语义化令牌、排版规范、可复用组件约定及原生反模式审计来构建与维护 Expo 应用设计系统。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-design-system` |
| [Expo 原生界面](skills/expo-native-ui) | 遵循 Apple HIG 与 Material 3 规范，使用语义化颜色、SF Symbols、原生控件、媒体能力与视觉效果构建原生感 Expo 界面。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-native-ui` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-browser-automation"></a>
#### 🌐 浏览器自动化 (7)

_无头或可视浏览器控制、页面交互、表单流程与端到端自动化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [ego-browser（skills 镜像版）](skills/citrolabs-ego-browser) | 复用已登录 ego lite 浏览器状态的 Chromium 自动化技能，与 plugins/ego/skills/ego-browser 完全一致。 | `MIT` | 25,738 | `PASS_WITH_NOTES` (2026-12-02) | `skills/citrolabs-ego-browser` |
| [ego-browser 浏览器自动化](skills/ego-browser) | 让 AI 智能体复用用户已登录 ego lite 浏览器状态的 Chromium 自动化技能，支持页面操作与人工接管。 | `MIT` | 25,738 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ego-browser` |
| [ego-browser 运行时指南 (skill-body)](skills/skill-body) | ego-browser Node.js 浏览器自动化运行时 API 指南，涵盖 TaskSpace、Page、选择器、下载与人工接管。 | `MIT` | 25,738 | `PASS_WITH_NOTES` (2026-12-02) | `skills/skill-body` |
| [Browser CDP 浏览器调试控制](skills/browser-cdp) | 通过本地 Chrome DevTools Protocol (CDP) 复用现有浏览器登录态，配合 agent-browser 执行页面打开、交互、快照与令牌提取。 | `MIT` | 9,064 | `PASS_WITH_NOTES` (2026-12-02) | `skills/browser-cdp` |
| [Amazon Alexa/Rufus 购物问答自动化](skills/amazon-alexa-qa) | 在已登录的 browser-act 会话中自动向 Amazon Alexa/Rufus 购物助手提交问题并提取结构化 JSON 回复。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/amazon-alexa-qa` |
| [BrowserAct（AI 浏览器自动化 CLI）](skills/browser-act) | 对接 BrowserAct CLI，支持多会话隔离浏览器控制、JS 渲染提取、网络抓包、截图及表单交互操作。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/browser-act` |
| [BrowserAct Skill Forge（网页技能锻造器）](skills/browser-act-skill-forge) | 通过 browser-act 探索目标网站内部 API 与 DOM 结构，自动生成可复用的 SKILL.md 及 Python/JS 自动化技能包。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/browser-act-skill-forge` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-web-search-scraping"></a>
#### 🔎 网页检索与内容抓取 (13)

_实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Defuddle 网页 Markdown 提取](skills/defuddle) | 使用 Defuddle CLI 去除网页导航与广告杂项，提取干净 Markdown 正文及页面元数据的实用指南。 | `MIT` | 55,691 | `PASS_WITH_NOTES` (2026-12-02) | `skills/defuddle` |
| [AIHOT AI 资讯查询](skills/aihot) | 无需 API Key，实时查询 aihot.news 的中文 AI 资讯、热点事件、AI 日报周报与关键词动态。 | `MIT` | 22,746 | `PASS_WITH_NOTES` (2026-12-02) | `skills/aihot` |
| [长篇网文扫榜 (story-long-scan)](skills/story-long-scan) | 采集并聚合起点、番茄、晋江、七猫、刺猬猫等平台长篇榜单与新书数据，提炼题材热度与市场趋势。 | `MIT` | 9,064 | `PASS_WITH_NOTES` (2026-12-02) | `skills/story-long-scan` |
| [ScrapeCreators 社媒抓取 API](skills/scrapecreators-api) | 通过 ScrapeCreators REST API 路由抓取 27 个以上社交平台的公开主页、帖子、评论、视频字幕及广告库数据。 | `MIT` | 8,549 | `PASS` (2026-12-02) | `skills/scrapecreators-api` |
| [Read（网页与 PDF 抓取阅读）](skills/read) | 抓取网页、本地/远程 PDF、飞书文档及微信公众号文章并输出溯源摘要或干净 Markdown；默认仅本地提取，第三方代理与 DeepSeek 搜索需显式启用。 | `MIT` | 7,672 | `PASS_WITH_NOTES` (2026-12-02) | `skills/read` |
| [1688 商品详情提取](skills/1688-product-detail) | 通过 browser-act 从 1688.com 商品详情页提取阶梯报价、SKU 规格重量、优惠活动及店铺 DSR 评分等批发数据。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/1688-product-detail` |
| [Airbnb 房源详情获取](skills/airbnb-listing-detail) | 借助 browser-act 在浏览器上下文调用 Airbnb 内部 GraphQL 接口，获取房源详情、设施、照片、入住规则及评分。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/airbnb-listing-detail` |
| [Airbnb 搜索列表提取](skills/airbnb-search-listing) | 通过 browser-act 从 Airbnb 搜索页面的 SSR 数据中提取房源列表、坐标、价格、评分、图片及分页游标。 | `MIT` | 6,454 | `PASS` (2026-12-02) | `skills/airbnb-search-listing` |
| [Amazon ASIN 商品查询 API 技能](skills/amazon-asin-lookup-api-skill) | 通过 BrowserAct 工作流 API 根据 ASIN 提取结构化的 Amazon 商品详情、价格、评分与规格数据。 | `MIT` | 6,454 | `PASS` (2026-12-02) | `skills/amazon-asin-lookup-api-skill` |
| [Amazon 畅销商品发现 API 技能](skills/amazon-best-selling-products-finder-api-skill) | 通过 BrowserAct API 按关键词搜索并提取 Amazon 畅销商品列表、价格、销量与评分数据。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/amazon-best-selling-products-finder-api-skill` |
| [Amazon 畅销榜列表提取](skills/amazon-bestseller-listing) | 通过 browser-act 从 Amazon 畅销榜分类页面抓取排名商品卡片、ASIN、价格、评分及分页元数据。 | `MIT` | 6,454 | `PASS` (2026-12-02) | `skills/amazon-bestseller-listing` |
| [Amazon 黄金购物车监控 API 技能](skills/amazon-buy-box-monitor-api-skill) | 通过 BrowserAct API 按 ASIN 监控 Amazon 黄金购物车归属、履约方式、竞品报价与卖家评分。 | `MIT` | 6,454 | `PASS` (2026-12-02) | `skills/amazon-buy-box-monitor-api-skill` |
| [Amazon 竞品分析技能](skills/amazon-competitor-analyzer) | 通过 BrowserAct API 采集多个 Amazon ASIN 商品数据，并生成 CSV、Markdown 与 JSON 竞品对比报告。 | `MIT` | 6,454 | `PASS_WITH_NOTES` (2026-12-02) | `skills/amazon-competitor-analyzer` |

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
#### 🖼️ 图像生成与视觉素材 (7)

_AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [算法艺术生成器 (p5.js)](skills/algorithmic-art) | 结合计算美学理念与随机种子可复现的 p5.js 算法，生成可交互调节参数的独立 HTML 生成艺术作品。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/algorithmic-art` |
| [Anthropic 品牌视觉规范](skills/brand-guidelines) | 为文档与各类视觉成果物应用 Anthropic 官方色彩体系及 Poppins/Lora 字体排版标准的品牌风格指南。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/brand-guidelines` |
| [画布视觉设计](skills/canvas-design) | 结合视觉设计哲学与内置 81 个 OFL 开源字体资产，创作高水准的 PNG 与 PDF 海报及静态视觉艺术作品。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/canvas-design` |
| [Slack 动态 GIF 与表情制作工具](skills/slack-gif-creator) | 利用 Pillow 帧绘制、缓动曲线、全局调色板量化与规格校验器，制作适配 Slack 的动态 GIF 与自定义表情。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/slack-gif-creator` |
| [Story Cover 小说封面生成](skills/story-cover) | 根据书名、笔名、题材与目标平台规格构建网文封面提示词，支持纯提示词输出、宿主内置生图及 GPT-Image API 回退生成与裁切。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-cover` |
| [专业 Logo 与品牌标识设计](skills/logo-design) | 覆盖需求梳理到矢量交付的 Logo 设计工作流，内置 1,400+ SVG 参考库、SVG 质量审计、测试预览表、行业样机展示及多端图标导出脚本。 | `MIT` | 8,310 | `PASS` (2026-12-02) | `skills/logo-design` |
| [Expo 吉祥物设计与 Rive 动画](skills/expo-mascot) | 为 Expo 应用创建可定制 2D 吉祥物，涵盖概念九宫格、透明 WebP 素材、Rive 骨骼绑定、换装及 React Native 集成。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/expo-mascot` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-document-writing-publishing"></a>
#### 📝 文档办公与内容发布 (28)

_PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [文档协同撰写工作流](skills/doc-coauthoring) | 结构化三阶段文档协作指南，通过上下文收集、逐节迭代精修与无上下文读者测试撰写技术方案、PRD 和提案。 | `NOASSERTION` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/doc-coauthoring` |
| [DOCX 文档创建与编辑](skills/docx) | 支持 Word (.docx/.dotx) 创建、XML 解包编辑、批注插入、修订比对校验及 OOXML XSD 验证的完整工具集。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/docx` |
| [企业内部沟通撰写指南](skills/internal-comms) | 用于撰写公司内部沟通内容（3P 周报、全员简报、常见问题解答及常规公告）的格式规范与示例模板。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/internal-comms` |
| [PDF 处理与表单填写工具集](skills/pdf) | 基于 Python 与命令行工具的全面 PDF 处理方案，涵盖文本/表格提取、合并拆分、OCR 识别、生成及可填/批注表单填写。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pdf` |
| [PPTX 幻灯片创建与编辑](skills/pptx) | 基于 pptxgenjs、OOXML 脚本与 LibreOffice 渲染，创建、编辑、校验并提取 PowerPoint（.pptx/.potx）演示文稿内容。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/pptx` |
| [XLSX 电子表格创建与编辑](skills/xlsx) | 使用 openpyxl、pandas 及 LibreOffice 公式重算功能创建、编辑、格式化并校验 .xlsx/.xlsm/.csv 电子表格。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/xlsx` |
| [技术文档与架构决策记录（ADR）](skills/documentation-and-adrs) | 面向架构决策记录（ADR）、API 文档、变更日志、意图注释与基于 Git 的文档漂移检测的技术写作规范。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/documentation-and-adrs` |
| [Humanizer（去 AI 味文本润色）](skills/humanizer) | 通过消除 26 种常见 AI 写作套路，在保留原始事实、作者语气及防提示词注入安全边界的前提下，将文本改写为自然人类表达。 | `MIT` | 76,005 | `PASS` (2026-12-02) | `skills/humanizer` |
| [Knap](skills/knap) | 使用 Knap CLI 基于模板及 JSON、CSV 或 Defuddle 结构化数据渲染并批量生成 Markdown 笔记。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/knap` |
| [去 AI 味写作审计与润色](skills/avoid-ai-writing) | 检测并改写机械化表达、高频 AI 套话与单一句式节奏，在保留作者原声的前提下提升文本自然度。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/avoid-ai-writing` |
| [写作规范文档审查](skills/writing-guidelines) | 从 Vercel writing-guidelines 仓库获取规则，审查文档和文案是否符合写作规范与语气要求。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/writing-guidelines` |
| [Google 文档操作](skills/gws-docs) | 通过 gws CLI 创建、读取并批量更新 Google 文档内容。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-docs` |
| [Google 文档追加写入](skills/gws-docs-write) | 使用 gws CLI 辅助命令向现有 Google 文档末尾追加纯文本内容。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-docs-write` |
| [EGM Bootstrap（目录文档契约生成）](skills/egm-bootstrap) | 扫描代码仓库子树并生成包含接口、不变量和副作用的 README.md 架构契约文档，内置超 15 目录审批门禁。 | `Apache-2.0` | 24,448 | `PASS_WITH_NOTES` (2026-12-02) | `skills/egm-bootstrap` |
| [横纵分析法深度研究](skills/hv-analysis) | 基于时间纵轴与竞争横轴系统研究产品、公司、概念或人物，并生成带出处的 Markdown、HTML 或 PDF 深度报告。 | `MIT` | 22,746 | `PASS` (2026-12-02) | `skills/hv-analysis` |
| [卡兹克公众号长文写作](skills/khazix-writer) | 借鉴数字生命卡兹克文风撰写公众号长文的写作技能，内置HKR选题质检、五种文章原型与去AI味规则。 | `MIT` | 22,746 | `PASS` (2026-12-02) | `skills/khazix-writer` |
| [代码文档工程师](skills/code-documenter) | 生成并校验代码注释（Docstring/JSDoc）、OpenAPI/Swagger 接口文档、开发指南与静态文档站点。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/code-documenter` |
| [Learn（深度研究与成稿）](skills/learn) | 运行六阶段研究工作流（采集一手信源、消化建模、列大纲、填充、润色、自审），将陌生领域资料整理为可发布的深度文章或一站式参考文档。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/learn` |
| [Learn 六阶段研究与写作](skills/tw93-learn) | 覆盖一手资料收集、概念消化、大纲编排、正文撰写、润色精简与发布前自检的六阶段深度研究与技术写作工作流技能。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/tw93-learn` |
| [Write（文案润色与去 AI 味）](skills/write) | 改写并润色中英文文案、技术说明、发布日志及多语言本地化文本，去除 AI 腔调并保留作者原声，内置本地中英日标点混排检查脚本。 | `MIT` | 7,672 | `PASS` (2026-12-02) | `skills/write` |
| [Humanize Korean 韩语润色核心技能](skills/epoko77-ai-humanize-korean) | 结合 85 项 AI 文体模式分类、词汇检查层与纯标准库 Python 定量门禁脚本，安全消除韩语文本翻译腔与套话的核心编排技能。 | `MIT` | 6,882 | `PASS` (2026-12-02) | `skills/epoko77-ai-humanize-korean` |
| [韩语去AI味润色 (Copilot CLI版)](skills/epoko77-ai-humanize-korean-copilot) | 面向 GitHub Copilot CLI 的单次调用韩语润色技能，在保留事实与语域的前提下消除翻译腔与 AI 套话，并控制修改率在 30%/50% 阈值内。 | `MIT` | 6,882 | `PASS_WITH_NOTES` (2026-12-02) | `skills/epoko77-ai-humanize-korean-copilot` |
| [/humanize 入口命令技能](skills/humanize) | 作为 /humanize 斜杠命令入口，按 route_hint 或 --strict 参数调用 humanize-korean 流水线对韩语文本进行去 AI 化润色。 | `MIT` | 6,882 | `PASS_WITH_NOTES` (2026-12-02) | `skills/humanize` |
| [韩语去AI味润色 (Codex版)](skills/humanize-korean) | 面向 Codex CLI 的韩语文本去 AI 化润色技能，检测 85 种翻译腔与机械句式模式，并通过轻/中/重三档流程与修改率门禁自然改写。 | `MIT` | 6,882 | `PASS_WITH_NOTES` (2026-12-02) | `skills/humanize-korean` |
| [Humanize Redo（韩语文本二次润色）](skills/humanize-redo) | 基于已有的 humanize-korean 工作区输出，按指定类别、段落或强度对韩语文本进行二次润色或局部重跑。 | `MIT` | 6,882 | `PASS_WITH_NOTES` (2026-12-02) | `skills/humanize-redo` |
| [Humanize Scan（韩语AI痕迹快筛）](skills/humanize-scan) | 依据6项实证判别力最高的AI表达信号快速检测韩语文本，判断是否需要调用完整润色流程。 | `MIT` | 6,882 | `PASS` (2026-12-02) | `skills/humanize-scan` |
| [Answer Me With HTML（一页HTML可视化解释器）](skills/answer-me-with-html) | 通过内置 Node.js CLI 将 Markdown 草稿渲染为含架构图、图表或配音解说视频的单页交互式 HTML。 | `MIT` | 6,766 | `PASS_WITH_NOTES` (2026-12-02) | `skills/answer-me-with-html` |
| [大白话重述（Bro）](skills/bro) | 去除专业术语，用简洁自然的日常语言重新表述上一条 AI 回复。 | `MIT` | 5,673 | `PASS_WITH_NOTES` (2026-12-02) | `skills/bro` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-knowledge-base-notes"></a>
#### 📚 知识库与团队协作 (13)

_企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [JSON Canvas](skills/json-canvas) | 创建和编辑 Obsidian JSON Canvas（.canvas）文件，支持文本、文件、链接与分组节点、连线及中文排版布局。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/json-canvas` |
| [Obsidian Bases](skills/obsidian-bases) | 创建和编辑 Obsidian Bases（.base）YAML 文件，配置筛选条件、公式、汇总以及表格、卡片、列表、看板和地图视图。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/obsidian-bases` |
| [Obsidian CLI](skills/obsidian-cli) | 通过官方 Obsidian CLI 操作运行中的 Obsidian 仓库，实现笔记、任务、属性管理及插件调试开发。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/obsidian-cli` |
| [Obsidian Headless](skills/obsidian-headless) | 使用 Obsidian Headless（ob）在无需桌面应用的情况下通过命令行同步和发布 Obsidian 仓库。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/obsidian-headless` |
| [Obsidian Markdown](skills/obsidian-markdown) | 编写规范的 Obsidian 风格 Markdown，支持双链、块引用、嵌入、标注框、YAML 属性、标签、数学公式与 Mermaid 图表。 | `MIT` | 55,691 | `PASS` (2026-12-02) | `skills/obsidian-markdown` |
| [Google 日历管理 (gws)](skills/gws-calendar) | 通过 gws CLI 管理 Google 日历、日程事件、访问控制列表、忙闲查询及变更监听通道的技能。 | `Apache-2.0` | 32,600 | `PASS_WITH_NOTES` (2026-12-02) | `skills/gws-calendar` |
| [Google 日历近期日程查询 (gws +agenda)](skills/gws-calendar-agenda) | 支持按日期范围、日历与时区过滤，以只读方式列出所有 Google 日历近期日程的 gws 辅助技能。 | `Apache-2.0` | 32,600 | `PASS_WITH_NOTES` (2026-12-02) | `skills/gws-calendar-agenda` |
| [Google 日历创建日程](skills/gws-calendar-insert) | 通过 gws CLI 创建 Google 日历日程，支持设置参与者、地点、描述及自动添加 Google Meet 链接。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-calendar-insert` |
| [Google Chat 管理](skills/gws-chat) | 通过 gws CLI 管理 Google Chat 聊天空间、成员、消息、媒体附件及自定义表情。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-chat` |
| [Google Chat 发送消息](skills/gws-chat-send) | 使用 gws CLI 辅助命令向 Google Chat 空间发送纯文本消息。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-chat-send` |
| [GWS 事件订阅](skills/gws-events) | 通过 gws CLI 订阅和管理 Google Workspace Events API 事件、流式任务更新及长耗时操作。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-events` |
| [实时投票与会议决策](skills/live-polls) | 在会议和工作坊中设计并主持面向决策的实时投票、圆点投票、信心投票、测验与词云，支持 AskOne 及常见会议投票工具。 | `MIT` | 28,445 | `PASS_WITH_NOTES` (2026-12-02) | `skills/live-polls` |
| [实时问答主持与 FAQ 沉淀](skills/live-qa) | 规划并主持全员大会、线上研讨会或评审会的匿名观众 Q&A，完成内容审核、现场作答与带责任人的后续 FAQ 沉淀。 | `MIT` | 28,445 | `PASS_WITH_NOTES` (2026-12-02) | `skills/live-qa` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-data-analysis-visualization"></a>
#### 📊 数据分析与图表可视化 (5)

_表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [A/B 测试设计与统计分析](skills/ab-testing) | 涵盖 A/B、A/B/n 与多变量实验设计的技能，提供假设框架、样本量与周期计算、防提前偷看（Peeking）及统计学结果解读规范。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/ab-testing` |
| [A/B 测试分析](skills/ab-test-analysis) | 通过统计显著性检验、样本量校验、置信区间与护栏指标评估 A/B 测试结果，并给出上线、延长或停止建议。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/ab-test-analysis` |
| [队列分析与留存探索](skills/cohort-analysis) | 基于用户参与度数据开展队列分析，生成留存曲线、功能采用趋势、流失洞察及后续调研建议。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/cohort-analysis` |
| [Stripe BFCM 销售看板](skills/stripe-bfcm-dashboard) | 通过 Stripe MCP 的 Analytics 与 Query Runs API 构建 2026 黑五网一支付、客户与订阅收入可视化看板。 | `MIT` | 2,107 | `PASS` (2026-12-02) | `skills/stripe-bfcm-dashboard` |
| [Stripe BFCM 大促分析看板](skills/stripe-stripe-bfcm-dashboard) | 通过已连接的 Stripe MCP 账户执行只读分析查询，生成包含交易额、新增客户与 MRR/ARR 指标的黑五/网一分析看板（Artifact 或单页 HTML）。 | `MIT` | 2,107 | `PASS_WITH_NOTES` (2026-12-02) | `skills/stripe-stripe-bfcm-dashboard` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-database-storage"></a>
#### 🗄️ 数据库与云端存储 (6)

_关系型与非关系型数据库、向量检索库、对象存储与云盘管理。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google 云端硬盘管理](skills/gws-drive) | 通过 gws CLI 管理 Google 云端硬盘的文件、文件夹、权限、评论、版本及共享云端硬盘。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-drive` |
| [GWS Drive 上传](skills/gws-drive-upload) | 使用 gws CLI 将本地文件上传至 Google Drive，支持自动 MIME 类型识别、自定义文件名及父目录指定。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-drive-upload` |
| [SQL 查询生成器](skills/sql-queries) | 根据自然语言描述和数据库结构，生成适用于 BigQuery、PostgreSQL、MySQL、Snowflake 等方言的优化 SQL 查询及逻辑说明。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/sql-queries` |
| [数据库优化专家](skills/database-optimizer) | 通过 EXPLAIN ANALYZE 执行计划分析、覆盖与部分索引设计、SQL 改写及参数调优，全面提升 PostgreSQL 与 MySQL 性能。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/database-optimizer` |
| [Supabase 全栈开发与排错指南](skills/supabase) | Supabase 官方技能，涵盖 Postgres、Auth、RLS 安全审计、Edge Functions、Storage、CLI 迁移及 MCP 排查。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase` |
| [Supabase Postgres 最佳实践](skills/supabase-postgres-best-practices) | Supabase 官方 PostgreSQL 性能与安全指南，涵盖索引、连接池、RLS、表结构设计、锁并发及 EXPLAIN 调优。 | `MIT` | 3,178 | `PASS` (2026-12-02) | `skills/supabase-postgres-best-practices` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-devops-cloud-infra"></a>
#### ☁️ 运维部署与云基础设施 (12)

_容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CI/CD 与自动化流程](skills/ci-cd-and-automation) | 规范 CI/CD 质量门禁流水线、GitHub Actions 工作流、灰度发布、特性开关及安全回滚方案。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/ci-cd-and-automation` |
| [部署到 Vercel](skills/deploy-to-vercel) | 通过 Git 推送、Vercel CLI 或免登录临时预览部署将应用与网站发布至 Vercel。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/deploy-to-vercel` |
| [Vercel CLI（令牌认证）](skills/vercel-cli-with-tokens) | 使用基于 `VERCEL_TOKEN` 的令牌认证通过 Vercel CLI 部署和管理项目、环境变量、域名与日志。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-cli-with-tokens` |
| [Vercel 成本与性能优化审计](skills/vercel-optimize) | 基于 Vercel CLI 指标与静态扫描器，为 Next.js、SvelteKit、Nuxt、Astro 应用提供成本与性能优化审计。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/vercel-optimize` |
| [混沌工程师](skills/chaos-engineer) | 设计受控混沌实验、故障注入框架、爆炸半径控制、自动回滚机制及故障演练（Game Day）。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/chaos-engineer` |
| [云架构师](skills/cloud-architect) | 面向 AWS、Azure 与 GCP 设计多云架构、迁移方案、容灾策略及 FinOps 成本优化实践。 | `MIT` | 12,575 | `PASS_WITH_NOTES` (2026-12-02) | `skills/cloud-architect` |
| [AWS 本地上下文探测（Hugging Face Cloud）](skills/hf-cloud-aws-context-discovery) | 在执行 AWS 或 SageMaker 任务前，自动探测本地生效的 AWS Profile、区域、账号 ID、调用者 ARN 及 SSO 角色权限约束。 | `Apache-2.0` | 11,456 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hf-cloud-aws-context-discovery` |
| [SageMaker Python 隔离环境配置](skills/hf-cloud-python-env-setup) | 使用 uv 或 venv 为 AWS SageMaker 工作流创建隔离的 Python 3.10–3.12 虚拟环境，并安装最新 boto3 与 awscli。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-python-env-setup` |
| [SageMaker IAM 预检](skills/hf-cloud-sagemaker-iam-preflight) | 在部署 SageMaker 前发现、排序并验证现有执行角色，仅在必要时创建最小权限执行角色。 | `Apache-2.0` | 11,456 | `PASS` (2026-12-02) | `skills/hf-cloud-sagemaker-iam-preflight` |
| [Replica Deploy（生产上线部署）](skills/replica-deploy) | 涵盖上线前门禁检查、生产数据库与环境变量配置、域名与邮件DNS、Stripe生产模式、OAuth回调、监控及移动端发布的完整上线清单。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-deploy` |
| [EAS Hosting 部署](skills/eas-hosting) | 将 Expo Web 应用与 Expo Router +api.ts 接口部署到 EAS Hosting（Cloudflare Workers），并管理环境变量与自定义域名。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-hosting` |
| [EAS 工作流](skills/eas-workflows) | 基于官方 Schema 与文档，帮助编写、编辑和校验 Expo 项目的 EAS CI/CD 工作流 YAML 配置文件。 | `MIT` | 4,278 | `PASS_WITH_NOTES` (2026-12-02) | `skills/eas-workflows` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-git-project-management"></a>
#### 🌿 代码托管与项目管理 (5)

_GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [开发分支收尾集成](skills/finishing-a-development-branch) | 在确认测试全部通过后，检测 Git/Worktree 环境并提供本地合并、推送创建 PR 或保留分支等安全收尾流程。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/finishing-a-development-branch` |
| [Git Worktree 隔离工作区](skills/using-git-worktrees) | 通过检测现有 worktree 或子模块、优先使用原生工具或回退至 git worktree 来创建隔离工作区并验证基线测试。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-git-worktrees` |
| [Atlassian MCP 指南](skills/atlassian-mcp) | 指导配置与使用 Atlassian MCP 服务器，涵盖 Jira JQL 查询、Confluence CQL 检索、迭代管理及 OAuth/PAT 认证。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/atlassian-mcp` |
| [Commit-ko 韩语提交信息润色](skills/commit-ko) | 专门润色 AI 生成的韩语 Git 提交信息的单步技能，去除官腔与直译被动句式，同时严格保留 Conventional Commits 前缀与原意。 | `MIT` | 6,882 | `PASS` (2026-12-02) | `skills/commit-ko` |
| [Issue 报告分诊](skills/triage-issue-reports) | 安全闭环的 Slack 问题报告分诊技能，支持原因追踪路由、追踪器去重、受控建单及不可变原线程单一结论回复。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/triage-issue-reports` |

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

<a id="skills-security-compliance-audit"></a>
#### 🛡️ 安全扫描与合规审计 (26)

_静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [APK 红队安全评估流程](skills/apk-redteam-pipeline) | 端到端 Android APK 授权安全评估指南，涵盖样本获取、jadx 反编译、密钥/JWT/Firebase 排查、证书提取与 Frida 运行时插桩。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/apk-redteam-pipeline` |
| [漏洞赏金方法论与验证规范](skills/bb-methodology) | 提供五阶段非线性漏洞挖掘与安全评估流程、思维框架、工具路由及防误报验证门禁。 | `MIT` | 32,109 | `PASS` (2026-12-02) | `skills/bb-methodology` |
| [Bugcrowd 漏洞报告策略](skills/bugcrowd-reporting) | 面向 Bugcrowd 的漏洞报告指南，涵盖 VRT 分类选择、严重性复核申请、OOS 申诉模板、漏洞链关联及测试卫生规范。 | `MIT` | 32,109 | `PASS` (2026-12-02) | `skills/bugcrowd-reporting` |
| [云 IAM 深度安全评估](skills/cloud-iam-deep) | 面向 AWS、Azure、GCP 与 Kubernetes 的授权云 IAM 安全评估指南，覆盖凭证只读验证、IMDS 排查及权限提升路径分析。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/cloud-iam-deep` |
| [企业级 VPN 安全评估矩阵](skills/enterprise-vpn-attack) | 面向边界 SSL VPN 设备的授权安全评估矩阵，涵盖厂商指纹识别、CVE 排查、SAML 元数据检查及 AAA 后端识别。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/enterprise-vpn-attack` |
| [漏洞赏金取证脱敏规范](skills/evidence-hygiene) | 指导漏洞赏金 PoC 取证与脱敏：遮蔽会话 Cookie、涂黑他人 PII、清洗 HAR/PCAP/Burp 导出文件，并在提交后轮换测试账号凭据。 | `MIT` | 32,109 | `PASS` (2026-12-02) | `skills/evidence-hygiene` |
| [漏洞 PoC 闭环验证方法](skills/exploit-completion) | 指导安全测试人员完整确认 PoC 是否生效：跟踪 3xx 重定向跳转、基于预设标记比对响应差异，并在连续两次相同失败后切换测试变量。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/exploit-completion` |
| [API 安全配置错误审计](skills/hunt-api-misconfig) | 面向授权安全测试的 API 配置错误排查指南，涵盖批量赋值、原型链污染、服务端参数污染、OData WAF 绕过及 OpenAPI 文档暴露检测。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hunt-api-misconfig` |
| [ASP.NET 与 SharePoint 安全审计](skills/hunt-aspnet) | 针对 ASP.NET WebForms、WCF 与 SharePoint 的安全评估指南，涵盖 ViewState 签名/加密检测、trace/ELMAH 泄露及 Telerik 指纹识别。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hunt-aspnet` |
| [账号接管（ATO）安全测试指南](skills/hunt-ato) | 面向授权安全测试的 11 类账号接管（ATO）路径分类与验证方法，涵盖重置链接投毒、令牌泄露、无重认证改邮、JWT 缺陷与 OAuth 重定向问题。 | `MIT` | 32,109 | `PASS_WITH_NOTES` (2026-12-02) | `skills/hunt-ato` |
| [AI 智能体技能安全审查指南](skills/skill-inspector) | 结合 NVIDIA SkillSpector 静态扫描、只读语义源码审计与固定版本产物核验，在安装前评估 AI 智能体技能的安全性与权限合理性。 | `Apache-2.0` | 28,488 | `PASS` (2026-12-02) | `skills/skill-inspector` |
| [进攻性 API 安全测试](skills/offensive-api-security) | 涵盖 OWASP API Top 10 2023、REST/gRPC/WebSocket 攻击面、SSRF 检测与防御检测特征的授权 API 安全渗透测试方法论。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-api-security` |
| [进攻性 JWT 安全测试](skills/offensive-jwt) | 涵盖算法混淆、alg:none、弱 HMAC 爆破、kid/jku/jwk 注入、时序攻击与修复建议的 JWT 认证安全测试方法论。 | `MIT` | 11,796 | `PASS` (2026-12-02) | `skills/offensive-jwt` |
| [进攻性 OAuth 安全测试](skills/offensive-oauth) | 涵盖 redirect_uri 绕过、CSRF/state 缺陷、PKCE、作用域提权、令牌重放及 OAuth 2.1 加固建议的 OAuth 2.0/OIDC 安全测试清单。 | `MIT` | 11,796 | `PASS` (2026-12-02) | `skills/offensive-oauth` |
| [Algorand 漏洞扫描器 (algorand-vulnerability-scanner)](skills/algorand-vulnerability-scanner) | 针对 Algorand（TEAL/PyTeal）智能合约的 11 类常见漏洞模式进行系统安全审计并输出全覆盖报告的技能。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/algorand-vulnerability-scanner` |
| [审计上下文构建 (audit-context-building)](skills/audit-context-building) | 在安全审计、威胁建模或架构评审前，系统梳理函数前置假设、不变量与跨函数依赖关系的 Trail of Bits 审计技能。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/audit-context-building` |
| [审计准备助手](skills/audit-prep-assistant) | 基于 Trail of Bits 检查清单，通过静态分析、测试覆盖率提升与文档梳理，帮助代码库做好外部安全审计准备。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/audit-prep-assistant` |
| [Cairo 漏洞扫描器](skills/cairo-vulnerability-scanner) | 针对 Cairo/StarkNet 智能合约扫描 felt252 溢出、L1-L2 跨层消息、地址转换及签名重放等 6 类高危漏洞。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/cairo-vulnerability-scanner` |
| [代码成熟度评估器](skills/code-maturity-assessor) | 依据 Trail of Bits 九大维度框架评估智能合约代码成熟度，生成带代码证据的评分表与改进路线图。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/code-maturity-assessor` |
| [Cosmos 漏洞扫描器](skills/cosmos-vulnerability-scanner) | 扫描 Cosmos SDK 模块与 CosmWasm 合约中的链停机、资金损失、状态分歧及 IBC/EVM 共识关键漏洞。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/cosmos-vulnerability-scanner` |
| [智能合约开发规范顾问](skills/guidelines-advisor) | 依据 Trail of Bits 最佳实践审查智能合约架构、可升级性、代理模式、常见陷阱与测试验证策略。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/guidelines-advisor` |
| [安全开发工作流指南](skills/secure-workflow-guide) | 通过 Slither 扫描、可升级性/ERC 校验、安全视图、模糊测试与人工审查五步流程全面加固智能合约。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/secure-workflow-guide` |
| [Solana 漏洞扫描器](skills/solana-vulnerability-scanner) | 扫描 Solana 与 Anchor 程序中的任意 CPI、PDA 校验不当、缺少签名者或所有权检查等 6 类高危漏洞。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/solana-vulnerability-scanner` |
| [Substrate 漏洞扫描器](skills/substrate-vulnerability-scanner) | 针对 Substrate/Polkadot FRAME Pallet 扫描算术溢出、Panic DoS、权重与手续费缺陷、Origin 校验不当等 7 类关键安全漏洞。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/substrate-vulnerability-scanner` |
| [代币集成安全分析器](skills/token-integration-analyzer) | 基于 Trail of Bits 清单与 24+ 异常代币模式，分析 ERC20/ERC721 代币实现合规性与协议集成安全风险。 | `CC-BY-SA-4.0` | 8,591 | `PASS_WITH_NOTES` (2026-12-02) | `skills/token-integration-analyzer` |
| [Health（Agent 配置、可维护性与安全审计）](skills/tw93-health) | 只读审计并精简 Claude/Codex/Pi 配置漂移、Hooks/MCP、Skill 供应链安全及 AI 可维护性，内置敏感路径隔离、密钥脱敏与防管道执行钩子。 | `MIT` | 7,672 | `PASS_WITH_NOTES` (2026-12-02) | `skills/tw93-health` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-finance-research-quant"></a>
#### 📈 金融投研与市场分析 (12)

_财报解析、估值建模、行情数据获取与行业投研报告。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [交易价格提醒](skills/trader-alerts) | 内置美股纽交所交易时段与节假日历，基于 Yahoo/Stooq 延迟行情监控止损、目标价、涨跌幅及收盘前平仓提醒（不直接下单）。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-alerts` |
| [交易财报分析师](skills/trader-analyst) | 直接读取 SEC EDGAR XBRL 财报事实与 10-Q/10-K/8-K 公告，汇总季度营收、利润率、稀释 EPS、同比增长及 TTM 核心财务指标。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-analyst` |
| [交易订单与台账管理](skills/trader-broker) | 强制执行每日风控校验、逐笔人工显式确认及默认模拟盘规则的本地订单票据与成交台账 CLI，配合 Alpaca/IBKR MCP 审慎下单。 | `MIT` | 10,531 | `PASS_WITH_NOTES` (2026-12-02) | `skills/trader-broker` |
| [交易预算与仓位计算器](skills/trader-budget) | 依据单笔最大亏损、持仓上限和现金缓冲规则计算日内交易或组合配比股数，仅生成订单提案而不直接下单。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-budget` |
| [交易入场时机监控器](skills/trader-entry) | 基于雅虎财经 1 分钟或 5 分钟已收盘 K 线监控开盘区间突破或关键价位触发信号，仅记录信号而不下单。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-entry` |
| [交易止损止盈规划器](skills/trader-exit) | 在入场前基于开盘区间、指定价位、百分比或 ATR 规则计算止损与 R 倍数止盈计划。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-exit` |
| [交易新闻与 8-K 公告监控器](skills/trader-news) | 跟踪自选股与持仓标的的雅虎财经最新资讯、SEC EDGAR 8-K 公告及当日涨跌幅。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-news` |
| [美国国会股票交易（PTR）追踪器](skills/trader-pelosi) | 抓取并解析美国众议院书记处公开的 STOCK 法案定期交易报告（PTR），汇总议员及配偶披露的股票与期权交易。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-pelosi` |
| [交易风控校验器](skills/trader-risk) | 在提交券商前校验订单格式、止损、单日亏损上限、交易时段与 PDT 等风控规则，并输出 PASS/BLOCK 与订单指纹。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-risk` |
| [美股图表扫描器](skills/trader-scanner) | 结合 Nasdaq Trader 股票列表与雅虎财经行情，扫描日线技术形态及盘中 5 分钟开盘区间突破标的。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-scanner` |
| [交易时光机 (Trader Time Machine)](skills/trader-timemachine) | 基于近60日5分钟K线进行1万次蒙特卡洛回放与历史规则复盘，评估日内交易计划先触及目标、止损或持仓至收盘的概率。 | `MIT` | 10,531 | `PASS` (2026-12-02) | `skills/trader-timemachine` |
| [Founder CFO（单位经济模型与财务测算）](skills/founder-cfo) | 基于可溯源的成本输入，测算单笔边际贡献、日盈亏平衡点、首年月度现金流、回本周期及价格与销量敏感性分析。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-cfo` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-agent-workflow-orchestration"></a>
#### work 智能体工作流与编排 (12)

_技能路由规范、多宿主工具映射以及智能体执行编排工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 技能路由规范](skills/using-superpowers) | 定义响应前的技能优先调用与执行优先级规则，并提供 Claude Code、Codex、Gemini CLI、Antigravity 等宿主的映射指引。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/using-superpowers` |
| [上下文工程管理](skills/context-engineering) | 通过规则文件、按需加载、上下文预算压缩、不可信数据边界与跨会话交接契约优化 AI 编码智能体的输出质量。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/context-engineering` |
| [并行功能开发编排](skills/parallel-feature-development) | 通过文件所有权划分、接口契约设计、垂直/水平切片模式与分支合并策略，协调多智能体并行开发功能。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/parallel-feature-development` |
| [多智能体任务协调策略](skills/task-coordination-strategies) | 提供复杂任务并行拆解、依赖图设计、任务描述规范与多智能体团队负载均衡协调策略。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/task-coordination-strategies` |
| [智能体团队通信协议](skills/team-communication-protocols) | 规范多智能体团队通信协议，涵盖点对点与广播选择、计划审批流程、成员发现及优雅关闭机制。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/team-communication-protocols` |
| [智能体团队编排与组建模式](skills/team-composition-patterns) | 提供多智能体团队组建最佳实践，涵盖团队规模启发式规则、预设团队模板、子智能体角色选择及显示模式配置。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/team-composition-patterns` |
| [EGM 多轮评审循环驱动](skills/egm-review-loop) | 驱动多智能体对抗式文档评审循环，协调并发 Goldfish 审计子智能体与 Elephant 修复流程直至收敛。 | `Apache-2.0` | 24,448 | `PASS_WITH_NOTES` (2026-12-02) | `skills/egm-review-loop` |
| [Leader 任务书拆解与编排](skills/leader) | 将一句话想法拆解为4000字符以内的Agent可执行/goal目标任务书，内置防作弊验收、止损与多Agent并行边界。 | `MIT` | 22,746 | `PASS` (2026-12-02) | `skills/leader` |
| [洁癖 (项目文档与记忆对齐)](skills/neat-freak) | 在开发收尾时将项目文档、CLAUDE.md/AGENTS.md规则及Agent记忆与真实代码和线上现状对齐的知识治理技能。 | `MIT` | 22,746 | `PASS` (2026-12-02) | `skills/neat-freak` |
| [PM 技能导航器](skills/pm-skills-navigator) | 根据已验证证据与假设判断所处产品生命周期阶段，并路由推荐最合适的 PM 技能与执行顺序。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/pm-skills-navigator` |
| [Arena 多智能体竞优](skills/arena) | 并行派生多个隔离候选智能体执行同一任务，经跨厂商评审打分、选取基准方案、人工融合优点并完成验证的编排技能。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/arena` |
| [配置 Benny 自动化](skills/setup-benny) | 将 Benny 自动化包部署到目标仓库并配置 Slack、问题追踪器、控制适配器、路由映射与线程安全验证的引导技能。 | `MIT` | 5,673 | `PASS_WITH_NOTES` (2026-12-02) | `skills/setup-benny` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-agent-skill-authoring"></a>
#### 🧩 Agent 技能编写与测试 (13)

_AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 技能编写指南](skills/writing-skills) | 基于测试驱动（TDD）理念编写、组织、优化检索与通过子智能体压力测试 AI 技能的方法论，附带可选 Graphviz 流程图渲染脚本。 | `MIT` | 330,792 | `PASS` (2026-12-02) | `skills/writing-skills` |
| [Distilly（人物技能蒸馏器）](skills/distilly) | 从聊天记录、文档、邮件和公开资料中提炼可复用的 Agent 人物画像技能与主人上下文配置。 | `MIT` | 26,981 | `PASS_WITH_NOTES` (2026-12-02) | `skills/distilly` |
| [SkillOpt-Sleep 离线自进化 (DSH)](skills/microsoft-skillopt-sleep) | 驱动 SkillOpt-Sleep 引擎收集历史会话、回放任务，并在保留集验证门控后安全整合 SKILL.md 与 AGENTS.md 改进提案。 | `MIT` | 19,495 | `PASS` (2026-12-02) | `skills/microsoft-skillopt-sleep` |
| [SkillOpt-Sleep (Codex 版)](skills/microsoft-skillopt-sleep-codex) | 从Codex本地历史会话挖掘高频任务，经保留集门禁验证后分阶段优化目标SKILL.md与项目记忆的技能。 | `MIT` | 19,495 | `PASS_WITH_NOTES` (2026-12-02) | `skills/microsoft-skillopt-sleep-codex` |
| [SkillOpt-Sleep (Cursor 版)](skills/microsoft-skillopt-sleep-cursor) | 读取Cursor本地会话日志并通过保留集验证门禁，为Cursor项目技能生成可控优化提案的离线演进技能。 | `MIT` | 19,495 | `PASS_WITH_NOTES` (2026-12-02) | `skills/microsoft-skillopt-sleep-cursor` |
| [SkillOpt-Sleep (Claude Code 版)](skills/skillopt-sleep) | 基于历史Claude Code会话回放与保留集门禁验证，安全演进CLAUDE.md与SKILL.md的离线自优化技能。 | `MIT` | 19,495 | `PASS_WITH_NOTES` (2026-12-02) | `skills/skillopt-sleep` |
| [Skill Builder（Skill Seekers 插件版）](skills/skill-builder) | Skill Seekers 插件技能，自动识别文档、GitHub 仓库、PDF、视频等来源，通过 MCP 服务器或 CLI 回退构建 AI 技能。 | `MIT` | 15,402 | `PASS_WITH_NOTES` (2026-12-02) | `skills/skill-builder` |
| [Skill Seekers 技能构建器](skills/skill-seekers) | 指导智能体使用 Skill Seekers MCP 服务器，将文档站点、GitHub 仓库、PDF 和视频转换为 AI 技能。 | `MIT` | 15,402 | `PASS_WITH_NOTES` (2026-12-02) | `skills/skill-seekers` |
| [PM 技能创建器](skills/pm-skill-creator) | 通过最多 5 轮引导式对话，将产品管理框架或笔记塑造成符合规范的 SKILL.md 技能草稿。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/pm-skill-creator` |
| [Health 智能体配置与可维护性审计](skills/health) | 审计并精简 Claude/Codex/Pi 智能体配置、指令漂移、Hooks/MCP、技能供应链安全与 AI 代码可维护性。 | `MIT` | 7,672 | `PASS_WITH_NOTES` (2026-12-02) | `skills/health` |
| [Automate Me 个人模式技能生成](skills/automate-me) | 从当前工作区对话历史与用户问答中提炼工作习惯，借助 create-skill 与 unslop 生成或更新个人专属 -mode 技能的引导工作流。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/automate-me` |
| [形式化验证技能生成器](skills/create-formal-verification-skill) | 为高风险代码生成项目级形式化验证技能（如 TLA+、模型检测或 SMT 验证器），并用破坏性变体实测拦截效果。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/create-formal-verification-skill` |
| [应用验证技能生成器](skills/create-verification-skill) | 分析代码库并生成包含启动、探活、驱动、取证与清理的项目级验证技能及功能地图，完成后端到端实测交付。 | `MIT` | 5,673 | `PASS` (2026-12-02) | `skills/create-verification-skill` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-education-learning-guides"></a>
#### 🎓 教学引导与学习资源 (2)

_产品新手引导、交互式教程推荐、课程检索与学习资源导航。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Claude Academy 学习指南](skills/academy-guide) | 当用户询问如何学习或使用 Claude 系列产品时，从 Anthropic 官方课程目录匹配并推荐教程、课程与应用案例。 | `Apache-2.0` | 203,366 | `PASS_WITH_NOTES` (2026-12-02) | `skills/academy-guide` |
| [Google 课堂管理](skills/gws-classroom) | 通过 gws CLI 管理 Google 课堂的课程、作业、名册、邀请、评分周期及用户资料。 | `Apache-2.0` | 32,600 | `PASS` (2026-12-02) | `skills/gws-classroom` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-critical-thinking-verification"></a>
#### 🧐 批判性思考与事实验证 (3)

_事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [审慎核查提示 (Discernment Nudge)](skills/discernment-nudge) | 在给出实质性建议或分析后附带 2-3 个具体追问，引导用户核查关键事实、审视推理假设并补充缺失上下文。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/discernment-nudge` |
| [怀疑驱动开发（对抗性验证）](skills/doubt-driven-development) | 针对关键工程决策的独立上下文对抗性审查协议，包含有界收敛循环及需用户明确授权的可选跨模型复核机制。 | `MIT` | 121,920 | `PASS` (2026-12-02) | `skills/doubt-driven-development` |
| [自主调研与证据分级协议](skills/autonomous-investigation) | 面向无人值守 AI 调研的规范协议，包含提问预算、检索计划门禁、Fact/Inference/Assumption 三级证据标注与可对比输出结构。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/autonomous-investigation` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-mcp-server-development"></a>
#### plug MCP 服务器开发 (1)

_专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [MCP 服务器开发与评测指南](skills/mcp-builder) | 指导使用 TypeScript (SDK v1/v2) 或 Python (FastMCP) 设计、实现并评测高质量 MCP 服务器的完整开发指南与评测脚本。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/mcp-builder` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-prompt-engineering-evals"></a>
#### spar 提示词工程与评测优化 (2)

_面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Agent Skill 创建与评测优化器](skills/skill-creator) | 通过结构化评测、盲测对比、HTML 审阅器与触发描述调优，创建、基准测试并持续迭代优化 Agent Skill。 | `Apache-2.0` | 203,366 | `PASS` (2026-12-02) | `skills/skill-creator` |
| [Prompt Master 提示词大师](skills/prompt-master) | 结构化提示词工程技能，按目标 AI 工具匹配 14 套专用模板，强化范围与事实约束并减少无效 Token 消耗。 | `MIT` | 16,511 | `PASS` (2026-12-02) | `skills/prompt-master` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-mobile-app-development"></a>
#### smar 移动应用开发 (22)

_iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Expo 与 React Native 移动端动效](skills/animate-expo) | 基于 Reanimated、Gesture Handler、Expo Router 与触觉反馈，在 UI 线程实现 60–120fps 的原生级移动端动效与手势交互。 | `MIT` | 61,969 | `PASS` (2026-12-02) | `skills/animate-expo` |
| [React Native 与 Expo 最佳实践](skills/react-native-skills) | 面向 React Native 与 Expo 应用的性能与工程指南，涵盖 FlashList 虚拟列表、Reanimated 动画、原生导航与 UI 优化。 | `NOASSERTION` | 35,322 | `PASS_WITH_NOTES` (2026-12-02) | `skills/react-native-skills` |
| [Appllama 移动应用界面设计技能](skills/appllama-app-design-skill) | 指导构建原生质感的 Expo / React Native 移动应用界面，涵盖 Apple HIG 规范、语义化配色、Reanimated 动效与模拟器全流程录制验收。 | `MIT` | 5,747 | `PASS` (2026-12-02) | `skills/appllama-app-design-skill` |
| [Appllama 使用指南](skills/appllama-usage) | 指导使用 Appllama MCP 研究高收入移动应用的界面、流程与 UI 元素，并将设计模式转化为移动应用构建实践。 | `MIT` | 5,747 | `PASS` (2026-12-02) | `skills/appllama-usage` |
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
#### acti 监控与可观测性 (2)

_应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google Workspace 管理审计报告 (gws)](skills/gws-admin-reports) | 通过 gws CLI 调用 Google Workspace Admin SDK 查询活动审计日志、用量报告及管理推送通道的技能。 | `Apache-2.0` | 32,600 | `PASS_WITH_NOTES` (2026-12-02) | `skills/gws-admin-reports` |
| [EAS Observe 可观测性](skills/eas-observe) | 为 Expo 项目接入 expo-observe，并通过 EAS CLI 查询启动、路由、自定义事件、报错与网络链路追踪数据。 | `MIT` | 4,278 | `PASS` (2026-12-02) | `skills/eas-observe` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-payment-ecommerce"></a>
#### cred 支付与电商交易 (17)

_支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [亚马逊商品详情页竞品分析技能](skills/amazon-listing-competitor-analysis-skill) | 通过 BrowserAct API 按 ASIN 提取亚马逊竞品详情页数据，并生成 SEO、文案、视觉与评论差距及机会洞察。 | `MIT` | 6,454 | `PASS` (2026-12-02) | `skills/amazon-listing-competitor-analysis-skill` |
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

<a id="skills-marketing-advertising"></a>
#### mega 营销与广告投放 (1)

_付费广告创意策划、投放策略、营销文案及效果营销工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [广告创意策划与制作（Ad Creative）](skills/ad-creative) | 面向 Google、Meta、LinkedIn 与 TikTok 的效果广告创意技能，提供基于真实素材的文案工作流、图文/短视频规格及离线 HTML 审核页模板。 | `MIT` | 63,864 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ad-creative` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-digital-marketing-growth"></a>
#### 📣 数字营销与增长运营 (3)

_付费广告投放、联合营销合作、客户留存、流失挽回及增长策略运营。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [付费广告投放与优化 (Paid Ads)](skills/ads) | 规划、审计并优化 Google、Meta 与 LinkedIn 付费广告，内置回本周期测算、RSA 规范及账户操作护栏。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/ads` |
| [客户流失挽回与留存 (Churn Prevention)](skills/churn-prevention) | 设计取消流程、退出问卷、动态挽留优惠、健康度评分与失败扣款催收策略，降低 SaaS 主动与被动流失。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/churn-prevention` |
| [联合营销合作 (Co-Marketing)](skills/co-marketing) | 帮助 SaaS 团队筛选联合营销伙伴、评估受众重叠与合作模式，并规划联合内容、网络研讨会及合作协议。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/co-marketing` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-seo-search-marketing"></a>
#### 🧭 搜索引擎与 AI/应用商店优化 (6)

_搜索引擎优化、AI 回答引用可见性（AEO/GEO）以及应用商店列表优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [AI 搜索优化 (AI SEO / AEO·GEO)](skills/ai-seo) | 优化网站结构与内容，提升品牌在 ChatGPT、Perplexity 和 Google AI Overviews 等 AI 回答中的引用与推荐率。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/ai-seo` |
| [应用商店优化审计 (ASO Audit)](skills/aso) | 审计并优化 Apple App Store 与 Google Play 应用页，涵盖标题、关键词、截图视觉、评分与竞品对比。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/aso` |
| [AI 搜索可见度分析（GEO/AEO）](skills/ai-visibility) | 基于 GA4 真实引荐流量与 GSC 数据，分析来自 ChatGPT、Perplexity、Claude 和 Gemini 的访问趋势与被引用页面。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ai-visibility` |
| [外链档案与竞品差距诊断](skills/backlink-check) | 结合 DataForSEO、Ahrefs 或 Semrush 与 GA4 数据，分析域名外链结构、引用域权重、锚文本分布及竞品外链差距。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/backlink-check` |
| [竞品关键词差距分析](skills/competitor-gap) | 将 DataForSEO、Ahrefs 或 Semrush 的竞品自然排名数据与自有 Google Search Console 数据对比，挖掘高价值内容缺口。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/competitor-gap` |
| [基于 SERP 的 SEO 内容大纲生成](skills/content-brief) | 结合实时 Google 搜索首页结构、Google Ads 关键词热度与 Search Console 已有页面数据，生成可落地的 SEO 内容大纲。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/content-brief` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-marketing-analytics"></a>
#### 📈 营销分析与归因追踪 (2)

_事件埋点规划、GA4/GTM/PostHog 追踪实施、UTM 规范治理及营销归因建模。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [营销与埋点分析 (Analytics)](skills/analytics) | 面向 GA4、GTM、Mixpanel、PostHog 规划与审计事件追踪方案，规范 UTM 命名及数据口径。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/analytics` |
| [营销归因分析 (Attribution)](skills/attribution) | 对比多触点归因模型、MMM 与增量实验，结合自报归因与一方身份串联，厘清各渠道真实收入贡献。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/attribution` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-marketing-growth"></a>
#### tren 营销与增长运营 (3)

_涵盖 B2B 冷启动外联、社区增长、竞品情报分析、SEO 优化、文案撰写与增长营销的工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [B2B 冷启动开发信与外联邮件](skills/cold-email) | 撰写自然真实的 B2B 冷启动开发信、跟进序列及回复处理流程，涵盖发信域名预热、送达率优化与合规检查。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/cold-email` |
| [社区营销与增长策略](skills/community-marketing) | 在 Discord、Slack 或论坛中设计、启动并运营线上社区，涵盖成员激活、品牌大使计划与社区健康度指标。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/community-marketing` |
| [竞品画像与市场情报分析](skills/competitor-profiling) | 结合网页抓取与 SEO/市场数据生成结构化竞品档案，严格区分客观观察事实与主观推论。 | `MIT` | 63,864 | `PASS` (2026-12-02) | `skills/competitor-profiling` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-personal-productivity"></a>
#### chec 个人效率与专注辅助 (1)

_认知无障碍、ADHD 友好排版、专注力辅助与个人任务执行工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [ADHD 友好型行动优先输出模式](skills/i-have-adhd) | 针对 ADHD 阅读者优化回复结构：首行直给下一步行动、分步编号、具体耗时估算、每轮重申进度并剔除客套废话。 | `MIT` | 63,401 | `PASS` (2026-12-02) | `skills/i-have-adhd` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-backend-api-development"></a>
#### serv 后端与 API 开发 (4)

_后端服务脚手架、REST/GraphQL API 设计、路由校验与服务端框架实践。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [API 设计原则（REST 与 GraphQL）](skills/api-design-principles) | 涵盖资源建模、分页过滤、DataLoader、版本演进、错误处理及 FastAPI 模板的 REST 与 GraphQL API 设计指南。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/api-design-principles` |
| [FastAPI 项目模板](skills/fastapi-templates) | 提供基于异步 SQLAlchemy、依赖注入、JWT/Argon2 认证与 pytest 测试夹具的生产级 FastAPI 项目模板。 | `MIT` | 43,128 | `PASS` (2026-12-02) | `skills/fastapi-templates` |
| [C# 开发工程师](skills/csharp-developer) | 使用 .NET 10+ 构建 ASP.NET Core Minimal API、Entity Framework Core、Blazor 应用，落实异步取消与 Span<T> 性能优化。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/csharp-developer` |
| [Replica 后端与接口工程实现](skills/replica-backend) | 指导应用克隆的后端实现，涵盖身份认证、数据库迁移、行级权限控制、Stripe Webhook、事务邮件、后台任务与安全检查清单。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-backend` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-product-management"></a>
#### comp 产品管理与战略 (3)

_产品战略规划、PRD 撰写、OKR 制定、JTBD 需求洞察与产品全周期执行。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [团队 OKR 头脑风暴](skills/brainstorm-okrs) | 围绕公司战略构思三套团队级 OKR 方案，包含定性目标、可量化关键结果及战略依据说明。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/brainstorm-okrs` |
| [创建产品需求文档 (PRD)](skills/create-prd) | 生成结构精炼、可支撑决策的八段式 PRD 文档，涵盖市场细分、六要素 JTBD 价值主张、OKR 与发布范围。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/create-prd` |
| [JTBD 任务故事编写](skills/job-stories) | 按照“当[情境]时，我希望[动机]，以便[结果]”格式编写 JTBD 任务故事，并配套可衡量的验收标准。 | `MIT` | 28,445 | `PASS` (2026-12-02) | `skills/job-stories` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-os-system-utilities"></a>
#### hard 系统工具与磁盘维护 (1)

_本地操作系统诊断、磁盘存储分析、缓存清理与桌面环境维护工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [磁盘存储分析与清理助手](skills/storage-analyzer) | 跨平台只读磁盘占用扫描工具，生成红黄绿三级清理建议的交互式HTML报告并支持带安全白名单的本地清理服务。 | `MIT` | 22,746 | `PASS_WITH_NOTES` (2026-12-02) | `skills/storage-analyzer` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-social-media-marketing"></a>
#### shar 社交媒体与内容分发 (35)

_社交媒体账号管理、视频与图文发布、定时排期及创作者内容分发工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [支付宝生活号视频发布](skills/alipay-upload) | 调用 social-auto-upload 的 sau alipay CLI 登录支付宝生活号、检查账号状态并发布视频，支持封面与合集配置。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/alipay-upload` |
| [百家号视频发布](skills/baijiahao-upload) | 通过 sau baijiahao CLI 登录百度百家号、校验会话并发布视频，支持封面与已有合集设置。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/baijiahao-upload` |
| [Bilibili 视频发布](skills/bilibili-upload) | 通过 sau bilibili CLI 完成哔哩哔哩账号校验与视频上传（支持分区、标签及定时发布），运行时由 CLI 自动准备 biliup。 | `MIT` | 17,180 | `PASS_WITH_NOTES` (2026-12-02) | `skills/bilibili-upload` |
| [大鱼号视频与文章发布](skills/dayu-upload) | 通过 sau dayu CLI 完成大鱼号登录校验、视频与 HTML/Markdown/TXT 文章的立即或定时发布，支持预检查与结果核验。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/dayu-upload` |
| [抖音视频与图文发布](skills/douyin-upload) | 调用 sau douyin CLI 完成抖音扫码登录、Cookie 校验以及视频和图文（最多 35 张图）的立即或定时发布。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/douyin-upload` |
| [Facebook 个人主页发布](skills/facebook-upload) | 通过 sau CLI 管理 Facebook 个人主页登录、立即发布视频或图文、核验原作品及移入垃圾箱或永久删除。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/facebook-upload` |
| [虎扑视频发布](skills/hupu-upload) | 使用 sau hupu CLI 登录虎扑、检查账号状态并发布带封面、标签和简介的视频作品。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/hupu-upload` |
| [Instagram 视频与图文发布](skills/instagram-upload) | 通过 sau CLI 在 Instagram 独立网页登录、立即发布 Reels 或单图/轮播图文、核验作品并移至最近删除。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/instagram-upload` |
| [快手视频与图文发布](skills/kuaishou-upload) | 通过 sau CLI 完成快手账号登录、Cookie 校验，以及视频和图文的立即发布或定时发布。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/kuaishou-upload` |
| [Facebook Page 发布与排期](skills/meta-upload) | 通过 sau CLI 登录 Facebook Page，立即或按北京时间排期发布视频与图文，并核验或删除作品。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/meta-upload` |
| [social-auto-upload 多平台发布总入口](skills/social-auto-upload) | 为 social-auto-upload 提供总入口，按用户指定的平台和内容类型路由至对应发布流程并校验前置状态。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/social-auto-upload` |
| [微信视频号发布](skills/tencent-upload) | 通过 sau tencent CLI 登录微信视频号并执行视频立即发布、定时发布或保存草稿。 | `MIT` | 17,180 | `PASS` (2026-12-02) | `skills/tencent-upload` |
| [广告库拆解分析](skills/ad-library-teardown) | 分析 Meta、Google 和 LinkedIn 的在投公开广告，提取竞品的营销话术、开头钩子、优惠方案、CTA、视频字幕及广告测试创意。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ad-library-teardown` |
| [受众画像与匹配度调研](skills/audience-research) | 结合公开主页指标、TikTok 受众人口统计、地域语言信号、评论及内容契合度，评估创作者或品牌的受众匹配与合作价值。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/audience-research` |
| [评论挖掘与用户原声分析](skills/comment-mining) | 挖掘 TikTok、YouTube、Instagram、Facebook、Reddit 和 Rumble 公开评论中的用户提问、异议、痛点、购买意向与原声洞察。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/comment-mining` |
| [竞品社媒策略调研](skills/competitor-social-research) | 跨主流社媒平台对比竞品账号的发布频率、爆款内容、表现形式与选题空白，输出可落地的社媒竞争策略简报。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/competitor-social-research` |
| [社媒内容二次创作与改写](skills/content-repurposing) | 将社媒视频、逐字稿与账号调研提炼为 LinkedIn 帖文、X 长推文、短视频脚本、新闻通讯及内容排期表。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/content-repurposing` |
| [创作者主页深度拆解](skills/creator-profile-teardown) | 拆解创作者或品牌社媒账号的定位、内容支柱、爆款帖子、开头钩子与形式套路，提炼可复用的测试方案。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/creator-profile-teardown` |
| [达人发掘与建联筛选](skills/influencer-prospecting) | 基于 TikTok、Instagram 和 YouTube 公开数据挖掘垂直领域创作者与分销达人，完成多维评分并导出可建联 CSV 名单。 | `MIT` | 8,549 | `PASS_WITH_NOTES` (2026-12-02) | `skills/influencer-prospecting` |
| [爆款异常帖挖掘助手](skills/outlier-post-finder) | 跨 TikTok、Instagram、YouTube、X 和 LinkedIn 识别大幅超越账号基线的爆款内容，并提炼可复用的钩子与内容模式。 | `MIT` | 8,549 | `PASS` (2026-12-02) | `skills/outlier-post-finder` |
| [产品需求与痛点调研](skills/product-demand-research) | 挖掘 Reddit、TikTok 和 YouTube 的帖子、评论与视频字幕，验证产品创意、梳理用户痛点与异议，并提炼真实客户原声。 | `MIT` | 8,549 | `PASS` (2026-12-02) | `skills/product-demand-research` |
| [社媒舆情监听简报](skills/social-listening-brief) | 跨 Reddit、TikTok、YouTube 与 LinkedIn 收集公开社媒讨论，生成包含主题聚类、情绪 caveats 与重点帖子的舆情简报。 | `MIT` | 8,549 | `PASS` (2026-12-02) | `skills/social-listening-brief` |
| [视频口播字幕洞察](skills/transcript-intelligence) | 从 TikTok、Instagram、YouTube、Facebook、X、LinkedIn 和 Reddit 视频字幕中提炼开头钩子、核心观点、金句与可复用内容素材。 | `MIT` | 8,549 | `PASS` (2026-12-02) | `skills/transcript-intelligence` |
| [LinkedIn 评论与转发草稿技能](skills/linkedin-comment-drafter) | 根据帖子 URL 使用 7 套互动模板与去 AI 味规则起草符合个人语气的 LinkedIn 评论和转发文案，并在人工确认后发布。 | `MIT` | 6,346 | `PASS` (2026-12-02) | `skills/linkedin-comment-drafter` |
| [LinkedIn 内容规划师](skills/linkedin-content-planner) | 根据主题和目标受众生成包含支柱配比、钩子公式、互动目标、发布时间与每日评论对象的 7 天 LinkedIn 内容计划。 | `MIT` | 6,346 | `PASS` (2026-12-02) | `skills/linkedin-content-planner` |
| [LinkedIn 员工品牌传播规划技能](skills/linkedin-employee-advocacy) | 为营销或销售团队搭建 LinkedIn 员工传播计划，涵盖 14 天启动方案、发布节奏基准、品牌合规 SLA 与 ROI 指标。 | `MIT` | 6,346 | `PASS` (2026-12-02) | `skills/linkedin-employee-advocacy` |
| [LinkedIn 互动受众分析技能](skills/linkedin-engager-analytics) | 通过 Apify 拉取帖子点赞和评论用户，按 ICP 匹配度分层并生成跟进与触达行动清单。 | `MIT` | 6,346 | `PASS` (2026-12-02) | `skills/linkedin-engager-analytics` |
| [LinkedIn 爆款钩子拆解技能](skills/linkedin-hook-extractor) | 逆向拆解爆款 LinkedIn 帖子 URL，识别 20 套 2026 标准钩子公式、结构逻辑并生成可复用槽位模板。 | `MIT` | 6,346 | `PASS` (2026-12-02) | `skills/linkedin-hook-extractor` |
| [LinkedIn 去 AI 味润色助手](skills/linkedin-humanizer) | 重写并审计 LinkedIn 帖子与评论以消除 AI 写作痕迹，按段落密度校准表达节奏，支持个人文风基准管理与多检测器分歧测试。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-humanizer` |
| [LinkedIn 素材访谈助手](skills/linkedin-interviewer) | 通过结构化访谈沉淀真实数据、转折点与核心观点至个人故事库，或提炼单篇 LinkedIn 帖子骨架供写作复用。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-interviewer` |
| [LinkedIn 帖子撰写助手](skills/linkedin-post-writer) | 基于 20 种高互动开头公式与创始人视角撰写 LinkedIn 长文，支持信源核验、独立评审与人工确认后发布。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-post-writer` |
| [LinkedIn 主页优化助手](skills/linkedin-profile-optimizer) | 按 9 项标准全面审计并重写 LinkedIn 个人主页的头衔、简介、精选区、经历与技能，提升访客转化率与邀约效果。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-profile-optimizer` |
| [LinkedIn 评论回复助手](skills/linkedin-reply-handler) | 支持单条评论回复与整帖评论串批量处理，自动适配 LinkedIn 两级折叠 URN、过滤低价值评论并在人工确认后发布。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-reply-handler` |
| [LinkedIn 多平台内容改写助手](skills/linkedin-repurposer) | 将推文、长串、YouTube 脚本、博客或通讯内容重构为原生 LinkedIn 帖子，适配折叠前钩子、排版留白并去除 AI 痕迹。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-repurposer` |
| [LinkedIn 营销技能套件](skills/linkedin-skills) | 包含 12 个 LinkedIn 营销技能的合集，支持在人工审批门禁下完成内容起草、去 AI 味润色、排期规划与发布。 | `MIT` | 6,346 | `PASS_WITH_NOTES` (2026-12-02) | `skills/linkedin-skills` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-cli-terminal-tooling"></a>
#### term CLI 与终端工具开发 (1)

_命令行框架、终端交互界面、参数解析、Shell 自动补全及跨平台 CLI 应用开发。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CLI 开发专家](skills/cli-developer) | 基于 Node.js、Python 与 Go 构建跨平台命令行工具，涵盖参数解析、交互提示、进度条及 Shell 自动补全。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/cli-developer` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-systems-programming"></a>
#### cpu 系统编程与原生开发 (1)

_底层系统编程、现代 C/C++ 与原生代码开发、内存管理、SIMD 优化、并发编程及原生构建工具链。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [C++ 高级工程师](skills/cpp-pro) | 使用现代 C++20/23（Concepts、Ranges、协程、RAII、SIMD、无锁并发与 CMake 工具链）编写并优化高性能应用。 | `MIT` | 12,575 | `PASS` (2026-12-02) | `skills/cpp-pro` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-penetration-testing"></a>
#### shie 渗透测试与红队评估 (3)

_授权渗透测试、红队评估方法论、攻防演练工具手册与对抗模拟。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Active Directory 红队渗透方法论](skills/offensive-active-directory) | 覆盖 BloodHound 侦察、Kerberoasting、委派滥用、ADCS ESC1-ESC15 与横向移动的授权域渗透评估指南。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-active-directory` |
| [API 业务逻辑渗透测试方法论](skills/offensive-api-abuse) | 涵盖业务逻辑绕过、GraphQL 批量爆破、Webhook SSRF、竞态条件与 JWT 篡改的授权 API 安全评估指南。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-api-abuse` |
| [NetExec (nxc) 渗透参考手册](skills/offensive-netexec) | 面向授权域安全评估的 NetExec (nxc) 命令参考手册，覆盖 SMB、LDAP、WinRM、MSSQL、SSH、RDP 协议及模块用法。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-netexec` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-penetration-testing-red-team"></a>
#### shie 渗透测试与红队评估 (5)

_红队评估、渗透测试剧本、攻击面枚举及授权对抗演练方法论。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CI/CD 流水线红队安全评估](skills/offensive-cicd-pipeline) | 覆盖 GitHub Actions、Jenkins、GitLab CI 与 Azure DevOps 的 CI/CD 流水线红队渗透评估方法论，含 MITRE ATT&CK 映射与防御检测建议。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-cicd-pipeline` |
| [CI/CD 凭据与密钥暴露红队评估](skills/offensive-cicd-secrets) | 针对环境变量、Vault、云密钥管理、OIDC 联合身份、构建日志与缓存的 CI/CD 凭据安全评估红队方法论及防御指南。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-cicd-secrets` |
| [云环境（AWS/Azure/GCP）红队渗透评估方法论](skills/offensive-cloud) | 覆盖 AWS、Azure 与 GCP 的云安全红队测试方法论，涵盖身份探测、IAM 权限提升、IMDS、数据暴露与云安全态势评估工具。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-cloud` |
| [容器逃逸与隔离突破红队评估](skills/offensive-container-escape) | 针对 Docker、containerd 与 Podman 容器隔离的红队评估方法论，涵盖特权挂载、套接字暴露、Linux Capabilities、cgroup 与运行时 CVE。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-container-escape` |
| [Kubernetes 集群红队渗透评估](skills/offensive-k8s-attacks) | 覆盖 Pod 枚举、RBAC 缺陷、kubelet API、hostPath/hostPID 逃逸、etcd 密钥、云 IMDS 及集群防御检测的 Kubernetes 渗透测试指南。 | `MIT` | 11,796 | `PASS_WITH_NOTES` (2026-12-02) | `skills/offensive-k8s-attacks` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-product-marketing-launch"></a>
#### rock 产品定位、品牌与上线发布 (3)

_用户反馈调研、产品定位、命名与品牌重塑、定价策略、着陆页及应用商店上线发布工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Replica Brand（命名与品牌重塑）](skills/replica-brand) | 提供应用命名、商标与域名筛查、配色替换、Logo简报、品牌语调指南及代码库残留品牌扫描工具，确保产品彻底去原品牌化。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-brand` |
| [Replica Entrepreneur（用户评价洞察与定位）](skills/replica-entrepreneur) | 基于带真实链接的公开用户评价进行主题加权排序，提炼痛点、缺失功能与差异化定位方案，严禁编造评价或违规爬虫。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-entrepreneur` |
| [Replica Launch（上线营销与应用商店检查）](skills/replica-launch) | 制定产品上线计划、定位导向着陆页与定价策略，并提供检查 App Store / Google Play 字数限制与合规风险的清单校验脚本。 | `MIT` | 11,165 | `PASS` (2026-12-02) | `skills/replica-launch` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-career-education-advising"></a>
#### grad 升学与职业规划 (1)

_高考志愿、专业选择、考研深造与务实职业路径规划建议。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [张雪峰思维框架（升学与职业规划）](skills/zhangxuefeng-skill) | 基于张雪峰公开著述与访谈提炼5大心智模型与8条决策启发式，用于高考志愿、考研及职业路径的实用主义分析。 | `MIT` | 10,851 | `PASS_WITH_NOTES` (2026-12-02) | `skills/zhangxuefeng-skill` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-seo-growth-marketing"></a>
#### Sear SEO 与增长营销 (4)

_关键词研究、排名追踪、技术 SEO 审计、Search Console 数据分析及自然搜索与付费广告协同优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [关键词研究](skills/keyword-research) | 结合 Google Ads 搜索量与 CPC、Search Console 现有排名及 DataForSEO 搜索意图数据，构建高优先级内容集群的关键词研究工作流。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/keyword-research` |
| [排名追踪](skills/rank-tracking) | 基于 Google Search Console 真实数据对比两个时间窗口的关键词与页面排名变化，识别上升、下滑、新增及流失流量的查询。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/rank-tracking` |
| [SEO 站点审计](skills/seo-audit) | 基于 Google Search Console 与 GA4 真实数据开展全站 SEO 审计，定位索引异常、流量衰退页面、低点击率及关键词内耗问题。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/seo-audit` |
| [SEO 与广告重叠分析](skills/seo-vs-ads) | 交叉比对 Google Ads 搜索词与 Search Console 自然排名，识别重复付费点击、无效广告支出及自然流量内容缺口。 | `MIT` | 10,768 | `PASS_WITH_NOTES` (2026-12-02) | `skills/seo-vs-ads` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-creative-writing-fiction"></a>
#### book 小说创作与故事写作 (8)

_网络小说与虚构文学创作、文本润色去AI味、剧情人物追踪及叙事结构分析。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Story 网文写作工具箱主入口](skills/story) | 网络小说创作主路由与本地工作台服务，自动分发长短篇写作、扫榜拆文、去AI味、审稿与封面任务，并提供环回Web编辑器。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story` |
| [Story Deslop 网文去AI味](skills/story-deslop) | 从表达、用笔与故事因果三层诊断并修复网文中的AI套路词、模型退化与标点异常，保留作者文风与既有剧情。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-deslop` |
| [Story Import 逆向导入已有小说](skills/story-import) | 将已写好的半成品或完本小说反向解析为标准长/短篇写作工程，生成设定、卷纲细纲与伏笔追踪状态以便无缝续写。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-import` |
| [Story Long Analyze 长篇网文拆文](skills/story-long-analyze) | 长篇小说结构化拆解管线，完成章节索引、黄金三章体检、逐章摘要、节奏与情绪模块提取、人设分析及人物关系图生成。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-long-analyze` |
| [长篇网文写作 (story-long-write)](skills/story-long-write) | 支持长篇网文立项定设定、卷纲细纲规划、日更连载写作、伏笔追踪与去AI味体检的完整创作技能。 | `MIT` | 9,064 | `PASS_WITH_NOTES` (2026-12-02) | `skills/story-long-write` |
| [小说发布资料准备 (story-publish)](skills/story-publish) | 整理网文作品书名、笔名、分类、标签与简介为平台建书表单草案，并提供只读格式与候选项校验脚本。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-publish` |
| [小说多视角审查 (story-review)](skills/story-review) | 对网文原稿进行多视角对抗式审查，结合平台标准与确定性脚本检测AI腔、文本退化与标点问题。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-review` |
| [短篇网文拆文 (story-short-analyze)](skills/story-short-analyze) | 系统拆解商业短篇网文的故事核、五段节奏、付费卡点与竖屏网感，结合实测脚本产出拆文报告与手法模板。 | `MIT` | 9,064 | `PASS` (2026-12-02) | `skills/story-short-analyze` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-digital-marketing-ads"></a>
#### 📣 数字营销与广告投放 (12)

_面向 Google、Meta 等效果营销平台的广告账户结构审计、广告文案变体生成、附加信息核查与 A/B 测试分析。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [A/B 测试统计分析器](skills/ab-test-analyzer) | 提供 A/B 测试样本量计算、Z 值/p 值/置信区间显著性检验、实验有效性核查与人群细分分析。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ab-test-analyzer` |
| [A/B 测试设计与分析（Google + Meta）](skills/ab-test-setup-and-analysis) | 为 Google 与 Meta 广告、受众及落地页设计严谨的对比实验，规划样本量并监控统计显著性。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ab-test-setup-and-analysis` |
| [广告账户结构审计（Google + Meta）](skills/account-structure-review) | 对照业务目标与预算评估 Google 和 Meta 广告系列结构，识别过度拆分、预算碎片化与受众重叠并提供整合方案。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/account-structure-review` |
| [广告文案变体生成器（Google + Meta）](skills/ad-copy-variant-generator) | 分析高转化 Google 与 Meta 广告的钩子、正文和 CTA 制胜要素，生成结构化可测试的 A/B 广告文案变体。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ad-copy-variant-generator` |
| [Google 广告附加信息审计](skills/ad-extension-audit) | 全面审查 Google 广告附加链接、宣传信息与结构化摘要，识别缺失、过期或低效素材并结合落地页生成替换文案。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ad-extension-audit` |
| [多渠道广告预算分配器](skills/ad-spend-allocator) | 基于 MER、边际 ROAS、收益递减信号和 70-20-10 分配框架，优化 Google、Meta 与 TikTok 等多渠道广告预算分配。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ad-spend-allocator` |
| [AI 可见性审计](skills/ai-visibility-audit) | 通过 30-50 个买家提示词评估品牌在 ChatGPT、Claude、Gemini 和 Perplexity 回答中的露出率、引用来源与差距优先级。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/ai-visibility-audit` |
| [广告投放异常检测](skills/anomaly-detection) | 对比滚动基线识别 Google 和 Meta 广告中的 CPC 飙升、转化率骤降、消耗激增及 CTR 异常，并定位潜在原因。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/anomaly-detection` |
| [归因模型对比分析](skills/attribution-model-comparison) | 将 Google 与 Meta 广告转化数据置于末次点击、首次点击、线性、时间衰减等归因模型下横向对比，指导预算调整。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/attribution-model-comparison` |
| [Meta 广告受众重叠分析](skills/audience-overlap-analysis) | 分析 Meta 广告组定向设置，识别受众重叠、内部竞价内耗与 CPM 虚高，并给出整合及排除策略。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/audience-overlap-analysis` |
| [Google 广告出价策略建议](skills/bid-strategy-recommendations) | 评估 Google Ads 各广告系列的转化量、CPA 稳定性与竞价动态，针对性推荐出价策略及平滑切换方案。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/bid-strategy-recommendations` |
| [AI 品牌回答监控](skills/brand-answer-monitoring) | 持续追踪 AI 助手对品牌的描述变化，对比每周结果以发现过时或错误表述，溯源出处并起草修正方案。 | `NOASSERTION` | 8,560 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brand-answer-monitoring` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-product-management-discovery"></a>
#### 🧭 产品管理与探索验证 (5)

_产品探索、Lean UX、假设验证、风险评估、竞品战斗卡与轻量验证实验工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [竞品战斗卡构建器](skills/battle-card-builder) | 基于公开证据编写带来源与标签的竞品战斗卡，包含陷阱提问与禁说清单。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/battle-card-builder` |
| [降风险度量顾问](skills/derisk-measurement-advisor) | 基于内部 DUFV 与外部 PESTEL 十个维度扫描产品或 AI 创意风险，并分级为立即行动或持续跟踪。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/derisk-measurement-advisor` |
| [史诗假设框架](skills/epic-hypothesis) | 将产品史诗转化为可证伪的 If/Then 假设，并设计轻量探索实验与可量化验证指标。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/epic-hypothesis` |
| [精益 UX 画布](skills/lean-ux-canvas) | 引导完成八宫格 Lean UX Canvas v2 工作坊，梳理业务问题、暴露核心假设并设计最小验证实验。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/lean-ux-canvas` |
| [生命力探针 (PoL Probe)](skills/pol-probe) | 在构建 MVP 之前设计轻量、可弃置的 Proof of Life (PoL) 探针实验，低成本证伪高风险产品假设。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/pol-probe` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-product-management-strategy"></a>
#### targ 产品管理与战略 (4)

_产品定位、假设验证、发现画布、风险评估与商业化策略等产品管理框架。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [PoL 验证探针顾问](skills/pol-probe-advisor) | 根据产品假设、核心风险与可用资源，匹配成本最低且能暴露真实风险的 5 类 Proof of Life (PoL) 验证探针。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/pol-probe-advisor` |
| [产品定位陈述生成器](skills/positioning-statement) | 基于杰弗里·摩尔框架生成产品定位陈述，清晰界定目标客户、未被满足的需求、产品品类、核心收益与差异化优势。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/positioning-statement` |
| [产品定位工作坊](skills/positioning-workshop) | 通过结构化的互动提问引导梳理目标客户、痛点需求、产品品类、核心收益与竞争差异化，输出完整产品定位陈述。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/positioning-workshop` |
| [AI 产品推荐画布](skills/recommendation-canvas) | 从商业与用户结果、问题定义、解决方案假设、定位、PESTEL 风险及 SMART 指标等维度评估 AI 产品构想并形成立项建议。 | `NOASSERTION` | 8,220 | `PASS_WITH_NOTES` (2026-12-02) | `skills/recommendation-canvas` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-startup-business-strategy"></a>
#### brie 创业评估与商业策略 (1)

_商业创意压力测试、市场定位、定价策略、竞品分析与创业冷启动规划。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [创业董事会压力测试](skills/founder-board) | 调度三个子智能体分别从报价、垄断与产品三大公开框架评估创业点子，输出致命风险清单、附加条件与表决结论。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-board` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-marketing-brand-growth"></a>
#### mega 营销与品牌增长 (2)

_品牌识别、市场定位、营销活动策划、广告钩子与获客渠道规划。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Founder Brand（品牌命名与视觉定位）](skills/founder-brand) | 结合商标与域名检索完成品牌命名，撰写入心承诺与标语，并输出与市场定位一致的视觉识别设计简报。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-brand` |
| [Founder Marketing（营销定位与获客方案）](skills/founder-marketing) | 基于消费者面板与竞品证据制定品牌定位、获客渠道、含 10 条核心钩子的 30 天首发活动及获客成本预算上限。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-marketing` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-startup-business-validation"></a>
#### rock 创业与商业验证 (4)

_市场空白分析、客户需求验证、产品方案设计与上市启动规划。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Founder Competitors（竞品调研与市场空白分析）](skills/founder-competitors) | 仅基于公开来源梳理直接、间接竞品与替代方案，附链接统计用户痛点并定位可切入的市场空白。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-competitors` |
| [Founder Consumer（模拟消费者需求验证面板）](skills/founder-consumer) | 按目标客群与购买行为生成 20 至 100 个模拟买家智能体，批量测试核心异议、购买转化率及价格接受区间。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-consumer` |
| [Founder Launch（上市启动与排期计划）](skills/founder-launch) | 从低成本真实验证测试出发，制定含关键路径的倒计时排期、开业当日执行表及首 30 天复盘指标。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-launch` |
| [Founder Offer（高价值方案设计与复测）](skills/founder-offer) | 将买家异议转化为经过成本核算的高价值产品方案（赠品、保障与价值公式评分），并用消费者面板复测转化提升。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-offer` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-business-strategy-ops"></a>
#### brie 商业策略与运营规划 (3)

_商业计划编制、首日运营流程、SOP、供应商寻源、定价策略与单位经济效益综合分析。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Founder Ops（首日运营规划）](skills/founder-ops) | 制定创业首日运营方案：涵盖每日流程、供应商与报价、排班、标准作业程序（SOP）、最小工具栈、证照清单与风险登记册。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-ops` |
| [Founder Plan（商业计划汇编）](skills/founder-plan) | 将各 founder 技能产出汇编为完整商业计划、执行摘要与一页纸简报，并通过 compile.py 基于数据自动计算盈利结论。 | `MIT` | 5,664 | `PASS_WITH_NOTES` (2026-12-02) | `skills/founder-plan` |
| [Founder Pricing（定价策略分析）](skills/founder-pricing) | 结合 Van Westendorp 价格敏感度分析、竞品定价对标与单位经济效益测算，制定合理价格带、分级方案与上线测试优惠。 | `MIT` | 5,664 | `PASS` (2026-12-02) | `skills/founder-pricing` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<details>
<summary>更多已注册的细分领域分类（待收录 37 个，点击展开 / 欢迎推荐）</summary>

新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)。

- 🎙️ **音频语音与音乐处理** (`audio-speech-music`) — 语音转写、语音合成（TTS）、播客剪辑与音频处理工具。
- fold **本地文件系统操作** (`local-filesystem-ops`) — 受目录权限约束的本地文件系统读写、文本编辑、目录遍历与文件管理工具。
- brai **智能体记忆与知识图谱** (`agent-memory-context`) — 持久化 AI 助手记忆、知识图谱、实体关系存储与跨会话上下文保持工具。
- Cloc **时间与时区工具** (`time-timezone-utilities`) — 提供当前时间查询、日期时间计算及 IANA 时区转换工具。
- bina **逆向工程与二进制分析** (`reverse-engineering`) — 原生可执行文件的反汇编、反编译、固件分析、调试与二进制逆向工程工作流。
- cpu **EDA 与 PCB 设计** (`eda-pcb-design`) — 电子设计自动化（EDA）、原理图绘制、PCB 布局布线、DRC/ERC 验证与硬件 CAD 工作流。
- scal **法律法规与判例检索** (`legal-research-law`) — 法律法规检索、判例查询、合规研究及法律条文引用核验工作流。
- trai **出行与交通票务** (`travel-transportation`) — 铁路、航班与公共交通时刻表、余票查询、换乘规划及出行检索工具。
- 🎮 **游戏引擎与 3D 开发** (`game-engine-3d-dev`) — 面向 Unreal Engine、Unity 等游戏引擎的 3D 场景编辑、蓝图脚本编排与编辑器自动化插件工具。
- Game **游戏开发与 3D 引擎** (`game-development`) — 游戏引擎集成、场景与资产自动化、材质着色器管线及交互式 3D 运行时开发工具。
- calc **科学计算与工程仿真** (`scientific-engineering-computing`) — 科学计算、数值仿真、MATLAB/Simulink 自动化与工程计算工具。
- land **政府与公共开放数据** (`government-public-data`) — 政府开放数据、立法司法公开、政务透明、人口统计与公共部门 API。
- spar **多模态媒体生成** (`multimodal-media-generation`) — 融合语音合成、声音克隆、图像生成与视频创作的多模态媒体生成服务与工具。
- home **智能家居、物联网与网络硬件** (`smart-home-iot`) — 智能家居自动化、物联网设备中枢、安防门禁控制与本地网络硬件管理。
- glob **开源情报与全球态势** (`osint-global-intelligence`) — 开源情报（OSINT）、地缘政治风险监测、防务航空与海事追踪、自然灾害预警及跨领域态势感知。
- Pane **CMS 与建站工具** (`cms-website-management`) — WordPress、Elementor、无头 CMS、可视化页面构建器以及网站内容、插件与主题管理。
- Draf **3D 建模与 CAD 设计** (`3d-modeling-cad`) — 二维/三维计算机辅助设计（CAD）、参数化建模、AutoCAD/浩辰CAD/中望CAD 自动化及工程制图工作流。
- Brie **CRM 与销售运营** (`crm-sales-ops`) — 客户关系管理（CRM）、销售管道、线索、联系人、客户档案、开票及营销推广运营。
- hear **健康、运动与生物数据** (`health-fitness-tracking`) — 个人健康指标、Apple Health 与可穿戴设备导出数据、睡眠、运动及生物特征分析工具。
- shie **安全运营与威胁情报** (`secops-threat-intelligence`) — 安全运营中心（SIEM/SOAR）、云安全态势管理、告警研判与网络威胁情报集成。
- work **工作流自动化与 iPaaS** (`workflow-automation`) — 无代码/低代码工作流自动化平台、iPaaS 连接器、触发器与自动化任务流水线。
- code **代码搜索与智能分析** (`code-search-intelligence`) — 语义代码搜索、AST 结构化查询、符号依赖图谱与面向开发者及 AI 智能体的代码库智能分析工具。
- map- **地图与地理空间** (`maps-geospatial`) — 地理编码、地点检索、路径规划、海拔、时区、空气质量及地理空间位置服务。
- cpu **工业自动化与 PLC** (`industrial-automation-plc`) — 工业自动化、PLC/SCADA 编程、HMI 组态工程及现场总线/OPC UA 控制工具（如西门子 TIA Portal）。
- rece **会计与财务记账** (`accounting-bookkeeping`) — 会计记账、发票账单、费用管理、总账核算与财务报表集成工具。
- wall **个人理财与预算管理** (`personal-finance-budgeting`) — 个人银行账户、家庭预算、收支追踪、净资产统计与个人理财管理工具。
- smar **短信接码与号码验证** (`sms-phone-verification`) — 虚拟手机号码租用、短信 OTP 验证码接收与双因素认证工具。
- moni **桌面与 GUI 自动化** (`desktop-gui-automation`) — 跨桌面应用的系统级计算机操控、屏幕截图、无障碍树读取、OCR 识别与鼠标键盘 GUI 自动化。
- acti **健康运动与体能训练** (`health-fitness-sports`) — 运动训练记录、耐力运动遥测、体能健身追踪、训练计划与个人健康数据接口。
- code **IDE 与代码编辑器集成** (`ide-code-editor`) — 提供工作区诊断、LSP 符号检索、重构与编辑器自动化能力的 IDE 扩展与代码编辑器集成工具。
- bloc **区块链与 Web3** (`blockchain-web3`) — EVM 及多链 RPC 查询、智能合约 ABI 交互、代币/NFT 转账与链上钱包操作。
- file **代码库检索与索引** (`codebase-search-indexing`) — 面向代码库增量索引、语义代码检索、符号查找与仓库上下文理解的工具。
- work **桌面与系统自动化** (`desktop-os-automation`) — 面向桌面操作系统本地工作流自动化、快捷指令、窗口控制与系统脚本联动工具。
- moni **桌面与计算机操作自动化** (`desktop-computer-use`) — 桌面 GUI 自动化、Computer-Use 智能体、无障碍树语义控制、屏幕 OCR 与操作系统级键鼠及窗口编排。
- flas **API 集成与测试** (`api-integration-testing`) — API 集合管理、OpenAPI/REST/GraphQL 请求调试、契约校验与自动化 API 集成测试。
- key- **密钥与密码管理** (`secrets-password-management`) — 密码管理器、加密凭据库、密钥生命周期管理、TOTP 与凭据检索及企业组织访问控制管理。
- code **IDE 与代码编辑器自动化** (`ide-editor-automation`) — 用于控制 Neovim、VS Code、JetBrains 等 IDE 与代码编辑器缓冲区、标签页及编辑工作流的 MCP 服务器与技能。

</details>
<!-- CATALOG:SKILLS:END -->

---

<a id="catalog-mcps"></a>
## 2. MCP Servers（按细分领域分类）

对于高评分且活跃维护的 MCP 服务，每日任务会在隔离暂存目录拉取其锁定版本源码完成全量预检与关键代码审计，并在 `mcps/<slug>/` 下提供**开箱即用且锁定版本号的标准化配置包**（`mcp.json`、`README.md`、`SOURCE.json`、`AUDIT.md`），避免夹带臃肿第三方源码树。

<!-- CATALOG:MCPS:START -->
**细分领域导航（点击直达）：**

- [🏗️ 架构设计与方案规划 (`3`)](#mcps-architecture-planning) — 需求拆解、头脑风暴、系统架构设计与实施计划制定。
- [🐛 调试排错与测试验证 (`2`)](#mcps-debugging-testing) — 根因定位、测试驱动开发、不稳定测试排查与质量回归验证。
- [🔍 代码评审与重构优化 (`1`)](#mcps-code-review-refactoring) — 代码审查、结构重构、性能剖析与可维护性提升。
- [🎨 前端开发与界面设计 (`8`)](#mcps-frontend-ui-design) — Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。
- [🌐 浏览器自动化 (`9`)](#mcps-browser-automation) — 无头或可视浏览器控制、页面交互、表单流程与端到端自动化。
- [🔎 网页检索与内容抓取 (`19`)](#mcps-web-search-scraping) — 实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。
- [🎬 视频创作与剪辑 (`5`)](#mcps-video-creation) — AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。
- [🖼️ 图像生成与视觉素材 (`6`)](#mcps-image-generation-design) — AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。
- [🎙️ 音频语音与音乐处理 (`2`)](#mcps-audio-speech-music) — 语音转写、语音合成（TTS）、播客剪辑与音频处理工具。
- [📝 文档办公与内容发布 (`5`)](#mcps-document-writing-publishing) — PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。
- [📚 知识库与团队协作 (`17`)](#mcps-knowledge-base-notes) — 企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。
- [📊 数据分析与图表可视化 (`4`)](#mcps-data-analysis-visualization) — 表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。
- [🗄️ 数据库与云端存储 (`16`)](#mcps-database-storage) — 关系型与非关系型数据库、向量检索库、对象存储与云盘管理。
- [☁️ 运维部署与云基础设施 (`15`)](#mcps-devops-cloud-infra) — 容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。
- [🌿 代码托管与项目管理 (`7`)](#mcps-git-project-management) — GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。
- [🤖 AI 模型与训练评测 (`1`)](#mcps-ai-ml-model-ops) — 模型仓库、数据集管理、微调训练、评测基准与推理服务接入。
- [🛡️ 安全扫描与合规审计 (`4`)](#mcps-security-compliance-audit) — 静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。
- [📈 金融投研与市场分析 (`11`)](#mcps-finance-research-quant) — 财报解析、估值建模、行情数据获取与行业投研报告。
- [work 智能体工作流与编排 (`9`)](#mcps-agent-workflow-orchestration) — 技能路由规范、多宿主工具映射以及智能体执行编排工作流。
- [🎓 教学引导与学习资源 (`2`)](#mcps-education-learning-guides) — 产品新手引导、交互式教程推荐、课程检索与学习资源导航。
- [🧐 批判性思考与事实验证 (`1`)](#mcps-critical-thinking-verification) — 事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。
- [plug MCP 服务器开发 (`7`)](#mcps-mcp-server-development) — 专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。
- [smar 移动应用开发 (`7`)](#mcps-mobile-app-development) — iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。
- [book 学术研究与论文 (`4`)](#mcps-academic-research-papers) — 学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。
- [cred 支付与电商交易 (`1`)](#mcps-payment-ecommerce) — 支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。
- [tren 营销与增长运营 (`1`)](#mcps-marketing-growth) — 涵盖 B2B 冷启动外联、社区增长、竞品情报分析、SEO 优化、文案撰写与增长营销的工作流。
- [chec 个人效率与专注辅助 (`1`)](#mcps-personal-productivity) — 认知无障碍、ADHD 友好排版、专注力辅助与个人任务执行工作流。
- [serv 后端与 API 开发 (`2`)](#mcps-backend-api-development) — 后端服务脚手架、REST/GraphQL API 设计、路由校验与服务端框架实践。
- [hard 系统工具与磁盘维护 (`2`)](#mcps-os-system-utilities) — 本地操作系统诊断、磁盘存储分析、缓存清理与桌面环境维护工具。
- [shar 社交媒体与内容分发 (`4`)](#mcps-social-media-marketing) — 社交媒体账号管理、视频与图文发布、定时排期及创作者内容分发工作流。
- [cpu 系统编程与原生开发 (`1`)](#mcps-systems-programming) — 底层系统编程、现代 C/C++ 与原生代码开发、内存管理、SIMD 优化、并发编程及原生构建工具链。
- [shie 渗透测试与红队评估 (`3`)](#mcps-penetration-testing) — 授权渗透测试、红队评估方法论、攻防演练工具手册与对抗模拟。
- [Sear SEO 与增长营销 (`2`)](#mcps-seo-growth-marketing) — 关键词研究、排名追踪、技术 SEO 审计、Search Console 数据分析及自然搜索与付费广告协同优化。
- [📣 数字营销与广告投放 (`3`)](#mcps-digital-marketing-ads) — 面向 Google、Meta 等效果营销平台的广告账户结构审计、广告文案变体生成、附加信息核查与 A/B 测试分析。
- [rock 创业与商业验证 (`1`)](#mcps-startup-business-validation) — 市场空白分析、客户需求验证、产品方案设计与上市启动规划。
- [fold 本地文件系统操作 (`3`)](#mcps-local-filesystem-ops) — 受目录权限约束的本地文件系统读写、文本编辑、目录遍历与文件管理工具。
- [brai 智能体记忆与知识图谱 (`8`)](#mcps-agent-memory-context) — 持久化 AI 助手记忆、知识图谱、实体关系存储与跨会话上下文保持工具。
- [Cloc 时间与时区工具 (`1`)](#mcps-time-timezone-utilities) — 提供当前时间查询、日期时间计算及 IANA 时区转换工具。
- [bina 逆向工程与二进制分析 (`10`)](#mcps-reverse-engineering) — 原生可执行文件的反汇编、反编译、固件分析、调试与二进制逆向工程工作流。
- [cpu EDA 与 PCB 设计 (`2`)](#mcps-eda-pcb-design) — 电子设计自动化（EDA）、原理图绘制、PCB 布局布线、DRC/ERC 验证与硬件 CAD 工作流。
- [scal 法律法规与判例检索 (`2`)](#mcps-legal-research-law) — 法律法规检索、判例查询、合规研究及法律条文引用核验工作流。
- [trai 出行与交通票务 (`3`)](#mcps-travel-transportation) — 铁路、航班与公共交通时刻表、余票查询、换乘规划及出行检索工具。
- [🎮 游戏引擎与 3D 开发 (`4`)](#mcps-game-engine-3d-dev) — 面向 Unreal Engine、Unity 等游戏引擎的 3D 场景编辑、蓝图脚本编排与编辑器自动化插件工具。
- [Game 游戏开发与 3D 引擎 (`3`)](#mcps-game-development) — 游戏引擎集成、场景与资产自动化、材质着色器管线及交互式 3D 运行时开发工具。
- [calc 科学计算与工程仿真 (`1`)](#mcps-scientific-engineering-computing) — 科学计算、数值仿真、MATLAB/Simulink 自动化与工程计算工具。
- [land 政府与公共开放数据 (`2`)](#mcps-government-public-data) — 政府开放数据、立法司法公开、政务透明、人口统计与公共部门 API。
- [spar 多模态媒体生成 (`2`)](#mcps-multimodal-media-generation) — 融合语音合成、声音克隆、图像生成与视频创作的多模态媒体生成服务与工具。
- [home 智能家居、物联网与网络硬件 (`3`)](#mcps-smart-home-iot) — 智能家居自动化、物联网设备中枢、安防门禁控制与本地网络硬件管理。
- [glob 开源情报与全球态势 (`2`)](#mcps-osint-global-intelligence) — 开源情报（OSINT）、地缘政治风险监测、防务航空与海事追踪、自然灾害预警及跨领域态势感知。
- [Pane CMS 与建站工具 (`1`)](#mcps-cms-website-management) — WordPress、Elementor、无头 CMS、可视化页面构建器以及网站内容、插件与主题管理。
- [Draf 3D 建模与 CAD 设计 (`4`)](#mcps-3d-modeling-cad) — 二维/三维计算机辅助设计（CAD）、参数化建模、AutoCAD/浩辰CAD/中望CAD 自动化及工程制图工作流。
- [Brie CRM 与销售运营 (`2`)](#mcps-crm-sales-ops) — 客户关系管理（CRM）、销售管道、线索、联系人、客户档案、开票及营销推广运营。
- [hear 健康、运动与生物数据 (`1`)](#mcps-health-fitness-tracking) — 个人健康指标、Apple Health 与可穿戴设备导出数据、睡眠、运动及生物特征分析工具。
- [shie 安全运营与威胁情报 (`1`)](#mcps-secops-threat-intelligence) — 安全运营中心（SIEM/SOAR）、云安全态势管理、告警研判与网络威胁情报集成。
- [map- 地图与地理空间 (`1`)](#mcps-maps-geospatial) — 地理编码、地点检索、路径规划、海拔、时区、空气质量及地理空间位置服务。
- [cpu 工业自动化与 PLC (`1`)](#mcps-industrial-automation-plc) — 工业自动化、PLC/SCADA 编程、HMI 组态工程及现场总线/OPC UA 控制工具（如西门子 TIA Portal）。
- [rece 会计与财务记账 (`2`)](#mcps-accounting-bookkeeping) — 会计记账、发票账单、费用管理、总账核算与财务报表集成工具。
- [wall 个人理财与预算管理 (`1`)](#mcps-personal-finance-budgeting) — 个人银行账户、家庭预算、收支追踪、净资产统计与个人理财管理工具。
- [smar 短信接码与号码验证 (`1`)](#mcps-sms-phone-verification) — 虚拟手机号码租用、短信 OTP 验证码接收与双因素认证工具。
- [moni 桌面与 GUI 自动化 (`3`)](#mcps-desktop-gui-automation) — 跨桌面应用的系统级计算机操控、屏幕截图、无障碍树读取、OCR 识别与鼠标键盘 GUI 自动化。
- [code IDE 与代码编辑器集成 (`1`)](#mcps-ide-code-editor) — 提供工作区诊断、LSP 符号检索、重构与编辑器自动化能力的 IDE 扩展与代码编辑器集成工具。
- [bloc 区块链与 Web3 (`1`)](#mcps-blockchain-web3) — EVM 及多链 RPC 查询、智能合约 ABI 交互、代币/NFT 转账与链上钱包操作。
- [file 代码库检索与索引 (`1`)](#mcps-codebase-search-indexing) — 面向代码库增量索引、语义代码检索、符号查找与仓库上下文理解的工具。
- [work 桌面与系统自动化 (`1`)](#mcps-desktop-os-automation) — 面向桌面操作系统本地工作流自动化、快捷指令、窗口控制与系统脚本联动工具。
- [moni 桌面与计算机操作自动化 (`1`)](#mcps-desktop-computer-use) — 桌面 GUI 自动化、Computer-Use 智能体、无障碍树语义控制、屏幕 OCR 与操作系统级键鼠及窗口编排。
- [flas API 集成与测试 (`1`)](#mcps-api-integration-testing) — API 集合管理、OpenAPI/REST/GraphQL 请求调试、契约校验与自动化 API 集成测试。
- [code IDE 与代码编辑器自动化 (`1`)](#mcps-ide-editor-automation) — 用于控制 Neovim、VS Code、JetBrains 等 IDE 与代码编辑器缓冲区、标签页及编辑工作流的 MCP 服务器与技能。

<a id="mcps-architecture-planning"></a>
#### 🏗️ 架构设计与方案规划 (3)

_需求拆解、头脑风暴、系统架构设计与实施计划制定。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Sequential Thinking 顺序思考 MCP 服务器](mcps/sequentialthinking-mcp) | 官方结构化推理 MCP 服务器，提供支持逐步拆解、思路修正、分支推理与假设验证的 sequentialthinking 工具。 | `MIT` | 92,428 | `PASS` (2026-12-02) | `mcps/sequentialthinking-mcp` |
| [AOCI-CODE MCP 服务器](mcps/aoci-code-mcp) | 基于 Go 的本地优先 MCP 服务器，用于维护和治理持久化的 Git 版本化代码库与数据库结构索引。 | `NOASSERTION` | 3,170 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/aoci-code-mcp` |
| [规范驱动开发 MCP 服务器](mcps/mcp-server-spec-driven-development) | 提供 EARS 格式需求文档、技术设计与代码生成结构化提示词的规范驱动开发 MCP 服务器。 | `MIT` | 440 | `PASS` (2026-12-02) | `mcps/mcp-server-spec-driven-development` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-debugging-testing"></a>
#### 🐛 调试排错与测试验证 (2)

_根因定位、测试驱动开发、不稳定测试排查与质量回归验证。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [WinDbg MCP 服务器](mcps/mcp-windbg) | 基于 Python 的 MCP 服务器，通过调用 Windows 调试器 cdb.exe / kd.exe 实现崩溃转储分析、用户态远程调试与内核调试。 | `MIT` | 1,685 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-windbg` |
| [Tauri v2 MCP 服务器](mcps/mcp-server-tauri) | 面向 Tauri v2 应用开发的 MCP 服务器，支持 UI 自动化交互、截图、IPC 调用实时监控以及移动端与控制台日志排查。 | `MIT` | 339 | `PASS` (2026-12-02) | `mcps/mcp-server-tauri` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-code-review-refactoring"></a>
#### 🔍 代码评审与重构优化 (1)

_代码审查、结构重构、性能剖析与可维护性提升。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Context+ 语义代码智能 MCP 服务器](mcps/contextplus-mcp) | 结合 Tree-sitter AST、Ollama/OpenAI 向量嵌入、影响范围追踪、静态分析与记忆图谱的代码库导航 MCP 服务器。 | `MIT` | 1,988 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/contextplus-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-frontend-ui-design"></a>
#### 🎨 前端开发与界面设计 (8)

_Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Talk to Figma MCP](mcps/cursor-talk-to-figma-mcp) | 连接 AI 智能体与 Figma 的 MCP 服务器、本地 WebSocket 中继及 Figma 插件，支持读取和编程修改设计稿。 | `MIT` | 7,144 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/cursor-talk-to-figma-mcp` |
| [Magic MCP (21st.dev)](mcps/magic-mcp) | 面向 21st.dev 的兼容型 stdio-to-HTTP MCP 代理与插件，支持搜索 React/Tailwind UI 组件、获取代码及 AI 生成界面。 | `ISC` | 6,714 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/magic-mcp` |
| [Design Extract (designlang) MCP](mcps/design-extract-mcp) | 基于 Playwright 提取网站完整设计系统的 MCP 服务器，输出 DTCG 令牌、Tailwind/Figma 配置并支持品牌一致性校验。 | `MIT` | 5,250 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/design-extract-mcp` |
| [shadcn/ui v4 MCP 服务器](mcps/shadcn-ui-mcp-server) | 为 AI 助手提供 React、Svelte、Vue 和 React Native 版 shadcn/ui v4 组件源码、示例、区块与元数据的 MCP 服务器。 | `MIT` | 3,114 | `PASS` (2026-12-02) | `mcps/shadcn-ui-mcp-server` |
| [Figma MCP Server（官方远程服务与指南）](mcps/mcp-server-guide) | Figma 官方远程 Streamable HTTP MCP 服务，为 AI 编码助手提供设计上下文、变量令牌、组件映射及配套工作流技能。 | `NOASSERTION` | 2,252 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-guide` |
| [Figwright MCP](mcps/figwright-mcp) | 免费双向 Figma MCP 服务器，配合本地 Figma 插件实现设计转代码与画布直接编排。 | `MIT` | 1,615 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/figwright-mcp` |
| [Figma MCP Bridge](mcps/figma-mcp-bridge) | 通过本地 WebSocket 实时传输 Figma 和 FigJam 文档数据的桌面插件与 MCP 服务器，可绕过官方 REST API 速率限制。 | `MIT` | 981 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/figma-mcp-bridge` |
| [Next.js DevTools MCP](mcps/next-devtools-mcp) | Vercel 官方 Next.js 16+ 开发工具 MCP 服务器，连接本地开发服务器获取实时报错、路由、日志与版本匹配文档。 | `MIT` | 836 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/next-devtools-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-browser-automation"></a>
#### 🌐 浏览器自动化 (9)

_无头或可视浏览器控制、页面交互、表单流程与端到端自动化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Chrome DevTools MCP](mcps/chrome-devtools-mcp) | Google 官方 MCP 服务器，提供实时 Chrome 浏览器调试、DOM/网络分析、Puppeteer 自动化与性能追踪。 | `Apache-2.0` | 60,128 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/chrome-devtools-mcp` |
| [Playwright MCP（微软官方浏览器自动化）](mcps/playwright-mcp) | 微软官方 Playwright MCP 服务，基于结构化无障碍快照实现高效浏览器交互与自动化测试。 | `Apache-2.0` | 40,401 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/playwright-mcp` |
| [Browser MCP](mcps/mcp) | 通过配对的 MV3 扩展与 Playwright，让 AI 智能体在本地控制用户已登录 Chrome 浏览器标签页的 MCP 服务器。 | `Apache-2.0` | 7,436 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp` |
| [BrowserTools MCP](mcps/browser-tools-mcp) | 从已登录的 Chrome 会话实时获取控制台日志、网络请求、截图和 Lighthouse 审计的 MCP 服务器与浏览器扩展。 | `MIT` | 7,347 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/browser-tools-mcp` |
| [Stealth Browser MCP](mcps/stealth-browser-mcp) | 基于 nodriver 与 CDP 的隐身 Chrome 浏览器自动化 MCP 服务器，支持页面 DOM 克隆、网络拦截与模块化工具加载。 | `MIT` | 3,403 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/stealth-browser-mcp` |
| [Ui.Vision RPA MCP 服务器](mcps/rpa-mcp) | 基于 Ui.Vision 扩展的浏览器与桌面自动化 MCP 服务器，支持 OCR、图像识别、JS 宏及键鼠控制。 | `AGPL-family` | 2,114 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/rpa-mcp` |
| [Browser Use 浏览器自动化 MCP 服务器](mcps/browser-use-mcp-server) | 基于 browser-use、Playwright 与 OpenAI 模型，让 AI 智能体以 SSE 或 stdio 模式异步操控浏览器的 MCP 服务器。 | `MIT` | 849 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/browser-use-mcp-server` |
| [axuse MCP](mcps/axuse-mcp) | 零依赖 Node.js 浏览器与桌面自动化 MCP 服务器，基于 CDP 与无障碍树差分（非截图循环）实现高效控制。 | `NOASSERTION` | 815 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/axuse-mcp` |
| [Puppeteer MCP 服务器](mcps/puppeteer-mcp-server) | 基于 Puppeteer 的浏览器自动化 MCP 服务器，支持新建浏览器或连接现有 Chrome 标签页执行导航、点击、填表、截图及 JS 求值。 | `MIT` | 492 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/puppeteer-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-web-search-scraping"></a>
#### 🔎 网页检索与内容抓取 (19)

_实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Fetch 网页抓取 MCP 服务器](mcps/fetch-mcp) | 官方网页抓取与 Markdown 转换 MCP 服务器，内置 robots.txt 校验、响应体大小限制以及内网 IP/SSRF 防护机制。 | `MIT` | 92,428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/fetch-mcp` |
| [Douyin & TikTok Download API MCP](mcps/douyin-tiktok-download-api-mcp) | 自托管的抖音、TikTok 与 B 站数据采集、无水印媒体下载及离线语音转文字 MCP 服务器。 | `Apache-2.0` | 21,690 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/douyin-tiktok-download-api-mcp` |
| [Apify MCP 服务器](mcps/apify-mcp-server) | Apify 官方 MCP 服务器，让 AI 智能体调用 Apify Store 数千款爬虫、网页检索抓取工具及云端数据集。 | `MIT` | 18,857 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/apify-mcp-server` |
| [Firecrawl MCP（网页检索与抓取）](mcps/firecrawl-mcp) | Firecrawl 官方 MCP 服务，支持联网搜索、网页转 Markdown、整站爬取映射与文档解析。 | `MIT` | 7,972 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/firecrawl-mcp` |
| [Exa MCP 服务器](mcps/exa-mcp-server) | Exa 官方 MCP 服务器，为 AI 智能体提供网页搜索、正文抓取、代码上下文检索与深度研究工作流。 | `MIT` | 5,289 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/exa-mcp-server` |
| [Deep Research MCP 服务器](mcps/deep-research-mcp) | 提供 Streamable HTTP 与 SSE MCP 端点的 Next.js 深度研究应用，支持多模型联网检索与研究报告生成。 | `MIT` | 4,690 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/deep-research-mcp` |
| [Webclaw MCP](mcps/webclaw-mcp) | 基于 Rust 的本地优先网页抓取、爬取、站点映射与 LLM 就绪 Markdown 提取 MCP 服务器，支持可选云端回退。 | `GPL-family` | 2,465 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/webclaw-mcp` |
| [Grounded Docs MCP 文档服务器](mcps/docs-mcp-server) | 开源文档抓取与检索 MCP 服务器，支持索引网站、GitHub、npm/PyPI 及本地文档并提供全文与向量检索。 | `MIT` | 1,931 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/docs-mcp-server` |
| [Brave Search MCP Server](mcps/brave-search-mcp-server) | Brave 官方搜索 MCP 服务器，提供网页、本地商户、新闻、图片、视频检索及 LLM 上下文与 Answers 能力。 | `MIT` | 1,604 | `PASS` (2026-12-02) | `mcps/brave-search-mcp-server` |
| [DuckDuckGo MCP Server](mcps/duckduckgo-mcp-server) | 基于 DuckDuckGo 的 MCP 服务器，提供带限流与 SSRF 防护的网页搜索、正文抓取及 Markdown 解析。 | `MIT` | 1,598 | `PASS` (2026-12-02) | `mcps/duckduckgo-mcp-server` |
| [SearXNG MCP 服务器](mcps/mcp-searxng) | 基于 SearXNG 的隐私友好型网页搜索、分页检索与 URL/PDF 内容提取 MCP 服务器，内置 SSRF 与凭据脱敏保护。 | `MIT` | 1,400 | `PASS` (2026-12-02) | `mcps/mcp-searxng` |
| [search2ai MCP](mcps/search2ai-mcp) | 自托管的 AI 搜索网关 MCP 服务器，支持多搜索引擎、新闻与网页正文抓取及故障回退链。 | `MIT` | 1,289 | `PASS` (2026-12-02) | `mcps/search2ai-mcp` |
| [Ref Tools MCP](mcps/ref-tools-mcp) | 面向编程智能体的高效文档检索与网页 Markdown 读取 MCP 服务器，支持公开与私有技术文档以减少上下文冗余。 | `MIT` | 1,188 | `PASS` (2026-12-02) | `mcps/ref-tools-mcp` |
| [小红书 (RedNote) MCP 服务](mcps/rednote-mcp) | 基于 Playwright 的小红书内容访问 MCP 服务器，支持关键词搜索笔记、提取笔记正文与评论以及本地 Cookie 登录管理。 | `MIT` | 1,136 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/rednote-mcp` |
| [EveryInfra 远程数据采集 MCP 与插件](mcps/everyinfra-agent-plugins-mcp) | 支持 TikTok、Instagram、Amazon、小红书等百余平台结构化数据抓取、网页检索与验证码识别的远程 Streamable HTTP MCP 服务。 | `Apache-2.0` | 1,116 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/everyinfra-agent-plugins-mcp` |
| [x-reader 通用内容读取 MCP 服务器](mcps/x-reader-mcp) | 支持 X、YouTube、B站、微信公众号、小红书、Telegram、RSS 与网页的通用内容读取 MCP 服务器，附带证据完整度标记。 | `MIT` | 996 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/x-reader-mcp` |
| [ask-search MCP 服务器](mcps/ask-search-mcp) | 封装自托管 SearxNG 并可选接入 Tavily 的联网与新闻搜索 MCP 服务器及 CLI，默认无需付费搜索 API Key。 | `MIT` | 539 | `PASS` (2026-12-02) | `mcps/ask-search-mcp` |
| [MCP Reddit 服务器](mcps/mcp-reddit) | 基于 redditwarp 的 MCP 服务器，用于获取 Reddit 热门帖子、正文详情及评论树。 | `MIT` | 439 | `PASS` (2026-12-02) | `mcps/mcp-reddit` |
| [MCP Omnisearch 多引擎搜索](mcps/mcp-omnisearch) | 通过隔离的 QuickJS Code Mode 沙箱统一接入 Tavily、Brave、Kagi、Exa、GitHub、Linkup 与 Firecrawl 的搜索与抓取 MCP 服务器。 | `MIT` | 359 | `PASS` (2026-12-02) | `mcps/mcp-omnisearch` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-video-creation"></a>
#### 🎬 视频创作与剪辑 (5)

_AI 视频生成、分镜脚本、剪辑转码、字幕处理与短视频制作工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Adobe Premiere Pro MCP](mcps/adobe-premiere-pro-mcp) | 本地 MCP 服务器与 CEP 桥接器，为 AI 助手提供 283 个工具以检查项目、剪辑时间线、处理音频并导出 Adobe Premiere Pro 视频。 | `MIT` | 974 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/adobe-premiere-pro-mcp` |
| [After Effects MCP Server](mcps/after-effects-mcp) | 通过本地 ExtendScript 面板桥接控制 Adobe After Effects 合成、图层、关键帧、表达式和特效的 MCP 服务器。 | `MIT` | 971 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/after-effects-mcp` |
| [Flow MCP（Google Flow 视频自动化）](mcps/flow-mcp) | 通过 Chrome CDP 驱动 Google Flow 的本地 MCP 服务器，支持 AI 视频与图像生成、本地配音及 FFmpeg 剪辑合成。 | `NOASSERTION` | 912 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/flow-mcp` |
| [Manim MCP Server](mcps/manim-mcp-server) | 轻量级 stdio MCP 服务器，用于执行 Manim 动画 Python 脚本并渲染生成数学与科普视频。 | `MIT` | 664 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/manim-mcp-server` |
| [YouTube 字幕提取 MCP 服务器](mcps/mcp-server-youtube-transcript) | 提取 YouTube 视频多语言字幕并自动过滤赞助片段，可选集成 TwelveLabs 进行视频理解分析。 | `MIT` | 610 | `PASS` (2026-12-02) | `mcps/mcp-server-youtube-transcript` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-image-generation-design"></a>
#### 🖼️ 图像生成与视觉素材 (6)

_AI 绘画生成、图表/SVG 渲染、图片批处理与品牌视觉素材制作。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Next AI Draw.io MCP 绘图服务](mcps/next-ai-draw-io-mcp) | 支持实时浏览器预览、版本回溯与云架构图标库的 draw.io 流程图与架构图 MCP 服务器。 | `Apache-2.0` | 37,294 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/next-ai-draw-io-mcp` |
| [MeiGen AI Design MCP](mcps/meigen-ai-design-mcp) | MeiGen AI 设计服务的远程 MCP 桥接器，支持通过 OAuth 或 API 密钥发现灵感并生成 AI 图像与视频。 | `MIT` | 1,814 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/meigen-ai-design-mcp` |
| [Draw.io MCP 服务器](mcps/drawio-mcp-server) | 支持内置编辑器与浏览器扩展的 Draw.io (diagrams.net) MCP 服务器，可用于创建、检查并导出架构图、流程图和 Mermaid 图表。 | `MIT` | 1,505 | `PASS` (2026-12-02) | `mcps/drawio-mcp-server` |
| [Aseprite MCP 服务器](mcps/aseprite-mcp) | 提供 123 个工具与视觉反馈能力的 Python MCP 服务器，用于驱动 Aseprite 创作像素画与精灵动画。 | `MIT` | 1,092 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/aseprite-mcp` |
| [Nano Banana MCP Server](mcps/nanobanana-mcp-server) | 基于 Google Gemini 的 AI 图像生成与编辑 MCP 服务器，支持智能模型选择、4K 输出、Google 搜索增强及 Files API 文件管理。 | `MIT` | 408 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/nanobanana-mcp-server` |
| [Photoshop Python API MCP 服务器](mcps/photoshop-python-api-mcp-server) | 基于 Windows COM 接口控制 Adobe Photoshop 的 MCP 服务器，支持文档、图层操作与 JSX 脚本自动化。 | `MIT` | 363 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/photoshop-python-api-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-audio-speech-music"></a>
#### 🎙️ 音频语音与音乐处理 (2)

_语音转写、语音合成（TTS）、播客剪辑与音频处理工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Ableton Live MCP 服务器](mcps/ableton-mcp) | 通过自然语言控制 Ableton Live 的 MCP 服务器，支持创建音轨、编辑 MIDI 片段、编曲及播放控制。 | `MIT` | 3,485 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ableton-mcp` |
| [Spotify MCP 服务器](mcps/spotify-mcp-server) | 支持 Spotify 播放控制、音乐搜索、曲库管理及歌单编辑的轻量级 MCP 服务器。 | `MIT` | 527 | `PASS` (2026-12-02) | `mcps/spotify-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-document-writing-publishing"></a>
#### 📝 文档办公与内容发布 (5)

_PDF/Word/PPT/Excel 读写生成、技术写作、多语言翻译与内容发布。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Excel MCP 服务器](mcps/excel-mcp-server) | 无需安装 Excel 即可创建、读取和编辑含公式、图表及数据透视表的 Python MCP 服务器。 | `MIT` | 4,394 | `PASS` (2026-12-02) | `mcps/excel-mcp-server` |
| [kordoc MCP](mcps/kordoc-mcp) | 支持 HWP、HWPX、PDF、Office 与扫描件转 Markdown，并提供 HWPX 公文生成、表单填充、文档对比与渲染的 MCP 服务器。 | `MIT` | 3,203 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/kordoc-mcp` |
| [Markdownify MCP 服务器](mcps/markdownify-mcp) | 支持将 PDF、图片、音频、Office 文档、网页、YouTube 字幕和 Git 仓库转换为 Markdown 的 MCP 服务器。 | `MIT` | 3,008 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/markdownify-mcp` |
| [anymd MCP 服务器](mcps/anymd-mcp) | 高性能本地 Rust MCP 服务器，将 PDF、Office、EPUB、HTML、图片 OCR 及音视频转换为结构化 Markdown。 | `MIT` | 1,084 | `PASS` (2026-12-02) | `mcps/anymd-mcp` |
| [Excel MCP 服务器](mcps/negokaz-excel-mcp-server) | 基于 Go 的 MCP 服务器，支持读写 Excel 文件数值、公式、样式与表格，并在 Windows 上支持实时编辑与截图。 | `MIT` | 1,047 | `PASS` (2026-12-02) | `mcps/negokaz-excel-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-knowledge-base-notes"></a>
#### 📚 知识库与团队协作 (17)

_企业知识库、笔记软件、日程邮件、即时通讯与团队协作接入。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google Workspace MCP 服务器](mcps/google-workspace-mcp) | 功能全面的 Google Workspace MCP 服务器，支持通过 OAuth 控制 Gmail、云端硬盘、日历、文档、表格、幻灯片与 Chat。 | `MIT` | 3,612 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/google-workspace-mcp` |
| [Slack MCP 服务器](mcps/slack-mcp-server) | 基于 Go 的 Slack MCP 服务器，支持 stdio/SSE/HTTP、OAuth 或会话令牌认证、智能历史拉取、私信检索与受控发帖。 | `MIT` | 1,909 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/slack-mcp-server` |
| [Arkon MCP 知识库服务器](mcps/arkon-mcp) | 自托管企业级 AI 知识库与 FastMCP 服务器，可将团队文档编译为支持部门隔离、RBAC、OAuth 2.1 与 pgvector 语义检索的结构化 Wiki。 | `NOASSERTION` | 1,533 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/arkon-mcp` |
| [Microsoft 365 MCP 服务器](mcps/ms-365-mcp-server) | 基于 Microsoft Graph API 的 Microsoft 365 MCP 服务器，支持接入 Outlook、日历、OneDrive、Teams、SharePoint 与 To Do 等服务。 | `MIT` | 1,184 | `PASS` (2026-12-02) | `mcps/ms-365-mcp-server` |
| [ChatSum 聊天摘要 MCP 服务器](mcps/mcp-server-chatsum) | 基于 TypeScript 的本地 MCP 服务器，用于查询并汇总存储在 SQLite 数据库中的聊天记录。 | `NOASSERTION` | 1,028 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-chatsum` |
| [Notion MCP 服务器](mcps/mcp-notion-server) | 支持 Notion 页面读写、数据结构感知查询及交互式 MCP Apps 的官方 API 集成服务器。 | `MIT` | 926 | `PASS` (2026-12-02) | `mcps/mcp-notion-server` |
| [LINE Bot MCP 服务器](mcps/line-bot-mcp-server) | 官方 LINE Messaging API MCP 服务器，支持 AI 智能体向 LINE 官方账号推送或群发文本与 Flex 消息、管理图文菜单及查询用户资料与关注者列表。 | `Apache-2.0` | 809 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/line-bot-mcp-server` |
| [Obsidian MCP Server](mcps/obsidian-mcp-server) | 通过 Local REST API 插件安全读写、搜索并精准编辑 Obsidian 笔记、标签与 Frontmatter 的 MCP 服务器，内置目录级权限隔离。 | `Apache-2.0` | 722 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/obsidian-mcp-server` |
| [微信读书 MCP 服务器](mcps/mcp-server-weread) | 连接微信读书书架、阅读进度、划线笔记与热门书评的 MCP 服务器，支持按章节整理笔记。 | `MIT` | 588 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-weread` |
| [Obsidian Semantic Vault MCP 插件](mcps/obsidian-mcp-plugin) | 内置于 Obsidian 的本地 Streamable HTTP MCP 服务器插件，支持 Vault 读写、Dataview/Bases 查询与链接图谱遍历，具备只读与路径权限控制。 | `MIT` | 472 | `PASS` (2026-12-02) | `mcps/obsidian-mcp-plugin` |
| [Outlook / M365 MCP 服务器](mcps/outlook-mcp) | 通过 Microsoft Graph API 连接 Outlook 邮件、日历、文件夹、规则、OneDrive 与 Power Automate 的 MCP 服务器。 | `NOASSERTION` | 461 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/outlook-mcp` |
| [Nextcloud MCP 服务器](mcps/nextcloud-mcp-server) | 连接 Nextcloud 实例的 MCP 服务器，覆盖笔记、日历、联系人、文件、Deck、邮件等 110 余项协作工具。 | `GPL-family` | 427 | `PASS` (2026-12-02) | `mcps/nextcloud-mcp-server` |
| [Email (IMAP/SMTP) MCP 服务器](mcps/mcp-email-server) | 跨平台多账户邮件 MCP 服务器，支持通过 IMAP 与 SMTP 阅读、搜索、整理及发送电子邮件。 | `BSD-3-Clause` | 416 | `PASS` (2026-12-02) | `mcps/mcp-email-server` |
| [WhatsApp MCP 服务器](mcps/whatsapp-mcp) | 通过本地 Go 桥接器让 AI 助手搜索联系人、检索聊天记录、转录语音并发送 WhatsApp 消息与媒体文件的 MCP 服务器。 | `MIT` | 354 | `PASS` (2026-12-02) | `mcps/whatsapp-mcp` |
| [MCP 文档知识库服务器](mcps/mcp-documentation-server) | 基于 Orama 向量检索与本地嵌入的本地优先 MCP 文档知识库服务器，支持 PDF/MD/TXT 导入、Web 管理界面及可选的 Gemini AI 检索。 | `MIT` | 347 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-documentation-server` |
| [AFFiNE MCP 服务器](mcps/affine-mcp-server) | 面向 AFFiNE 的 MCP 服务器，支持通过 stdio 或 HTTP 连接 AFFiNE Cloud 与自托管实例的文档、数据库、工作区及协作 API。 | `MIT` | 339 | `PASS` (2026-12-02) | `mcps/affine-mcp-server` |
| [MCP iCal 服务器](mcps/mcp-ical) | 基于 PyObjC EventKit 的 macOS 日历 MCP 服务器，支持列出日历、查询日程以及创建和更新日历事件。 | `MIT` | 335 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-ical` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-data-analysis-visualization"></a>
#### 📊 数据分析与图表可视化 (4)

_表格/SQL 探索分析、商业智能报表、统计建模与多维图表可视化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [AntV 图表 MCP 服务器](mcps/mcp-server-chart) | 基于 AntV 的图表生成 MCP 服务器，支持 stdio/SSE/Streamable HTTP 与 26+ 种图表、流程图及透视表。 | `MIT` | 4,423 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-chart` |
| [data.gouv.fr MCP 服务](mcps/datagouv-mcp) | 法国国家开放数据平台 data.gouv.fr 官方 MCP 服务器，支持检索公开数据集、查询表格数据、查看 API 规范与统计指标。 | `MIT` | 1,644 | `PASS` (2026-12-02) | `mcps/datagouv-mcp` |
| [Jupyter MCP Server](mcps/jupyter-mcp-server) | 让 AI 智能体实时连接并操控 Jupyter Notebook 的 MCP 服务器，支持单元格读写、代码执行与多云沙盒扩展。 | `BSD-3-Clause` | 1,336 | `PASS` (2026-12-02) | `mcps/jupyter-mcp-server` |
| [dbt 官方 MCP 服务器](mcps/dbt-mcp) | dbt Labs 官方 MCP 服务器，支持 Semantic Layer 指标查询、SQL 执行、血缘分析与 dbt CLI。 | `Apache-2.0` | 626 | `PASS` (2026-12-02) | `mcps/dbt-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-database-storage"></a>
#### 🗄️ 数据库与云端存储 (16)

_关系型与非关系型数据库、向量检索库、对象存储与云盘管理。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [DBHub 数据库 MCP 服务器](mcps/dbhub-mcp) | 高 Token 效率的多数据库 MCP 服务器，支持 PostgreSQL、MySQL、SQLite 等，具备只读护栏与 SSH 隧道功能。 | `MIT` | 4,036 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/dbhub-mcp` |
| [MySQL MCP Server (@benborla29/mcp-server-mysql)](mcps/mcp-server-mysql) | 支持默认只读查询、按库粒度读写控制、PII 敏感列脱敏及 SSL/SSH 隧道连接的 MySQL MCP 服务器。 | `MIT` | 2,232 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-mysql` |
| [pg-aiguide MCP Server](mcps/pg-aiguide-mcp) | TigerData 开发的 PostgreSQL MCP 服务器，提供 PostgreSQL、TimescaleDB 与 PostGIS 文档语义检索及精选最佳实践技能。 | `Apache-2.0` | 1,890 | `PASS` (2026-12-02) | `mcps/pg-aiguide-mcp` |
| [MySQL MCP 服务器](mcps/mysql-mcp-server) | 支持通过 STDIO 或 SSE 安全连接 MySQL 数据库、查看表结构、采样数据及执行 SQL 查询的 MCP 服务器。 | `MIT` | 1,423 | `PASS` (2026-12-02) | `mcps/mysql-mcp-server` |
| [MongoDB MCP 服务器](mcps/mongodb-mcp-server) | 官方 MongoDB MCP 服务器，用于连接、检索与管理本地 MongoDB 数据库及 MongoDB Atlas 集群。 | `Apache-2.0` | 1,168 | `PASS` (2026-12-02) | `mcps/mongodb-mcp-server` |
| [Neon MCP Server](mcps/mcp-server-neon) | Neon 官方 Streamable HTTP MCP 服务器，支持通过自然语言管理 Neon 项目、分支、Postgres SQL 查询及数据库迁移。 | `MIT` | 667 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-neon` |
| [Auto Ontology MCP 服务器](mcps/auto-ontology-mcp) | 将 NVIDIA Auto Ontology 语义层与个人知识库引入 MCP 客户端的服务器，支持只读 SQL 校验、概念图谱与 Obsidian 导出。 | `Apache-2.0` | 572 | `PASS` (2026-12-02) | `mcps/auto-ontology-mcp` |
| [MotherDuck / DuckDB MCP 服务器](mcps/mcp-server-motherduck) | DuckDB 与 MotherDuck 官方本地 MCP 服务器，支持 SQL 查询、目录浏览、S3 挂载与多数据库切换。 | `MIT` | 546 | `PASS` (2026-12-02) | `mcps/mcp-server-motherduck` |
| [PostgreSQL MCP 服务器 (pg-mcp)](mcps/pg-mcp-server) | 基于 SSE 的只读 PostgreSQL MCP 服务器，支持多库连接 ID、表结构与数据资源、执行计划分析及 PostGIS/pgvector 上下文。 | `MIT` | 542 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/pg-mcp-server` |
| [多数据库 MCP 服务器 (db-mcp-server)](mcps/db-mcp-server) | 支持 MySQL、PostgreSQL、SQLite、Oracle 与 TimescaleDB 的多数据库 MCP 服务器，提供 SQL 查询、事务、表结构与性能分析工具。 | `MIT` | 487 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/db-mcp-server` |
| [Airtable MCP 服务器](mcps/airtable-mcp-server) | 支持查看 Airtable 数据库结构并读写数据表、字段、记录和评论的 MCP 服务器。 | `MIT` | 455 | `PASS` (2026-12-02) | `mcps/airtable-mcp-server` |
| [MCP Local RAG 服务器](mcps/mcp-local-rag) | 基于 LanceDB 与本地嵌入模型，对 PDF、DOCX、Markdown 和文本提供混合语义检索的本地 RAG MCP 服务器。 | `MIT` | 440 | `PASS` (2026-12-02) | `mcps/mcp-local-rag` |
| [MCP Database Server](mcps/mcp-database-server) | 支持 SQLite、SQL Server、PostgreSQL 与 MySQL 的多数据库 MCP 服务器，提供查询、表结构管理、CSV/JSON 导出与洞察备忘工具。 | `MIT` | 409 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-database-server` |
| [Microsoft SQL Server MCP Server](mcps/mssql-mcp-server) | 默认启用 T-SQL AST 失败关闭只读校验的 Microsoft SQL Server MCP 服务器，支持可选写入模式与表资源浏览。 | `MIT` | 406 | `PASS` (2026-12-02) | `mcps/mssql-mcp-server` |
| [Apache Doris MCP 服务器](mcps/doris-mcp-server) | Apache Doris 官方只读 MCP 服务器，提供目录浏览、受限 SQL 查询与诊断、集群监控、数据湖与治理工具。 | `Apache-2.0` | 361 | `PASS` (2026-12-02) | `mcps/doris-mcp-server` |
| [Elasticsearch / OpenSearch MCP Server](mcps/elasticsearch-mcp-server) | 支持 Elasticsearch（7.x–9.x）与 OpenSearch 索引管理、文档检索及集群监控的 Python MCP 服务器。 | `Apache-2.0` | 324 | `PASS` (2026-12-02) | `mcps/elasticsearch-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-devops-cloud-infra"></a>
#### ☁️ 运维部署与云基础设施 (15)

_容器化、Kubernetes、边缘与云平台、监控告警及发布运维工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Cloudflare MCP 服务器](mcps/mcp-server-cloudflare) | Cloudflare 官方远程 Streamable HTTP MCP 服务器套件，覆盖文档检索、浏览器渲染、沙盒容器、DEX 与 CASB。 | `Apache-2.0` | 4,508 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-cloudflare` |
| [Kubernetes MCP Server](mcps/kubernetes-mcp-server) | 原生 Go 实现的 MCP 服务器，用于管理 Kubernetes 与 OpenShift 集群、Pod、Helm Chart、Tekton 流水线及 OpenTelemetry 可观测性。 | `Apache-2.0` | 2,298 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/kubernetes-mcp-server` |
| [MCP Server Kubernetes](mcps/mcp-server-kubernetes) | 基于 TypeScript 的 Kubernetes 与 Helm 管理 MCP 服务，提供资源查询、部署变更、Pod 诊断、端口转发，并支持只读与非破坏性安全模式。 | `MIT` | 1,617 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-kubernetes` |
| [Terraform MCP 服务器](mcps/terraform-mcp-server) | HashiCorp 官方 Terraform MCP 服务器，支持 Registry 检索、IaC 模块/Provider 文档查询以及 HCP Terraform / Enterprise 工作区自动化管理。 | `MPL-2.0` | 1,564 | `PASS` (2026-12-02) | `mcps/terraform-mcp-server` |
| [Cloudflare MCP Server](mcps/cloudflare-mcp) | Cloudflare 官方 MCP 服务器，通过 Code Mode 高效检索 2500+ Cloudflare API 并在隔离沙箱中安全调用。 | `Apache-2.0` | 1,223 | `PASS` (2026-12-02) | `mcps/cloudflare-mcp` |
| [StackQL 云资源 SQL MCP 服务](mcps/stackql-mcp) | 官方 StackQL MCP 服务器，支持通过标准 SQL 查询、配置和运维 40 余种云平台与 SaaS API 资源。 | `MIT` | 1,145 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/stackql-mcp` |
| [SSH 远程运维 MCP 服务](mcps/ssh-mcp-server) | 基于 SSH/SFTP 的 MCP 服务器，支持多主机管理、~/.ssh/config 复用、命令黑白名单控制、文件读写及后台长任务调度。 | `ISC` | 1,104 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ssh-mcp-server` |
| [MCP-NixOS](mcps/mcp-nixos) | 实时查询 NixOS 软件包、配置选项、Home Manager、nix-darwin、FlakeHub 及 NixHub 版本历史的 FastMCP 服务器。 | `MIT` | 893 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-nixos` |
| [Docker MCP 服务器](mcps/mcp-server-docker) | 基于 Docker SDK 的 Python MCP 服务器，支持通过本地套接字或 SSH 管理容器、镜像、网络与数据卷，并提供自然语言编排提示词及容器日志与状态资源。 | `GPL-family` | 762 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-docker` |
| [ProxmoxMCP-Plus](mcps/proxmoxmcp-plus) | 用于安全管理 Proxmox VE 虚拟机、LXC 容器、快照、备份与存储的 MCP 及 OpenAPI 服务器，内置命令策略与异步任务追踪。 | `MIT` | 682 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/proxmoxmcp-plus` |
| [Secure MCP Tunnel Client & Tunnel MCP](mcps/tunnel-client-mcp) | OpenAI 官方安全 MCP 隧道客户端与 Tunnel MCP 服务器，无需公网暴露即可将本地或内网 MCP 服务安全接入 ChatGPT 与 Codex。 | `Apache-2.0` | 670 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/tunnel-client-mcp` |
| [Coolify MCP 服务器](mcps/coolify-mcp) | 面向自托管 PaaS 平台 Coolify 的 MCP 服务器，提供 46 个部署、诊断与运维工具。 | `MIT` | 632 | `PASS` (2026-12-02) | `mcps/coolify-mcp` |
| [Argo CD 官方 MCP 服务器](mcps/mcp-for-argocd) | Argo Proj 官方 MCP 服务器，用于管理 Argo CD 应用、集群状态、资源同步与工作负载日志。 | `Apache-2.0` | 612 | `PASS` (2026-12-02) | `mcps/mcp-for-argocd` |
| [MCP 服务网关](mcps/mcp-server-gateway) | 企业级 MCP 网关与 OAuth 认证参考栈，内置 Redis 会话、PII 敏感信息防护及 Artifactory/GitHub/Drive 示例服务端。 | `Apache-2.0` | 584 | `PASS` (2026-12-02) | `mcps/mcp-server-gateway` |
| [MCP SSH 管理器](mcps/mcp-ssh-manager) | 支持人工审批、加密凭证库和实时审计日志的 SSH MCP 服务器，可安全执行远程命令与文件传输。 | `MIT` | 559 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-ssh-manager` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-git-project-management"></a>
#### 🌿 代码托管与项目管理 (7)

_GitHub/GitLab 仓库协作、工单看板、迭代管理与版本发布协同。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Git 仓库操作 MCP 服务器](mcps/git-mcp) | 官方 Git 仓库管理 MCP 服务器，支持状态查询、Diff 对比、提交历史、分支与远程仓库查看，以及暂存、提交、切换分支和合并操作。 | `MIT` | 92,428 | `PASS` (2026-12-02) | `mcps/git-mcp` |
| [GitLab MCP Server (@zereight/mcp-gitlab)](mcps/gitlab-mcp) | 提供 291 个 GitLab REST/GraphQL 工具的 MCP 服务器，支持项目、合并请求、议题、CI 流水线与 Wiki 管理及按需工具发现。 | `MIT` | 2,133 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/gitlab-mcp` |
| [Atlassian MCP Server](mcps/atlassian-mcp-server) | 官方远程 MCP 服务器，通过 OAuth 2.1 或 API 令牌安全连接 Jira、Confluence、JSM、Bitbucket、Compass 与 Loom。 | `Apache-2.0` | 1,204 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/atlassian-mcp-server` |
| [Trello MCP 服务器](mcps/mcp-server-trello) | 支持 Trello 看板、列表、卡片、清单、自定义字段与附件管理的 MCP 服务器，内置限流与工作区隔离。 | `MIT` | 447 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-trello` |
| [Azure DevOps MCP Server](mcps/mcp-server-azure-devops) | 支持 Azure DevOps 云端与本地版的 MCP 服务器，提供 77 个工具（工作项、仓库、PR、流水线、Wiki 等）及默认 Spotlighting 防护。 | `MIT` | 406 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-azure-devops` |
| [Plane MCP Server](mcps/plane-mcp-server) | Plane 官方 MCP 服务器，用于管理项目、工作项、迭代周期、模块与发布等研发协作流程。 | `MIT` | 379 | `PASS` (2026-12-02) | `mcps/plane-mcp-server` |
| [MCP Git Ingest](mcps/mcp-git-ingest) | 通过克隆 Git 仓库来读取目录树与关键文件内容的 MCP 服务器，具备路径防逃逸与主机白名单限制。 | `MIT` | 315 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-git-ingest` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-ai-ml-model-ops"></a>
#### 🤖 AI 模型与训练评测 (1)

_模型仓库、数据集管理、微调训练、评测基准与推理服务接入。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Hugging Face MCP Server](mcps/hf-mcp-server) | Hugging Face 官方 MCP 服务器，支持检索与操作 Hub 模型、数据集、Spaces、论文及 Jobs。 | `MIT` | 326 | `PASS` (2026-12-02) | `mcps/hf-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-security-compliance-audit"></a>
#### 🛡️ 安全扫描与合规审计 (4)

_静态安全审计、供应链风险检测、密钥泄漏防护与漏洞排查。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [BLA (Blind LLM Agents) MCP](mcps/bla-mcp) | 面向 JS、WASM、Python、SQLite、ASAR 与原生构建产物的防御性审计及抗 AI 逆向加固 CLI 与 MCP 服务器。 | `MIT` | 7,460 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/bla-mcp` |
| [jshookmcp（JS 逆向与安全分析 MCP）](mcps/jshookmcp) | 面向 AI 智能体的搜索优先型 JavaScript 逆向工程与安全分析 MCP 服务器，集成浏览器 Hook、CDP 调试、反混淆与 WASM 分析工具。 | `GPL-family` | 2,140 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/jshookmcp` |
| [CVE MCP Server](mcps/cve-mcp-server) | 集成 24 个安全情报 API 的生产级 CVE MCP 服务器，支持漏洞情报查询、EPSS/KEV 风险评分、依赖扫描与威胁分析。 | `Apache-2.0` | 1,798 | `PASS` (2026-12-02) | `mcps/cve-mcp-server` |
| [SonarQube MCP Server](mcps/sonarqube-mcp-server) | SonarSource 官方 MCP 服务器，集成 SonarQube Server/Cloud，支持 AI 代理开展代码质量、安全漏洞及代码片段静态分析。 | `PROPRIETARY` | 697 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/sonarqube-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-finance-research-quant"></a>
#### 📈 金融投研与市场分析 (11)

_财报解析、估值建模、行情数据获取与行业投研报告。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [TradingMCP 市场分析服务器](mcps/tradingmcp) | 提供行情报价、期权链、主力资金分析、前向步进回测及 Marketaux 新闻情绪等 13 项工具的 Python MCP 服务器。 | `MIT` | 5,361 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/tradingmcp` |
| [Financial Datasets MCP Server](mcps/mcp-server) | 通过 Financial Datasets API 获取公司财务报表、股票与加密货币价格、SEC 申报文件及市场新闻的 MCP 服务器。 | `MIT` | 2,332 | `PASS` (2026-12-02) | `mcps/mcp-server` |
| [AKTools MCP](mcps/aktools-mcp) | AKShare 官方金融数据 MCP 服务器，支持自然语言检索财经接口、查看参数并拉取或导出行情财务数据。 | `MIT` | 1,588 | `PASS` (2026-12-02) | `mcps/aktools-mcp` |
| [AI-Trader 量化回测 MCP 服务](mcps/ai-trader-mcp) | 基于 Backtrader 的量化交易回测与多市场行情获取 MCP 服务器，内置 20 余种策略并支持美股、台股、加密货币与外汇。 | `GPL-family` | 1,146 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ai-trader-mcp` |
| [Alpaca 官方交易 MCP 服务](mcps/alpaca-mcp-server) | Alpaca 官方基于 FastMCP 构建的交易与行情 MCP 服务器，支持股票、ETF、期权、加密货币交易及组合管理。 | `MIT` | 1,140 | `PASS` (2026-12-02) | `mcps/alpaca-mcp-server` |
| [FinanceMCP 金融数据 MCP 服务器](mcps/financemcp) | 多市场金融数据 MCP 服务器，集成 Tushare、Binance、Twingly 与 Qveris，提供股票、基金、宏观经济指标与财经新闻查询能力。 | `MIT` | 876 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/financemcp` |
| [MetaTrader 5 交易 MCP 服务器](mcps/metatrader-mcp-server) | 连接 AI 助手与 MetaTrader 5 平台的 MCP 服务器，支持查询行情数据、账户资金与持仓，并自动下单或平仓管理交易。 | `MIT` | 862 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/metatrader-mcp-server` |
| [MaverickMCP](mcps/maverick-mcp) | 基于 Yahoo Finance 的本地股票分析 MCP 服务器，支持行情查询、技术指标分析、投资组合追踪与 Python 回测（核心工具无需 API Key）。 | `MIT` | 737 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/maverick-mcp` |
| [SEC EDGAR MCP](mcps/sec-edgar-mcp) | 用于查询和解析美国 SEC EDGAR 财报文件、XBRL 财务数据及内部人交易的 MCP 服务器。 | `GPL-family` | 390 | `PASS` (2026-12-02) | `mcps/sec-edgar-mcp` |
| [Kite MCP 服务器](mcps/kite-mcp-server) | Zerodha Kite Connect 官方 MCP 服务器，支持查询印度市场实时与历史行情、持仓保证金及管理普通订单和 GTT 条件单。 | `MIT` | 338 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/kite-mcp-server` |
| [Qanat MCP](mcps/qanat-mcp) | 基于 DuckDB/Parquet 的时点（Point-in-Time）投研数据平台与 MCP 服务器，支持解析 SEC EDGAR 财报并回测历史筛选指标。 | `MIT` | 336 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/qanat-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-agent-workflow-orchestration"></a>
#### work 智能体工作流与编排 (9)

_技能路由规范、多宿主工具映射以及智能体执行编排工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [PAL MCP 服务器](mcps/pal-mcp-server) | 多模型协同编排 MCP 服务器，将编程智能体连接至 Gemini、OpenAI、Grok、OpenRouter、Ollama 及外部 AI CLI。 | `Apache-2.0` | 11,869 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/pal-mcp-server` |
| [MCPHub](mcps/mcphub) | 开源自托管 MCP 网关与控制面，提供语义智能路由、分用户凭据隔离、OAuth 2.0、可观测日志与 Web 管理台。 | `Apache-2.0` | 2,790 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcphub` |
| [Gemini MCP Tool](mcps/gemini-mcp-tool) | 支持 AI 助手将大型代码库分析、文件检查与头脑风暴任务委派给 Google Gemini CLI 或 Antigravity CLI 的 MCP 服务器。 | `MIT` | 2,316 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/gemini-mcp-tool` |
| [n8n MCP 服务](mcps/n8n-mcp-server) | 基于 TypeScript 的 stdio MCP 服务器，通过 n8n REST API 实现工作流增删改查、启停、执行记录管理与 Webhook 触发。 | `MIT` | 1,629 | `PASS` (2026-12-02) | `mcps/n8n-mcp-server` |
| [MCP 代理服务器（tbxark/mcp-proxy）](mcps/tbxark-mcp-proxy) | 基于 Go 的 MCP 代理服务器，将多个 stdio、SSE 与 Streamable HTTP MCP 服务聚合为统一 HTTP 入口，支持 Bearer 鉴权、OAuth 2.1 令牌持久化与工具过滤。 | `MIT` | 749 | `PASS` (2026-12-02) | `mcps/tbxark-mcp-proxy` |
| [Codex MCP 服务器](mcps/codex-mcp-server) | 封装 OpenAI Codex CLI 的 stdio MCP 服务器，支持多轮会话、代码审查与网页检索。 | `NOASSERTION` | 650 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/codex-mcp-server` |
| [Claw Orchestrator MCP 服务器](mcps/claw-orchestrator-mcp) | 统一编排 Claude Code、Codex、OpenCode 与 ACP 代理的多引擎运行时 MCP 服务器。 | `MIT` | 631 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/claw-orchestrator-mcp` |
| [MCP 顺序思考工具服务器](mcps/mcp-sequentialthinking-tools) | 轻量级顺序思考 MCP 服务器，支持分会话推理草稿、分支修订追踪及工具调用计划校验。 | `MIT` | 587 | `PASS` (2026-12-02) | `mcps/mcp-sequentialthinking-tools` |
| [MCP Hub 聚合管理服务器](mcps/mcp-hub) | 集中式 MCP 服务器管理器与统一 `/mcp` 代理，负责管理多个 stdio 与远程 MCP 服务器并路由工具、资源与提示词。 | `MIT` | 528 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-hub` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-education-learning-guides"></a>
#### 🎓 教学引导与学习资源 (2)

_产品新手引导、交互式教程推荐、课程检索与学习资源导航。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Anki MCP 服务器](mcps/anki-mcp-server) | 通过 AnkiConnect 连接 Anki 的 MCP 服务器，提供 53 个工具用于间隔重复复习、笔记编辑与牌组管理。 | `MIT` | 587 | `PASS` (2026-12-02) | `mcps/anki-mcp-server` |
| [Erick Wendel Contributions MCP Server](mcps/erickwendel-contributions-mcp) | 通过公开 GraphQL API 查询 Erick Wendel 的技术演讲、博客文章、视频及年度活动统计的 MCP 服务器。 | `MIT` | 404 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/erickwendel-contributions-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-critical-thinking-verification"></a>
#### 🧐 批判性思考与事实验证 (1)

_事实核查提示、推理假设质询、缺失上下文识别与 AI 输出审慎评估。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Vibe Check MCP 服务器](mcps/vibe-check-mcp-server) | 为 AI 智能体提供元认知反思与对齐检查、防止过度设计与推理固化的 MCP 服务器。 | `MIT` | 507 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/vibe-check-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-mcp-server-development"></a>
#### plug MCP 服务器开发 (7)

_专注于 Model Context Protocol (MCP) 服务器的架构设计、SDK 实现、Schema 规范与评测工具构建。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Everything MCP 测试参考服务器](mcps/everything-mcp) | 官方 MCP 全特性参考测试服务器，涵盖工具、资源、提示词、采样、任务与事件机制，支持 stdio 与 Streamable HTTP。 | `MIT` | 92,428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/everything-mcp` |
| [mcp-proxy](mcps/mcp-proxy) | 支持 stdio 与 SSE / Streamable HTTP 协议互通的 Python MCP 代理桥接器，支持 Bearer 鉴权、OAuth2 与命名服务配置。 | `MIT` | 2,850 | `PASS` (2026-12-02) | `mcps/mcp-proxy` |
| [Unla MCP Gateway](mcps/unla-mcp) | 轻量级 Go MCP 网关，无需修改代码即可通过 YAML 配置将现有 REST API 与 MCP 服务转换为 SSE 和 Streamable HTTP MCP 端点。 | `MIT` | 2,270 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/unla-mcp` |
| [MCP Tools (mcptools)](mcps/mcptools) | Go 编写的 MCP 命令行与服务端工具集，支持工具调试、交互式 Shell、项目脚手架，以及 stdio 模式的 mock、proxy 和 guard 过滤代理服务。 | `MIT` | 1,634 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcptools` |
| [MCP Server Bash SDK](mcps/mcp-server-bash-sdk) | 仅依赖 Bash 与 jq 的零重型运行时 MCP（2026-07-28 规范）服务端 SDK 及可运行示例服务器。 | `MIT` | 517 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-bash-sdk` |
| [Django MCP Server](mcps/django-mcp-server) | 通过 WSGI/ASGI 和 stdio 将 Django 模型与 DRF API 暴露为 MCP 工具的扩展。 | `MIT` | 392 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/django-mcp-server` |
| [Paws-on-MCP](mcps/paws-on-mcp) | 实现 MCP 2025-03-26 规范（工具、资源、提示词、Roots 与采样）并集成 HackerNews/GitHub 的参考服务端。 | `NOASSERTION` | 327 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/paws-on-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-mobile-app-development"></a>
#### smar 移动应用开发 (7)

_iOS、Android、React Native、Expo 等跨平台移动应用开发与性能优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Mobile MCP](mcps/mobile-mcp) | 跨平台移动设备自动化 MCP 服务器，通过无障碍树与截图驱动 iOS/Android 模拟器及真机。 | `Apache-2.0` | 11,053 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mobile-mcp` |
| [MobileBuildMCP](mcps/mobilebuildmcp) | Sentry 官方维护的 MCP 服务器与 CLI，为 AI 智能体提供 iOS 和 macOS Xcode 项目构建、模拟器管理及应用调试工具。 | `MIT` | 6,619 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mobilebuildmcp` |
| [Apple Docs MCP](mcps/apple-docs-mcp) | 用于检索 Apple 开发者文档、Swift/Objective-C API、框架索引与 WWDC 视频资料的 MCP 服务器。 | `MIT` | 1,391 | `PASS` (2026-12-02) | `mcps/apple-docs-mcp` |
| [Android MCP](mcps/android-mcp) | 通过 ADB 让 AI 智能体检查界面元素树、截取屏幕并自动化操作 Android 真机或模拟器的 MCP 服务器。 | `MIT` | 941 | `PASS` (2026-12-02) | `mcps/android-mcp` |
| [Phone Harness 移动设备 MCP 服务器](mcps/phone-harness-mcp) | 让 AI 智能体通过截图、UI 元素识别、点击、输入和启动应用等方式操控云端真实 iPhone 与 Android 模拟器的 MCP 服务器。 | `MIT` | 854 | `PASS` (2026-12-02) | `mcps/phone-harness-mcp` |
| [Android Pilot MCP](mcps/android-mcp-server) | 通过 adb 控制 Android 手机或模拟器的 MCP 服务器，基于无障碍树元素引用进行点击、滑动、输入、截图与 shell 操作。 | `Apache-2.0` | 817 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/android-mcp-server` |
| [Xcode MCP Server](mcps/xcode-mcp-server) | 用于在 macOS 上管理 Xcode 项目、构建测试、操作 iOS 模拟器及 SPM/CocoaPods 的 MCP 服务器。 | `MIT` | 385 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/xcode-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-academic-research-papers"></a>
#### book 学术研究与论文 (4)

_学术论文检索、arXiv/PDF/Markdown 阅读、引文元数据查询及科研文献工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [arXiv MCP Server](mcps/arxiv-mcp-server) | 本地 arXiv 学术文献 MCP 服务器，支持论文检索、全文下载、原始 LaTeX 分节阅读与 BibTeX 引用导出。 | `Apache-2.0` | 3,317 | `PASS` (2026-12-02) | `mcps/arxiv-mcp-server` |
| [Zotero MCP](mcps/zotero-mcp) | 内置 Streamable HTTP MCP 服务器的 Zotero 7+ 插件，支持文献检索、PDF 全文提取、批注分析、语义搜索与引文生成。 | `MIT` | 1,302 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/zotero-mcp` |
| [Anna's Archive MCP 服务器](mcps/annas-mcp) | 用于从 Anna's Archive 检索书籍与学术论文（支持 DOI 查询）并下载文档的 Go 语言 MCP 服务器及命令行工具。 | `NOASSERTION` | 1,153 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/annas-mcp` |
| [Google Scholar MCP 服务器](mcps/google-scholar-mcp-server) | 用于检索 Google Scholar 学术论文、高级条件筛选及作者引用信息的 MCP 服务器。 | `NOASSERTION` | 436 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/google-scholar-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-payment-ecommerce"></a>
#### cred 支付与电商交易 (1)

_支付接入、计费账单、结账流程、多边分账、KYC 认证及电商交易变现工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [NorthCinder MCP 购物代理服务器](mcps/northcinder-mcp) | 本地优先的 MCP 购物代理服务器，支持跨店铺商品证据比价、中立排序审计，并在结账前强制执行买家签名确认。 | `MIT` | 1,149 | `PASS` (2026-12-02) | `mcps/northcinder-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-marketing-growth"></a>
#### tren 营销与增长运营 (1)

_涵盖 B2B 冷启动外联、社区增长、竞品情报分析、SEO 优化、文案撰写与增长营销的工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Reverse Engineer Marketing MCP](mcps/reverse-engineer-marketing-mcp) | 通过单个链接抓取竞品广告库、社媒、SEO、创始人动态与转化漏斗的公开证据，生成带引证的增长策略 MCP 服务器。 | `MIT` | 1,316 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/reverse-engineer-marketing-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-personal-productivity"></a>
#### chec 个人效率与专注辅助 (1)

_认知无障碍、ADHD 友好排版、专注力辅助与个人任务执行工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Todoist MCP 服务器](mcps/todoist-mcp-server) | 对接 Todoist API 的 MCP 服务器，支持以自然语言创建、查询、更新、完成及删除待办任务。 | `MIT` | 392 | `PASS` (2026-12-02) | `mcps/todoist-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-backend-api-development"></a>
#### serv 后端与 API 开发 (2)

_后端服务脚手架、REST/GraphQL API 设计、路由校验与服务端框架实践。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [OpenAPI MCP 服务器](mcps/openapi-mcp-server) | 基于 Cloudflare Workers 的 Streamable HTTP MCP 服务器，可通过 openapisearch.com 检索与摘要 OpenAPI 规范。 | `MIT` | 906 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/openapi-mcp-server` |
| [Rails MCP 服务器](mcps/rails-mcp-server) | 基于 Ruby gem 的 Rails 项目 MCP 服务器，支持渐进式工具发现与路由、模型、数据库 Schema 及控制器深度解析。 | `MIT` | 574 | `PASS` (2026-12-02) | `mcps/rails-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-os-system-utilities"></a>
#### hard 系统工具与磁盘维护 (2)

_本地操作系统诊断、磁盘存储分析、缓存清理与桌面环境维护工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CrossPaste MCP Server](mcps/crosspaste-desktop-mcp) | CrossPaste 桌面剪贴板工具内置的本地 MCP 服务，通过 HTTP/SSE 提供剪贴板历史检索、标签查询、统计与新增条目能力。 | `GPL-family` | 2,757 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/crosspaste-desktop-mcp` |
| [Linux MCP Server](mcps/linux-mcp-server) | RHEL Lightspeed 出品的只读 Linux 系统诊断、SSH 远程巡检与排错 MCP 服务器。 | `Apache-2.0` | 330 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/linux-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-social-media-marketing"></a>
#### shar 社交媒体与内容分发 (4)

_社交媒体账号管理、视频与图文发布、定时排期及创作者内容分发工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [文颜 MCP 服务器](mcps/wenyan-mcp) | 支持使用内置或自定义主题自动排版 Markdown 文章，并上传图片及发布草稿至微信公众号的 MCP 服务器。 | `Apache-2.0` | 1,366 | `PASS` (2026-12-02) | `mcps/wenyan-mcp` |
| [Reddit MCP Buddy](mcps/reddit-mcp-buddy) | 简洁的 Reddit MCP 服务器，支持版块浏览、帖子检索、用户分析及需显式开启的发帖评论功能（需已获批的 Reddit API 凭证）。 | `MIT` | 920 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/reddit-mcp-buddy` |
| [YouTube MCP 服务器](mcps/youtube-mcp-server) | 基于 YouTube Data API v3 的 MCP 服务器，支持视频检索、字幕获取、频道与创作者分析。 | `MIT` | 615 | `PASS` (2026-12-02) | `mcps/youtube-mcp-server` |
| [Reddit MCP 服务器](mcps/reddit-mcp-server) | 支持无密钥 RSS/Arctic Shift 浏览与检索，以及 OAuth 认证发帖、评论、防刷屏安全模式和机器人声明的 Reddit MCP 服务器。 | `MIT` | 352 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/reddit-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-systems-programming"></a>
#### cpu 系统编程与原生开发 (1)

_底层系统编程、现代 C/C++ 与原生代码开发、内存管理、SIMD 优化、并发编程及原生构建工具链。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CPU 性能工程 MCP 服务器](mcps/cpu-performance-engineering-mcp) | 索引 CPU 性能工程一手文献、可复现 C 基准测试以及 perf 与编译器诊断分析的本地 MCP 服务器。 | `MIT` | 1,168 | `PASS` (2026-12-02) | `mcps/cpu-performance-engineering-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-penetration-testing"></a>
#### shie 渗透测试与红队评估 (3)

_授权渗透测试、红队评估方法论、攻防演练工具手册与对抗模拟。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [HexStrike AI MCP](mcps/hexstrike-ai-mcp) | 基于 FastMCP 的网络安全自动化服务器，将 AI 智能体桥接至 150 余款本地渗透测试、侦察、Web、云安全及 CTF 工具。 | `MIT` | 14,084 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/hexstrike-ai-mcp` |
| [MCP Kali Server](mcps/mcp-kali-server) | 用于授权渗透测试与 CTF 场景的 FastMCP 桥接工具，将 AI 智能体连接至 Kali Linux 工具 API 服务。 | `MIT` | 889 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-kali-server` |
| [BurpMCP-Ultra](mcps/burpmcp-ultra) | 面向 Burp Suite Pro 的原生 Kotlin MCP 扩展，提供代理、扫描、模糊测试、JWT/IDOR 与 OOB 等 149 个安全测试工具。 | `MIT` | 322 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/burpmcp-ultra` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-seo-growth-marketing"></a>
#### Sear SEO 与增长营销 (2)

_关键词研究、排名追踪、技术 SEO 审计、Search Console 数据分析及自然搜索与付费广告协同优化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google Search Console MCP Server](mcps/mcp-gsc) | 连接 Google Search Console 与 AI 助手的 MCP 服务器，支持搜索分析、URL 索引检查与站点地图管理。 | `MIT` | 2,320 | `PASS` (2026-12-02) | `mcps/mcp-gsc` |
| [SEOMonster MCP 服务器](mcps/seo-monster-mcp) | 本地优先的 SEO 工作流 MCP 服务器，集成 Google Search Console、GA4、PageSpeed、Cloudflare 与 IndexNow，提供 70 个只读优先工具。 | `MIT` | 480 | `PASS` (2026-12-02) | `mcps/seo-monster-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-digital-marketing-ads"></a>
#### 📣 数字营销与广告投放 (3)

_面向 Google、Meta 等效果营销平台的广告账户结构审计、广告文案变体生成、附加信息核查与 A/B 测试分析。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Meta Ads MCP 服务器](mcps/meta-ads-mcp) | 用于 Meta Ads（Facebook 与 Instagram）广告系列管理、创意测试、受众定向及效果洞察分析的 MCP 服务器。 | `Apache-2.0` | 1,395 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/meta-ads-mcp` |
| [Google Ads MCP Server](mcps/mcp-google-ads) | 连接 Google Ads API 的 MCP 服务器，支持通过自然语言查询账户、广告系列表现、关键词分析与自定义 GAQL 查询。 | `MIT` | 727 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-google-ads` |
| [Facebook Ad Library MCP](mcps/facebook-ads-library-mcp) | 无需 API 令牌，使用 Crawl4AI 与无头 Chromium 抓取公开 Facebook 广告资料库中的广告文案、落地页与创意数据的 MCP 服务器。 | `MIT` | 311 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/facebook-ads-library-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-startup-business-validation"></a>
#### rock 创业与商业验证 (1)

_市场空白分析、客户需求验证、产品方案设计与上市启动规划。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Idea Reality MCP](mcps/idea-reality-mcp) | 在编码前自动检索 GitHub、HN、npm、PyPI 与 Stack Overflow，返回 0-100 竞品存在度评分与趋势分析的 MCP 服务器。 | `MIT` | 834 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/idea-reality-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-local-filesystem-ops"></a>
#### fold 本地文件系统操作 (3)

_受目录权限约束的本地文件系统读写、文本编辑、目录遍历与文件管理工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Filesystem 本地文件系统 MCP 服务器](mcps/filesystem-mcp) | 官方本地文件系统 MCP 服务器，支持在指定的允许目录或只读目录范围内安全地读取、写入、编辑、移动与搜索文件和目录。 | `MIT` | 92,428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/filesystem-mcp` |
| [Coding Tools MCP](mcps/coding-tools-mcp) | 受限于单一工作区的编程工具 MCP 服务器，提供文件读写检索、原子化多文件补丁、Git 查询与权限受控的终端执行能力。 | `Apache-2.0` | 1,230 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/coding-tools-mcp` |
| [MCP Filesystem Server (Go)](mcps/mcp-filesystem-server) | 基于 Go 的本地文件系统 MCP 服务器，通过严格目录白名单与符号链接校验提供安全的文件读写、搜索与目录管理能力。 | `MIT` | 699 | `PASS` (2026-12-02) | `mcps/mcp-filesystem-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-agent-memory-context"></a>
#### brai 智能体记忆与知识图谱 (8)

_持久化 AI 助手记忆、知识图谱、实体关系存储与跨会话上下文保持工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Memory 知识图谱记忆 MCP 服务器](mcps/memory-mcp) | 官方持久化记忆 MCP 服务器，基于本地 JSONL 知识图谱存储实体、关系与观察记录，支持多进程文件锁与跨会话上下文记忆。 | `MIT` | 92,428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/memory-mcp` |
| [MCP Sequential Thinking](mcps/mcp-sequential-thinking) | 基于 SQLite 持久化存储的本地 MCP 工作笔记服务器，支持可恢复会话、决策记录、证据追踪与后续行动管理。 | `MIT` | 961 | `PASS` (2026-12-02) | `mcps/mcp-sequential-thinking` |
| [Memory Bank MCP 服务器](mcps/memory-bank-mcp) | 支持多项目隔离与路径安全校验的远程记忆库（Memory Bank）MCP 服务器。 | `MIT` | 926 | `PASS` (2026-12-02) | `mcps/memory-bank-mcp` |
| [projectmem MCP](mcps/projectmem-mcp) | 面向编程智能体的本地优先 MCP 记忆服务器，记录问题、尝试、修复与决策并在重复踩坑前发出警告。 | `MIT` | 886 | `PASS` (2026-12-02) | `mcps/projectmem-mcp` |
| [OKF Agent Memory MCP](mcps/okf-agent-memory-mcp) | 基于 Go 与 Git 原生 Open Knowledge Format (OKF) 的持久记忆 MCP 服务器，支持亚毫秒级 BM25 检索。 | `MIT` | 880 | `PASS` (2026-12-02) | `mcps/okf-agent-memory-mcp` |
| [MegaMemory 项目知识图谱 MCP 服务器](mcps/megamemory-mcp) | 基于本地 SQLite 与语义向量嵌入，为编程智能体提供跨会话持久化项目知识图谱的 MCP 服务器。 | `MIT` | 853 | `PASS` (2026-12-02) | `mcps/megamemory-mcp` |
| [ATLAS MCP 服务器](mcps/atlas-mcp-server) | 基于 Neo4j 图数据库的 LLM 智能体任务与知识管理 MCP 服务器，采用项目、任务、知识三层架构。 | `Apache-2.0` | 481 | `PASS` (2026-12-02) | `mcps/atlas-mcp-server` |
| [Graphlit MCP 服务器](mcps/graphlit-mcp-server) | 官方 Graphlit MCP 服务器，可将 Slack、Discord、Notion、云盘、网页与代码库接入支持 RAG 与知识图谱检索的知识库。 | `MIT` | 377 | `PASS` (2026-12-02) | `mcps/graphlit-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-time-timezone-utilities"></a>
#### Cloc 时间与时区工具 (1)

_提供当前时间查询、日期时间计算及 IANA 时区转换工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Time MCP 时间与时区服务](mcps/time-mcp) | 官方 MCP 参考服务器，提供当前时间查询、回溯时间计算与 IANA 时区转换功能。 | `MIT` | 92,428 | `PASS` (2026-12-02) | `mcps/time-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-reverse-engineering"></a>
#### bina 逆向工程与二进制分析 (10)

_原生可执行文件的反汇编、反编译、固件分析、调试与二进制逆向工程工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [IDA Pro MCP](mcps/ida-pro-mcp) | 将 IDA Pro 与无头 idalib 工作进程桥接至 AI 智能体的 MCP 服务器，支持反汇编、Hex-Rays 反编译、类型恢复与调试分析。 | `MIT` | 13,664 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ida-pro-mcp` |
| [Ghidra MCP Server](mcps/ghidra-mcp) | 为 AI 提供反编译、P-code 分析、反汇编与调试器集成等 200 余项逆向工程工具的 Ghidra MCP 服务器与桥接程序。 | `Apache-2.0` | 6,412 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ghidra-mcp` |
| [JS 逆向工程 MCP 服务器](mcps/js-reverse-mcp) | 面向 AI Agent 的 JavaScript 逆向工程 MCP 服务器，支持有头 Chrome 调试、断点、网络/WebSocket 分析及 Patchright 反检测。 | `Apache-2.0` | 3,112 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/js-reverse-mcp` |
| [x64dbg-MCP Server](mcps/x64dbg-mcp-server) | 基于 Zig 的 x64dbg 原生 MCP 插件，通过 Streamable HTTP/SSE 与 Bearer 认证提供 80 项逆向分析与调试控制工具。 | `MIT` | 2,937 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/x64dbg-mcp-server` |
| [Cheat Engine MCP Bridge](mcps/cheatengine-mcp-bridge) | 将 AI 智能体连接到 Cheat Engine 的 Windows MCP 桥接服务器，用于内存扫描、指针链解析、反汇编与逆向调试。 | `MIT` | 1,883 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/cheatengine-mcp-bridge` |
| [Reverify MCP 服务器](mcps/reverify-mcp) | 面向二进制逆向工程的确定性验证 MCP 服务器，对照 PE/ELF/Mach-O 实际字节核验 AI 假设并将已验证事实持久化至账本。 | `MIT` | 1,358 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/reverify-mcp` |
| [ReVa (Ghidra 逆向工程助手 MCP)](mcps/reverse-engineering-assistant-mcp) | 基于 Ghidra 的 MCP 服务器与 stdio 桥接器（ReVa），支持 AI 辅助二进制反编译、交叉引用、程序对比及 PyGhidra 脚本分析。 | `Apache-2.0` | 990 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/reverse-engineering-assistant-mcp` |
| [IDA Pro MCP 服务器 (ida-mcp-rs)](mcps/ida-mcp-rs) | 基于 Rust 开发的无头 IDA Pro MCP 服务器，支持 Hex-Rays 反编译、Apple DSC 加载、工作进程池与 IDAPython 脚本。 | `MIT` | 917 | `PASS` (2026-12-02) | `mcps/ida-mcp-rs` |
| [JADX MCP 服务器](mcps/jadx-mcp-server) | 连接 JADX-AI-MCP GUI 插件的 Python MCP 服务器，支持实时 Android APK 反编译、Manifest 解析、重命名重构与调试分析。 | `Apache-2.0` | 864 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/jadx-mcp-server` |
| [GhidrAssistMCP](mcps/ghidrassistmcp) | 面向 Ghidra 12+ 的原生 MCP 服务器扩展，通过本地 HTTP/SSE 提供 103 个反编译、符号与二进制逆向分析工具。 | `MIT` | 823 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ghidrassistmcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-eda-pcb-design"></a>
#### cpu EDA 与 PCB 设计 (2)

_电子设计自动化（EDA）、原理图绘制、PCB 布局布线、DRC/ERC 验证与硬件 CAD 工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [KiCAD MCP 服务器](mcps/kicad-mcp-server) | 面向 KiCad 9/10 的电子设计自动化 MCP 服务器，支持原理图、PCB 布局布线、DRC/ERC 检查及生产文件导出。 | `MIT` | 3,670 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/kicad-mcp-server` |
| [EDA Agent MCP 服务器](mcps/eda-agent-mcp) | 驱动 Altium Designer、KiCad 与 EasyEDA Pro 实时会话的 MCP 服务器，提供原理图、PCB 布局与器件库自动化工具。 | `Apache-2.0` | 427 | `PASS` (2026-12-02) | `mcps/eda-agent-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-legal-research-law"></a>
#### scal 法律法规与判例检索 (2)

_法律法规检索、判例查询、合规研究及法律条文引用核验工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [韩国法律法规 MCP 服务器](mcps/korean-law-mcp) | 对接韩国法制处官方 Open API 的 MCP 服务器，支持检索法令、判例、条例、条约并对 AI 引用进行原文核验。 | `MIT` | 2,955 | `PASS` (2026-12-02) | `mcps/korean-law-mcp` |
| [台湾法律检索 RAG MCP 服务器](mcps/tw-legal-rag-mcp) | 连接法律侦探远程服务的台湾法律 MCP 服务器与 CLI，支持语义检索 2285 万余份裁判文书、法条与函释并附引用核查。 | `NOASSERTION` | 360 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/tw-legal-rag-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-travel-transportation"></a>
#### trai 出行与交通票务 (3)

_铁路、航班与公共交通时刻表、余票查询、换乘规划及出行检索工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [12306-mcp](mcps/12306-mcp) | 基于 MCP 协议的 12306 铁路车票查询服务，支持车站代码检索、余票查询、中转方案与列车经停站查询（支持 stdio 与 HTTP/SSE）。 | `MIT` | 2,485 | `PASS` (2026-12-02) | `mcps/12306-mcp` |
| [Airbnb 搜索与房源详情 MCP 服务器](mcps/mcp-server-airbnb) | 用于搜索 Airbnb 房源并获取详细设施与价格信息的 MCP 服务器，默认遵循 robots.txt 规范。 | `MIT` | 569 | `PASS` (2026-12-02) | `mcps/mcp-server-airbnb` |
| [12306 火车票查询 MCP 服务器](mcps/mcp-server-12306) | 基于官方 12306 接口的 MCP 服务器，提供余票、票价、车站搜索、经停站与中转换乘查询。 | `MIT` | 428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-12306` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-game-engine-3d-dev"></a>
#### 🎮 游戏引擎与 3D 开发 (4)

_面向 Unreal Engine、Unity 等游戏引擎的 3D 场景编辑、蓝图脚本编排与编辑器自动化插件工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Godot MCP 服务器](mcps/godot-mcp) | 支持 Godot 4.x 的全功能 MCP 服务器，提供 159 个场景编辑、GDScript/C# 校验、无头导出与运行时调试工具。 | `MIT` | 549 | `PASS` (2026-12-02) | `mcps/godot-mcp` |
| [AnkleBreaker Unity MCP 服务器](mcps/unity-mcp-server) | 面向 Unity 编辑器与 Unity Hub 的多智能体 MCP 服务器，提供 340 余个场景构建、编译、性能分析与多人联机测试工具。 | `MIT` | 549 | `PASS` (2026-12-02) | `mcps/unity-mcp-server` |
| [Godot MCP](mcps/ivanmurzak-godot-mcp) | 适用于 Godot 4.3+ .NET 编辑器的 MCP 插件与 CLI，支持 AI 代理通过 RQL 查询和修改场景节点、编写编译脚本并截取视口画面。 | `Apache-2.0` | 395 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ivanmurzak-godot-mcp` |
| [Funplay Unity MCP](mcps/funplay-unity-mcp) | 内置于 Unity 编辑器的 HTTP MCP 服务器（v0.7.9），提供 185 个工具用于场景编辑、UI 审计、Play Mode 输入模拟、视频录制与受护栏保护的 C# 执行。 | `MIT` | 339 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/funplay-unity-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-game-development"></a>
#### Game 游戏开发与 3D 引擎 (3)

_游戏引擎集成、场景与资产自动化、材质着色器管线及交互式 3D 运行时开发工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [MCP Unity 编辑器服务器](mcps/mcp-unity) | 连接 AI 编程助手与 Unity 编辑器的 MCP 插件及 Node.js 桥接服务，支持场景、对象、材质、资源与测试自动化。 | `MIT` | 2,021 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-unity` |
| [Cocos Creator MCP 服务器插件](mcps/cocos-mcp-server) | 面向 Cocos Creator 3.8.6+ 的编辑器扩展，提供 50 个集成 HTTP MCP 工具，覆盖场景、节点、组件、预制体、资源与构建自动化控制。 | `NOASSERTION` | 1,512 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/cocos-mcp-server` |
| [Minecraft MCP 服务器](mcps/minecraft-mcp-server) | 基于 Mineflayer API 的 MCP 服务器，让 AI 助手实时控制 Minecraft Java 版角色执行移动、建造、采集、合成、背包与聊天等操作。 | `Apache-2.0` | 843 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/minecraft-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-scientific-engineering-computing"></a>
#### calc 科学计算与工程仿真 (1)

_科学计算、数值仿真、MATLAB/Simulink 自动化与工程计算工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [MATLAB MCP Server](mcps/matlab-mcp-server) | MathWorks 官方 MATLAB MCP 服务器，支持通过 AI 应用启动 MATLAB、编写运行与测试脚本以及静态代码检查。 | `BSD-2-Clause` | 1,901 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/matlab-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-government-public-data"></a>
#### land 政府与公共开放数据 (2)

_政府开放数据、立法司法公开、政务透明、人口统计与公共部门 API。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [mcp-brasil](mcps/mcp-brasil) | 集成 70 个巴西公共政府 API（533 个工具）及可选本地 DuckDB 数据集的 MCP 服务器，涵盖经济、立法、司法、透明度和环境等领域。 | `MIT` | 1,881 | `PASS` (2026-12-02) | `mcps/mcp-brasil` |
| [Korea Data.go.kr MCP Servers](mcps/data-go-mcp-servers) | 面向韩国公共数据门户（data.go.kr）的 MCP 服务器集合，涵盖企业工商养老金查询、政府采购、企业财报、总统演讲及 MSDS 化学品信息。 | `Apache-2.0` | 402 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/data-go-mcp-servers` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-multimodal-media-generation"></a>
#### spar 多模态媒体生成 (2)

_融合语音合成、声音克隆、图像生成与视频创作的多模态媒体生成服务与工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [ComfyUI MCP 服务器](mcps/comfyui-mcp-server) | 连接本地 ComfyUI 实例的轻量级 MCP 服务器，支持通过对话生成并迭代优化图像、音频与视频工作流。 | `Apache-2.0` | 412 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/comfyui-mcp-server` |
| [Comfy MCP](mcps/comfy-mcp) | Comfy-Org 官方 MCP 服务器，通过 comfy-cli 驱动本地或远程 ComfyUI 执行图像、视频与音频工作流。 | `AGPL-family` | 385 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/comfy-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-smart-home-iot"></a>
#### home 智能家居、物联网与网络硬件 (3)

_智能家居自动化、物联网设备中枢、安防门禁控制与本地网络硬件管理。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [UniFi MCP 服务器](mcps/unifi-mcp-server) | 面向 UniFi Network、Protect 与 Cloud API 的 MCP 服务器，支持只读/预演安全控制与多控制器集群模式。 | `Apache-2.0` | 401 | `PASS` (2026-12-02) | `mcps/unifi-mcp-server` |
| [MikroTik MCP 服务器](mcps/mikrotik-mcp) | 通过 SSH 管理 MikroTik RouterOS 设备的 MCP 服务器，支持防火墙、VLAN、DNS、DHCP、WireGuard 及多设备清单管理。 | `MIT` | 366 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mikrotik-mcp` |
| [Hass-MCP 智能家居助手](mcps/hass-mcp) | 用于查询设备状态、控制智能家居实体、排查自动化故障、查看统计数据并支持实时编辑 Lovelace 仪表盘的 Home Assistant MCP 服务器。 | `MIT` | 353 | `PASS` (2026-12-02) | `mcps/hass-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-osint-global-intelligence"></a>
#### glob 开源情报与全球态势 (2)

_开源情报（OSINT）、地缘政治风险监测、防务航空与海事追踪、自然灾害预警及跨领域态势感知。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [全球态势感知 OSINT MCP 服务](mcps/world-intel-mcp) | 覆盖金融市场、地缘冲突、军事航空、海事航道、自然灾害与网络威胁等 30 余领域的 160 工具实时全球情报 MCP 服务器。 | `MIT` | 1,094 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/world-intel-mcp` |
| [暗网与威胁情报 MCP 服务器](mcps/darknet-mcp-server) | 集成数据泄露查询、勒索软件追踪、恶意软件分析、区块链情报与 Tor .onion 检索的 66 工具威胁情报 MCP 服务器。 | `MIT` | 552 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/darknet-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-cms-website-management"></a>
#### Pane CMS 与建站工具 (1)

_WordPress、Elementor、无头 CMS、可视化页面构建器以及网站内容、插件与主题管理。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [EMCP Tools（Elementor 与 WordPress MCP）](mcps/elementor-mcp) | WordPress 插件及 stdio-HTTP 代理，提供 249+ 免费（Pro 版 606 个）Elementor 页面构建、WooCommerce、内容与站点管理 MCP 工具，具备原生权限校验与回滚审计。 | `GPL-family` | 774 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/elementor-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-3d-modeling-cad"></a>
#### Draf 3D 建模与 CAD 设计 (4)

_二维/三维计算机辅助设计（CAD）、参数化建模、AutoCAD/浩辰CAD/中望CAD 自动化及工程制图工作流。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [CAD-MCP 服务器](mcps/cad-mcp) | 基于 Windows COM 接口的 FastMCP 服务器（v2.0.0），支持控制 AutoCAD、浩辰 CAD 与中望 CAD，提供 35 个绘图、图层、图块、查询、截图及命令直通工具。 | `MIT` | 753 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/cad-mcp` |
| [SolidPilot SolidWorks MCP 服务器](mcps/mcp-server-solidworks) | 通过 Feature Graph IR 将 AI 智能体与 SolidWorks COM API 桥接的 MCP 服务器，支持三维建模、装配与二维工程图自动化。 | `GPL-family` | 550 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-solidworks` |
| [Autodesk Revit MCP 服务器](mcps/mcp-servers-for-revit) | 通过 WebSocket 桥接 C# 插件与 Autodesk Revit 的 MCP 服务器，支持读取、创建、修改与删除 BIM 模型构件及分析工程量。 | `MIT` | 480 | `PASS` (2026-12-02) | `mcps/mcp-servers-for-revit` |
| [AutoCAD MCP Pro](mcps/autocad-mcp) | 支持 Windows 实时 COM 与无头 ezdxf 双引擎的 AutoCAD DWG/DXF 自动化 MCP 服务器。 | `MIT` | 435 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/autocad-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-crm-sales-ops"></a>
#### Brie CRM 与销售运营 (2)

_客户关系管理（CRM）、销售管道、线索、联系人、客户档案、开票及营销推广运营。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [NextCRM MCP 服务器](mcps/nextcrm-app-mcp) | 可自托管的 Next.js + PostgreSQL 开源 CRM（v0.49.1），内置 Streamable HTTP MCP 服务器（/api/mcp/mcp），提供基于角色与令牌权限的客户、项目、营销与报表工具。 | `MIT` | 749 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/nextcrm-app-mcp` |
| [Odoo ERP MCP 服务器](mcps/mcp-server-odoo) | 对接 Odoo ERP 系统的 MCP 服务器，支持记录检索、创建更新、服务端聚合与业务流程操作。 | `MPL-2.0` | 423 | `PASS` (2026-12-02) | `mcps/mcp-server-odoo` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-health-fitness-tracking"></a>
#### hear 健康、运动与生物数据 (1)

_个人健康指标、Apple Health 与可穿戴设备导出数据、睡眠、运动及生物特征分析工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Apple Health MCP 服务器](mcps/apple-health-mcp) | 本地优先的 Apple Health MCP 服务器，通过 DuckDB 与只读 SQL 查询睡眠、运动与心率导出数据。 | `MIT` | 580 | `PASS` (2026-12-02) | `mcps/apple-health-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-secops-threat-intelligence"></a>
#### shie 安全运营与威胁情报 (1)

_安全运营中心（SIEM/SOAR）、云安全态势管理、告警研判与网络威胁情报集成。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google 安全运营 MCP 服务器套件](mcps/mcp-security) | 官方 Google 安全 MCP 服务器套件，覆盖 Chronicle SecOps、SOAR 编排、Google 威胁情报 (GTI) 与云安全中心 (SCC)。 | `Apache-2.0` | 551 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-security` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-maps-geospatial"></a>
#### map- 地图与地理空间 (1)

_地理编码、地点检索、路径规划、海拔、时区、空气质量及地理空间位置服务。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Google Maps MCP 服务器](mcps/mcp-google-map) | 提供地理编码、地点检索、路径规划、天气与空气质量及本地 SEO 排名追踪等 18 项 Google Maps 工具的 MCP 服务器。 | `MIT` | 506 | `PASS` (2026-12-02) | `mcps/mcp-google-map` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-industrial-automation-plc"></a>
#### cpu 工业自动化与 PLC (1)

_工业自动化、PLC/SCADA 编程、HMI 组态工程及现场总线/OPC UA 控制工具（如西门子 TIA Portal）。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [西门子 TIA Portal Openness MCP 服务器](mcps/tia-portal-openness-mcp) | 面向 Windows 的西门子博途 TIA Portal V20/V21 MCP 服务器与 CLI，支持自动创建工程、生成 PLC/WinCC Unified 画面、编译诊断与只读在线监控。 | `MIT` | 465 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/tia-portal-openness-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-accounting-bookkeeping"></a>
#### rece 会计与财务记账 (2)

_会计记账、发票账单、费用管理、总账核算与财务报表集成工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [QuickBooks Online MCP 服务器](mcps/quickbooks-online-mcp-server) | 提供 QuickBooks Online 29 类实体增删改查、11 份财务报表及 OAuth 2.0 认证的 145 个工具的 MCP 服务器。 | `Apache-2.0` | 463 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/quickbooks-online-mcp-server` |
| [Xero MCP 服务器](mcps/xero-mcp-server) | 官方 Xero MCP 服务器，支持通过 OAuth2 管理会计往来单位、会计科目表、发票、付款、银行交易与薪酬数据。 | `MIT` | 398 | `PASS` (2026-12-02) | `mcps/xero-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-personal-finance-budgeting"></a>
#### wall 个人理财与预算管理 (1)

_个人银行账户、家庭预算、收支追踪、净资产统计与个人理财管理工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Monarch Money MCP 服务器](mcps/monarch-mcp-server) | 用于对接 Monarch Money 个人理财平台的 MCP 服务器，支持账户、交易、预算与净资产管理。 | `MIT` | 438 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/monarch-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-sms-phone-verification"></a>
#### smar 短信接码与号码验证 (1)

_虚拟手机号码租用、短信 OTP 验证码接收与双因素认证工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [SV Number MCP 服务器](mcps/sv-number-mcp-server) | 支持 200+ 国家虚拟短信接码、获取验证码及本地计算 TOTP 动态口令的 MCP 服务器。 | `MIT` | 428 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/sv-number-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-desktop-gui-automation"></a>
#### moni 桌面与 GUI 自动化 (3)

_跨桌面应用的系统级计算机操控、屏幕截图、无障碍树读取、OCR 识别与鼠标键盘 GUI 自动化。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Computer Use MCP 服务器](mcps/computer-use-mcp) | 通过屏幕截图、鼠标与键盘自动化让 AI 直接控制本地桌面环境的 MCP 服务器。 | `MIT` | 411 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/computer-use-mcp` |
| [Clawd Cursor MCP 服务器](mcps/clawdcursor-mcp) | 跨 Windows、macOS 与 Linux 的本地桌面控制 MCP 服务器，优先通过无障碍树与 OCR 操控界面。 | `MIT` | 409 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/clawdcursor-mcp` |
| [macOS Use MCP 服务器](mcps/mcp-server-macos-use) | 基于 Swift 与 Apple 辅助功能 API 的 macOS 桌面自动化 MCP 服务器，支持打开应用、点击、输入、滚动与界面树遍历。 | `NOASSERTION` | 361 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-macos-use` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-ide-code-editor"></a>
#### code IDE 与代码编辑器集成 (1)

_提供工作区诊断、LSP 符号检索、重构与编辑器自动化能力的 IDE 扩展与代码编辑器集成工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [VS Code MCP 服务器](mcps/vscode-mcp-server) | 通过 Streamable HTTP MCP 暴露工作区文件操作、代码编辑、诊断信息、符号检索与集成终端执行能力的 VS Code 扩展。 | `MIT` | 396 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/vscode-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-blockchain-web3"></a>
#### bloc 区块链与 Web3 (1)

_EVM 及多链 RPC 查询、智能合约 ABI 交互、代币/NFT 转账与链上钱包操作。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [EVM MCP Server](mcps/evm-mcp-server) | 支持 60+ EVM 网络的 MCP 服务器，提供链上查询、ENS 解析、ABI 获取、合约交互与签名转账工具。 | `MIT` | 381 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/evm-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-codebase-search-indexing"></a>
#### file 代码库检索与索引 (1)

_面向代码库增量索引、语义代码检索、符号查找与仓库上下文理解的工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Ace-Mcp-Node 代码库语义搜索 MCP](mcps/ace-mcp-node) | 支持增量索引、跨平台与 WSL 路径规范化以及可选本地 Web 管理界面的代码库语义搜索 MCP 服务器。 | `NOASSERTION` | 360 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/ace-mcp-node` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-desktop-os-automation"></a>
#### work 桌面与系统自动化 (1)

_面向桌面操作系统本地工作流自动化、快捷指令、窗口控制与系统脚本联动工具。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Apple Shortcuts MCP 服务器](mcps/mcp-server-apple-shortcuts) | 基于 macOS 本地 shortcuts CLI 按名称列出并执行 Apple 快捷指令自动化的 MCP 服务器，支持可选输入参数。 | `Apache-2.0` | 358 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-server-apple-shortcuts` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-desktop-computer-use"></a>
#### moni 桌面与计算机操作自动化 (1)

_桌面 GUI 自动化、Computer-Use 智能体、无障碍树语义控制、屏幕 OCR 与操作系统级键鼠及窗口编排。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Nuphus MCP 桌面自动化服务器](mcps/nuphus-mcp) | 基于 Rust 的 stdio 桌面与浏览器自动化 MCP 服务器，提供 45 个工具实现屏幕截图、窗口与键鼠控制、UIA/AX 语义操作、本地 OCR 及 Chrome CDP 控制。 | `MIT` | 338 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/nuphus-mcp` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-api-integration-testing"></a>
#### flas API 集成与测试 (1)

_API 集合管理、OpenAPI/REST/GraphQL 请求调试、契约校验与自动化 API 集成测试。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Postman MCP 服务器](mcps/postman-mcp-server) | Postman 官方 MCP 服务器，将 AI 智能体连接至 Postman 工作区、集合、环境变量、OpenAPI 规范及 API 测试执行。 | `Apache-2.0` | 336 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/postman-mcp-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<a id="mcps-ide-editor-automation"></a>
#### code IDE 与代码编辑器自动化 (1)

_用于控制 Neovim、VS Code、JetBrains 等 IDE 与代码编辑器缓冲区、标签页及编辑工作流的 MCP 服务器与技能。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Neovim MCP Server](mcps/mcp-neovim-server) | 通过套接字连接 Neovim 会话的 MCP 服务器，支持缓冲区读写、正则替换、窗口管理与 Vim 命令执行。 | `MIT` | 324 | `PASS_WITH_NOTES` (2026-12-02) | `mcps/mcp-neovim-server` |

[↑ 返回 MCP Servers 分类导航](#catalog-mcps)

<details>
<summary>更多已注册的细分领域分类（待收录 22 个，点击展开 / 欢迎推荐）</summary>

新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)。

- 🧩 **Agent 技能编写与测试** (`agent-skill-authoring`) — AI Agent 技能规范编写、结构设计、检索发现优化与行为测试方法。
- spar **提示词工程与评测优化** (`prompt-engineering-evals`) — 面向 AI 智能体与 Skill 的编写、基准评测、对比分析及提示词/触发描述优化工具。
- acti **监控与可观测性** (`monitoring-observability`) — 应用性能监控（APM）、遥测埋点、指标查询、错误追踪与分布式链路追踪。
- mega **营销与广告投放** (`marketing-advertising`) — 付费广告创意策划、投放策略、营销文案及效果营销工作流。
- 📣 **数字营销与增长运营** (`digital-marketing-growth`) — 付费广告投放、联合营销合作、客户留存、流失挽回及增长策略运营。
- 🧭 **搜索引擎与 AI/应用商店优化** (`seo-search-marketing`) — 搜索引擎优化、AI 回答引用可见性（AEO/GEO）以及应用商店列表优化。
- 📈 **营销分析与归因追踪** (`marketing-analytics`) — 事件埋点规划、GA4/GTM/PostHog 追踪实施、UTM 规范治理及营销归因建模。
- comp **产品管理与战略** (`product-management`) — 产品战略规划、PRD 撰写、OKR 制定、JTBD 需求洞察与产品全周期执行。
- term **CLI 与终端工具开发** (`cli-terminal-tooling`) — 命令行框架、终端交互界面、参数解析、Shell 自动补全及跨平台 CLI 应用开发。
- shie **渗透测试与红队评估** (`penetration-testing-red-team`) — 红队评估、渗透测试剧本、攻击面枚举及授权对抗演练方法论。
- rock **产品定位、品牌与上线发布** (`product-marketing-launch`) — 用户反馈调研、产品定位、命名与品牌重塑、定价策略、着陆页及应用商店上线发布工作流。
- grad **升学与职业规划** (`career-education-advising`) — 高考志愿、专业选择、考研深造与务实职业路径规划建议。
- book **小说创作与故事写作** (`creative-writing-fiction`) — 网络小说与虚构文学创作、文本润色去AI味、剧情人物追踪及叙事结构分析。
- 🧭 **产品管理与探索验证** (`product-management-discovery`) — 产品探索、Lean UX、假设验证、风险评估、竞品战斗卡与轻量验证实验工作流。
- targ **产品管理与战略** (`product-management-strategy`) — 产品定位、假设验证、发现画布、风险评估与商业化策略等产品管理框架。
- brie **创业评估与商业策略** (`startup-business-strategy`) — 商业创意压力测试、市场定位、定价策略、竞品分析与创业冷启动规划。
- mega **营销与品牌增长** (`marketing-brand-growth`) — 品牌识别、市场定位、营销活动策划、广告钩子与获客渠道规划。
- brie **商业策略与运营规划** (`business-strategy-ops`) — 商业计划编制、首日运营流程、SOP、供应商寻源、定价策略与单位经济效益综合分析。
- work **工作流自动化与 iPaaS** (`workflow-automation`) — 无代码/低代码工作流自动化平台、iPaaS 连接器、触发器与自动化任务流水线。
- code **代码搜索与智能分析** (`code-search-intelligence`) — 语义代码搜索、AST 结构化查询、符号依赖图谱与面向开发者及 AI 智能体的代码库智能分析工具。
- acti **健康运动与体能训练** (`health-fitness-sports`) — 运动训练记录、耐力运动遥测、体能健身追踪、训练计划与个人健康数据接口。
- key- **密钥与密码管理** (`secrets-password-management`) — 密码管理器、加密凭据库、密钥生命周期管理、TOTP 与凭据检索及企业组织访问控制管理。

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
