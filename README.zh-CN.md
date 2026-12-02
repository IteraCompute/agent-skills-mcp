# IteraCompute AI Agent Skills 与 MCP 安全精选库

🌐 [English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

由 [IteraCompute](https://github.com/IteraCompute) 每日维护的公开、经安全审计的高评分 **AI Agent Skills** 与 **MCP（Model Context Protocol）服务** 精选目录。所有人均可自由克隆、下载使用、提 Issue 推荐或提交 PR。

<!-- CATALOG:STATS:START -->
**实时收录统计**：`2` 个已审计 Skills · `2` 个已审计 MCP Servers · `4` 个已启用细分领域（共注册 `18` 个细分分类，支持按需自动扩类）
<!-- CATALOG:STATS:END -->

> **安全优先承诺**：每一个进入本仓库的 Skill 或 MCP，均在**锁定上游精确 Commit / 版本号**的前提下，先后通过确定性静态安全扫描（`scripts/security_preflight.py`）与逐文件 AI 安全审计，并由维护者人工审核合并。未经扫描与附带 `AUDIT.md` / `SOURCE.json` 的条目一律禁止入库。

**快速导航**：[Agent Skills 分类目录](#catalog-skills) · [MCP Servers 分类目录](#catalog-mcps) · [细粒度分类与自动同步](#taxonomy) · [使用方法](#how-to-use) · [参与贡献](#contribute)

---

<a id="catalog-skills"></a>
## 1. Agent Skills（按细分领域分类）

对于采用宽松开源协议（`MIT`、`Apache-2.0`、`BSD`、`ISC` 等）的高质量 Skill，经逐文件审计后**直接完整收录**至 `skills/<slug>/`（保留上游 `LICENSE`、每文件 SHA-256 校验值与安全审计报告 `AUDIT.md`），下载文件夹即可放入本地 Agent 使用。

<!-- CATALOG:SKILLS:START -->
**细分领域导航（点击直达）：**

- [🏗️ 架构设计与方案规划 (`1`)](#skills-architecture-planning) — 需求拆解、头脑风暴、系统架构设计与实施计划制定。
- [🐛 调试排错与测试验证 (`1`)](#skills-debugging-testing) — 根因定位、测试驱动开发、不稳定测试排查与质量回归验证。

<a id="skills-architecture-planning"></a>
#### 🏗️ 架构设计与方案规划 (1)

_需求拆解、头脑风暴、系统架构设计与实施计划制定。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 方案构思与头脑风暴](skills/brainstorming) | 开发前的结构化需求澄清、多方案对比与设计文档确认工作流，附带可选本地可视化画板。 | `MIT` | 330,752 | `PASS_WITH_NOTES` (2026-12-02) | `skills/brainstorming` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<a id="skills-debugging-testing"></a>
#### 🐛 调试排错与测试验证 (1)

_根因定位、测试驱动开发、不稳定测试排查与质量回归验证。_

| 名称 | 简介 | 开源协议 | Stars | 安全审计 | 目录 |
| --- | --- | --- | ---: | --- | --- |
| [Superpowers 系统化调试与根因定位](skills/systematic-debugging) | 四阶段根因排查方法论，覆盖调用链回溯、纵深校验、条件轮询与测试污染源二分定位。 | `MIT` | 330,752 | `PASS` (2026-12-02) | `skills/systematic-debugging` |

[↑ 返回 Agent Skills 分类导航](#catalog-skills)

<details>
<summary>更多已注册的细分领域分类（待收录 16 个，点击展开 / 欢迎推荐）</summary>

新收录的条目经安全审计合并后会自动归入对应细分分类；若现有分类不够细，定时任务或贡献者会在 `catalog/categories.json` 中自动创建更细的新分类。欢迎 [通过 Issue 推荐](https://github.com/IteraCompute/agent-skills-mcp/issues/new?template=recommend-skill-mcp.yml)。

- 🔍 **代码评审与重构优化** (`code-review-refactoring`) — 代码审查、结构重构、性能剖析与可维护性提升。
- 🎨 **前端开发与界面设计** (`frontend-ui-design`) — Web 与移动端界面构建、设计系统、响应式排版、无障碍与交互原型。
- 🌐 **浏览器自动化** (`browser-automation`) — 无头或可视浏览器控制、页面交互、表单流程与端到端自动化。
- 🔎 **网页检索与内容抓取** (`web-search-scraping`) — 实时联网检索、网页转 Markdown、整站爬取映射与结构化信息抽取。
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
<summary>更多已注册的细分领域分类（待收录 16 个，点击展开 / 欢迎推荐）</summary>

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
