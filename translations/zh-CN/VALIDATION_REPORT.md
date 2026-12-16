# EdgeAI for Beginners 验证报告

| 审查详情 | 值 |
|---|---|
| 审查日期 | 2026-12-12 |
| 仓库 | `microsoft/edgeai-for-beginners` |
| 基准 | `main` 位于 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| 分支 | `content-validation/2026-12-12` |
**范围:** 仅英文源文件；排除根目录中的 `translations/` 和 `translated_images/` 。

## 执行摘要

- 修正了一系列过时的 Foundry Local CLI 示例和固定端口假设、模型系列声明、课程时长不一致问题，以及 Workshop 验证脚本缺陷。
- 当前后续补丁保留可见的空/截断警告，并将 Qwen3 文档中说明的 `/no_think` 开关与有界的 512-token 最小值应用于此前被截断的两个默认路径。精确源代码版本的 Windows 复测在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 返回了非空内容，且两个路径均使用 `finish_reason=stop` 。这仅验证了原始的两个源代码流程，并未验证完整示例或 notebook 的执行；也无法确定先前响应被截断的原因。
- Workshop 现已固定使用 RAGAS 0.4.4，以应对 CVE-2026-6587。公开的 GHSA 未列出修复版本，但上游 0.4.4 发行说明明确声称已修复；隔离的 Python 3.12 安装、 `pip check`以及示例中的旧版指标/API 导入检查均已通过。未运行完整的 RAG 评估和模型推理。
- Python 编译、Workshop 验证、notebook JSON 解析和 notebook 静态代码单元语法检查均已通过。Workshop 验证通过了 8/个样例中的 8 个；当前 Workshop 测试套件通过了 12/12.
- 先前的 Windows 运行在 Workshop session01/05/06 和 Module08 sample02 中观察到了空响应。 `f2c75e...` 复测确认选定的 Workshop session01/05/06-pipeline 响应非空，但 Module08 sample02 流仍为空，且路由器摘要受长度限制。在 `8c8920e...`时，原始 Module08 sample02 流式路径返回了 565 个可见字符，原始 Workshop session06 摘要路径返回了 785 个字符；二者均使用源代码提供的 `/no_think`, `max_tokens=512`, `finish_reason=stop`，且没有警告。这些测量无法确定先前输出异常的原因。
- 针对精确 head `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 的 Windows 定向检查通过了修正后的 session04 notebook 设置和本地推理断言；这不能证明 notebook 已完整执行。
- 使用 Foundry Local SDK 2.5.0 进行的隔离 Windows 冒烟测试通过了进程内聊天/流式处理和 localhost HTTP 聊天/SSE，并使用当前 `qwen3-0.6b` 目录别名。这并未端到端验证课程示例。
- 曾尝试在前一个 PR 修订版本上无头执行 13 个 notebook；没有一个能端到端完成。失败均停在缺少配置、SDK 导入、依赖项、缺失的辅助导入或测试框架防护处。
- Ollama、Agent Framework、云、GPU/NPU 和完整 notebook 执行仍未验证。由于缺少锁文件，Electron 应用也无法进行全新安装。
- 将 Module08 和 Workshop 示例从旧版 Foundry Local Python API 迁移到 SDK 2.5.0，统一 OpenAI 要求，在读取端点前显式启动可选 Web 服务，并修正 Workshop 路由器导入。对更新后 head 进行的有限 Windows 检查确认了辅助函数和若干示例流程；其余限制记录在第 4 阶段。
- 将 GitHub Models 指南替换为 Microsoft Foundry 指南，并从部署示例中删除未经验证的云模型 ID。除非公开生命周期证据证明精确的 GA 模型/版本/产品/区域在 2027-08-12 之前不会弃用，否则云示例仍为占位内容；仅有更晚的退役日期并不足够。
- 用户确认，严格的八个月门槛要求有明确证据证明云产品在 2027-08-12 之前不会弃用。尚未验证任何符合条件的精确 GA 产品；经评估的候选项无法证明具备所需的生命周期，因此不推荐具体云模型，部署 ID 仍为占位符。
- 经删节的密钥扫描在可访问的历史记录中发现了可能包含敏感数据的匹配项；其有效性尚未确认，详情不予披露。由于部分克隆缺少 Git 对象，对所有 ref 的扫描未能完成，因此本报告不声称已覆盖完整历史记录。
- 2026-12-13 的 SDK 和 API 更新检查确认，Foundry Local SDK、OpenAI Python、RAGAS 和 Chainlit 的固定版本均为最新版本。检查还更新了其他过时的固定版本，并迁移了已弃用的 RAGAS、LangChain 和 Semantic Kernel 用法。迁移后的 Session 2 RAGAS 示例和 notebook 使用缓存的 CPU 替代模型端到端运行；详情和限制见第 3 和第 4 阶段。

## 当前 PR 准备情况 (2026-12-13)

本报告更新之前审查的代码修订版本为 `8a1c7141e387d72739bcbd66eac807229780a9d8`；该修订版本上的六项 GitHub 检查全部通过：Analyze (actions)、Analyze (javascript-typescript)、Analyze (python)、CodeQL、license/cla 和 lint-markdown-cli。仅包含报告的提交将 PR head 更新为 `124a8368b75ba70df2530b2725d10c6ad82966e8`。该提交后最近一次检查中，license/cla 已通过，Analyze (actions)、Analyze (javascript-typescript)、Analyze (python)和 lint-markdown-cli 仍在等待中，CodeQL 尚未报告结果。

历史上的精确 SHA 证据，未在当前 head 上重新测试：在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`时，Windows 复测运行了原始的两个默认路径，每个路径请求一次。Module08 sample02 流式处理返回了 565 个可见内容字符，Workshop session06 路由器摘要返回了 785 个字符。两个请求均使用了 `max_tokens=512`、源代码添加的 `/no_think` 开关， `finish_reason=stop`没有警告，并以状态码 0 退出。未使用测试框架提示或选项覆盖。这些结果仅适用于 `8c8920e` ；不能证明在 `8a1c714` 上重新测试过任一默认路径，也不能证明完整示例/或 notebook 执行已通过。

**建议:** 保持 PR #225 为草稿状态。六项通过的检查适用于经审查的代码修订版本 `8a1c714`，而非之后仅包含报告的提交。上述两个默认路径的运行时测量属于历史结果，不能证明当前 head 上的行为。完整示例/或 notebook 的完成情况，以及先前截断的原因，仍未得到验证。其他生命周期、平台、依赖项和安全方面的后续事项如下文所述；不建议在维护者审查前合并。

## 仓库清单

以下日期是针对路径范围执行的 `git log` 查询从已获取的 `origin/main` (个可达提交（共 656 个）中返回的最新提交日期；当前检出并非浅克隆)。每个日期仅适用于该行中的路径或路径组，并非仓库基准日期。当前检出使用了按 blob 过滤的部分克隆；缺失对象导致密钥扫描不完整，但并未妨碍这些路径日期查询。 `N/A` 表示不适用。“未找到测试”是结构性观察，并不表示代码已运行。

| 路径 | 类型 | 语言或运行时 | 依赖项文件 | 是否有测试？ | 最后提交日期 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | 文档 | Markdown | 未发现 | 未找到相关测试 | 2026-09-16 |
| `.env`, `.gitignore` | 配置 | 环境变量、Git | 否/适用 | 否/适用 | 2025-10-28 |
| `.github/dependabot.yml` | 配置 | YAML / Dependabot | 否/适用 | 否/适用 | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | 特定于工作流 | GitHub Actions 检查；包含 Markdown CLI lint | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 配置 | Markdown / GitHub 模板 | 否/适用 | 否/适用 | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | 文档 | Markdown；示例涵盖多种运行时 | 未发现 | 未找到相关测试 | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | 文档 | Markdown；模型系列示例涵盖多种运行时 | 未发现 | 未找到相关测试 | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | 文档 | Markdown；本地和云端示例 | 未发现 | 未找到相关测试 | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | 文档 | Markdown；llama.cpp、Olive、OpenVINO、MLX、QNN | 未发现 | 未找到相关测试 | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | 文档 | Markdown；SLMOps 示例 | 未发现 | 未找到相关测试 | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | 文档 | Markdown；agent 和 MCP 示例 | 未发现 | 未找到相关测试 | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | 文档 | Markdown；AI Toolkit、Foundry Local、Windows | 未发现 | 未找到相关测试 | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | 文档 / 配置 | Markdown、Python 依赖项 | `Module08/requirements.txt` | 未找到相关测试 | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | 示例 / notebook | Python、Jupyter | `Module08/requirements.txt` 共享 | 未找到特定于示例的测试 | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | 示例 / notebook | Python、Jupyter | `Module08/requirements.txt` 共享 | 未找到特定于示例的测试 | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | 示例 | Windows 命令文件、shell | 未发现 | 否 | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | 示例 / notebook / 配置 / 文档 | Python、Chainlit、HTML、JavaScript | `Module08/requirements.txt` 共享；WebGPU 依赖清单不明确 | 未找到特定于示例的测试 | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | 示例 / notebook | Python、Jupyter | `Module08/requirements.txt` 共享 | 未找到特定于示例的测试 | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | 示例 / notebook | Python、Jupyter | `Module08/requirements.txt` 共享 | 未找到特定于示例的测试 | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | 示例 | Python | `Module08/samples/07/requirements.txt` | 未找到特定于示例的测试 | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | 示例 / 配置 | JavaScript、Node.js、Electron | `Module08/samples/08/package.json` | 有；external-links 测试 | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | 示例 | Python | `Module08/samples/09/requirements.txt` | 未找到特定于示例的测试 | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | 示例 | Python | `Module08/samples/10/requirements.txt` | 未找到特定于示例的测试 | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | 示例 | Python | `Workshop/requirements.txt` 共享 | 共享验证/冒烟脚本；没有单独的会话测试文件 | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | 笔记本 | Jupyter / Python | `Workshop/requirements.txt` 共享 | 共享脚本；未找到特定于笔记本的测试套件 | 2025-11-18 |
| `Workshop/` 指南/配置 (`Readme.md`、Session01–Session06 指南、快速入门、故障排除， `.env.example`, `ENV_CONFIGURATION.md`、速查参考) | 文档 / 配置 | Markdown、环境配置 | `Workshop/requirements.txt` | 否/是 | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) 以及 `Workshop/tests/smoke.py` | 示例 / 验证脚本 | Python | `Workshop/requirements.txt` | 是；存在验证、测试和冒烟脚本 | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | 文档 | Markdown | 共享 `code/Installations/requirements.txt` 用于代码 | 未找到文档测试 | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | 笔记本 | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 共享 | 未找到测试 | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` 智能体/工作流模块和 README) | 示例 / 配置 / 文档 | Python；清单未确定 UI 运行时 | `WorkshopForAgentic/code/Installations/requirements.txt` 共享； `.env` 存在配置文件 | 未找到测试 | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) 以及 `code/Installations/requirements.txt` | 示例 / 配置 | Shell 和音频构件；清单未确定运行时 | `WorkshopForAgentic/code/Installations/requirements.txt` | 未找到测试 | 2026-01-04 |

未发现单独的课程模板文件夹、专用测验应用或仓库内的分流/写作技能。翻译策略通过 Co-op Translator 自动执行；未编辑生成的根目录翻译树。

## 阶段 2：问题和拉取请求

初步干运行发现有两个未关闭的问题，前 90 天内没有已关闭的问题，以及四个未关闭的社区 PR (没有 Dependabot PR)。未发现重复问题。所有条目最初都没有标签和受理人。四个 PR 均通过了 CLA 检查，但没有显示其他必需检查，且 GitHub 报告 `UNSTABLE`；不建议合并。

### 问题

| # | 标题 | 模块 | 类别 / 严重性 | 状态和重复项 | 采取的行动 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] 修复 Module06 Function Calling 教程中损坏的目录和无效的企业代码 | Module06 | 错误 / 内容错误；中 | 未关闭；无重复项；有关联 PR #215 随后已关闭 | 已添加 `bug` 标签并发布了经批准的评论。保持未关闭状态，以等待英文源内容更正；不要编辑生成的翻译。 |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 提议：为 NXP i.MX 8M Plus 在 Module 04 中添加 llama.cpp 指南 | Module04 | 增强；严重性 N/A | 未关闭；无重复项；有关联 PR #212 | 已添加 `enhancement` 标签并发布了经批准的评论。保持未关闭状态，等待维护者审核修订后的 FRDM-i.MX95 范围。 |

### 拉取请求

| # | 标题 | 类型 | CI / 冲突 | 风险 | 采取的行动 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] 修复 zh-MO Function Calling 教程并在源文件中闭合代码围栏 | 社区 | CLA 已通过；未显示其他检查；未报告冲突 | 修改了生成的翻译文件 | 已添加 `documentation`，发布了经批准的翻译策略评论，并按批准关闭。 |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] Workshop 和 Module07：将损坏的相对链接指向现有页面 | 社区 | CLA 已通过；未显示其他检查；未报告冲突 | 包含嵌套翻译路径，其生成策略不明确 | 已添加 `documentation` 并发布了经批准的暂缓评论，等待维护者审核。 |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | 文档(module04)：添加 FRDM-i.MX95 实验 | 社区 | CLA 已通过；未显示其他检查；未报告冲突 | 新增硬件专属实验；需要解决两个审核问题 | 已添加 `documentation` 并提交了经批准的要求修改审核。 |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] 添加 MCP 记忆和文档搜索参考 | 社区 | CLA 已通过；未显示其他检查；未报告冲突 | 供应商专属资源需要进行中立性审核 | 已添加 `documentation` 并发布了经批准的暂缓评论。 |

没有合并任何 PR。没有其他问题/本报告建议关闭 PR。

## 阶段 3：内容发现和修改

### 所做的更改

- 更新了英文源 Foundry Local CLI 示例和检查程序。检查程序不再拒绝文档中记录的 `foundry model info`, `download`，以及 `unload` 命令；有效示例已恢复。端点指南使用 `foundry server status`.
- 报告的端点。
- 从选定的 Module08 和 Workshop 示例中移除了固定端口回退方案。如果需要手动指定端点，示例现在会要求学习者进行配置，而不是默认假设某个端口。
- 更正或限定了 Module02 中 Gemma、Qwen、Phi 系列和 Phi Silica 的名称、大小、许可、上下文、性能及 API 相关说法。
- 从简介中移除了缺乏支持或来源的性能和业务影响数字，并统一了课程时长指南。Module08 的会话估时总计为 28–38 小时，且部分示例工作存在重叠。
- 修复了 Workshop 验证脚本缺陷，并添加本地环境、凭据和模型缓存的忽略模式。
- 将 Module08 聊天应用的 Chainlit 要求更新至 2.12.0；静态源代码审核未发现使用已更改的 MCP 配置路径。 `foundry_local_sdk` 将 Module08 和 Workshop 的 Python 示例及笔记本迁移到 Foundry Local SDK 2.5.0，该版本默认使用
- 软件包和进程内推理。统一了 OpenAI 依赖项，在使用其绑定 URL 之前显式启动可选 Web 服务，在 HTTP 请求中使用解析后的模型 ID，显示请求失败，并修复了 Workshop session06 路由器导入路径。/用 Microsoft Foundry 项目/客户端指南和部署名称占位符取代了已退役的 GitHub Models 演示。示例要求检查准确的 GA 模型/版本/、产品/服务
- 和区域生命周期；不会将较晚的退役日期视为较晚弃用日期的证明。/根据 Ollama 官方标签页面更新了可运行的标签，并添加警告，指出托管的 Phi-4 Managed Compute 产品/服务将在云模型截止日期之前退役。本地
- 开放权重的可用性与云端退役分开处理。
- 明确说明，Chainlit 的全接口绑定是一种部署配置，需要网络控制措施。
- 更正了 Module07、Workshop 和 WorkshopForAgentic 英文指南中过时的相对链接。 [根据官方](https://pypi.org/) PyPI [元数据和](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) Foundry Local v2.5.0 版本 (于 2026-12-13 对声明的 SDK 和软件包进行了重新核查。Foundry Local SDK 2.5.0)是最新版本，仍被归类为 Alpha；OpenAI Python 3.68.0、RAGAS 0.4.4 和 Chainlit 2.12.0 均为当前版本。Workshop 固定的版本现在采用支持 Python 3.11 的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 和 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 要求 Python 3.12。Module08 `requests` 现在为 2.34.2。
- 将 Session 2 的 RAGAS 示例和笔记本迁移到 `ragas.metrics.collections` ，并使用 `llm_factory`，因为 RAGAS 0.4.4 已弃用 `ragas.metrics` 实例，并将在 v1.0 中移除。将示例 10 的代码片段更新为 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和关键字 `kernel.invoke` 参数。从示例 09 `asyncio` 和 10 中移除了已弃用的/PyPI 回移植包，以及未使用的 `langchain-community` 示例 10 依赖项。

### 仍需处理的重要发现

这些是静态分析发现；并非所有外部来源都可访问，不确定的说法均已标记。

| 领域 | 发现 | 严重性 | 状态 / 证据 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0 使用 `foundry_local_sdk`，要求 `openai>=2.24.0`，使用以下方式配置可选 Web 服务： `Configuration.WebService`，要求在读取绑定 URL 之前显式启动该服务；HTTP 推理需要解析后的模型变体 ID，而非目录别名。旧代码使用了旧版导入和固定版本；示例 05/和 06 还会屏蔽 404 错误并成功退出。 | 高 | SDK 迁移、依赖项统一、 `WebService` 配置、显式启动、显示请求失败以及路由器路径修复均已实施。 [带标签的 SDK 2.5.0 配置源代码](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) 证实了构造函数。前序 PR 头提交 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` 上的 Windows 证据 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 确认了迁移问题；在 |
| 上进行的有限 Windows 重新验证确认了修正后的辅助程序和示例流程。其余运行时限制见阶段 4。 | `electron-builder@28.3.2` Electron 示例 08 `package-lock.json` 在 npm 元数据中不存在；/缺失，而且 README | 脚本引用了示例目录中不存在的路径。 | 高 `npm ci` 未解决。/没有锁文件就无法继续；无法进行依赖项安装 |
| 构建。 | WorkshopForAgentic | 多个示例使用过时的 Microsoft Agent Framework API 和较旧的 Ollama 客户端参数；软件包版本和运行时要求不一致。 | 高/未解决；无法进行软件包安装和端到端 Ollama |
| DevUI 测试。 | Module01 | 静态审核发现 PyTorch 量化、DirectML、OpenVINO、TensorRT、Qualcomm 和 Windows API 代码片段已过时或不受支持。 | 中–高 |
| 未解决。部分说法对应的供应商文档无法访问；审核证据和置信度已记录在源代码审计备注中。 | Module04 | Olive、OpenVINO、MLX 和 Qualcomm QNN 课程包含已弃用或不受支持的命令、标志、软件包额外项和 API。 | 高 |
| Module05 | Azure ML 示例使用了不受支持的 `DistillationJob` 构造模式；其他 Olive 命令和配置也需要审查。 | 中高 | 已将 Azure ML 示例替换为文档所述的 SDK v2 `distillation()` API 和模型占位符，因为未能根据生命周期政策核实任何确切的产品。Olive 微调和自动优化命令模式与 [Olive 0.12.0 CLI 文档](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)一致；其他自定义配置和数据集详情仍未核实。未运行任何 Azure 作业或 Olive 运行。 |
| Module06 | 部分 Agent Framework/MCP 示例和传输术语仍需审查；尚未根据严格的弃用期限核实任何云端候选项。 | 高 | 已更新 Foundry Local SDK 示例，DashScope 模型仍为占位符。MCP/版本及其余 Agent Framework 声明仍需核实。 |
| 链接和来源 | 本地路径检查涵盖了 312 个内部 Markdown/笔记本链接和 7 个本地图片路径；修复相对链接后没有缺失目标。由于网络限制，标题片段验证以及对许多 Learn、Hugging Face、Ollama、供应商和 MCP URL 的可靠检查仍未完成。 | 否/是 | 不要因为主机不可用就推断出现了 404。请从能够访问这些来源的网络重新检查外部链接和标题片段。 |

这些修复并不能证明每个代码片段或运行时都是最新的。下表将云服务退役承诺与本地/开放模型目录可用性区分开来；未提供退役日期并不保证会持续可用。

## 模型清单与生命周期

已于 2026-12-12 检查英文文档、示例、笔记本和配置中的清单。云端八个月截止日期为 2027-08-12。已宣布较早退役日期的托管 Phi-4 Managed Compute 产品不建议用于新的云部署。其他云端示例使用部署占位符，而非选定的模型 ID。还检查了当前目录快照，确认下列每个可运行的 Foundry Local 别名均在其中。快照中存在条目仅证明其在该快照中可用，并不构成八个月的生命周期保证。

| 仍在使用的模型名称、别名和 ID | 提供商和用途 | 截至 2026-12-12 的可用性证据 | 生命周期与决策 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute 产品；也作为本地/开放权重模型系列讨论 | [Microsoft Foundry 退役时间表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)，检查日期为 2026-12-12；本课程区分托管产品与本地权重 | 这四个托管产品的退役日期均为 2027-01-17，早于截止日期。该日期不适用于本地/开放权重副本。不要在新的云部署中选择这些托管产品。 |
| `your-deployment-name` (包括以前的 `gpt-4` 示例)；Foundry 项目终结点和 OpenAI 兼容资源终结点 | Microsoft Foundry 云端示例 | 当前 Foundry 项目/客户端和 OpenAI 兼容终结点指南，见 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)，检查日期为 2026-12-12 | 仅为占位符；未选择云端模型 ID。已确认严格的弃用截止日期，但未核实任何确切的合格 GA 产品能否在 2027-08-12 前保持未弃用状态。GitHub Models 已于 2026-07-30 退役；没有保留可运行的 GitHub Models ID。 |
| `DASHSCOPE_MODEL` 与 `qwen_dashscope` 提供商 | Alibaba Cloud Model Studio/Module06 中的 DashScope 示例 | 保留了提供商配置；未硬编码具体模型 ID。请参阅 [Alibaba Cloud Model Studio 弃用时间表](https://www.alibabacloud.com/help/en/model-studio/model-depreciation)，检查日期为 2026-12-12 | 未核实或选择特定模型。必须提供明确的提供商生命周期证据，证明确切模型不会在 2027-08-12 前弃用；仅有较晚的退役日期并不足够。未发起云端调用。 |
| Foundry Local 别名： `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`；解析出的变体 `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI、本地推理示例 | 每个可运行别名都与以下目录快照中的一个非存档聊天补全制品相匹配： [Foundry Local on Azure Local 目录快照](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)，快照日期为 2026-12-09 (219 个条目)。Windows SDK 2.5.0 运行时另行列出了 51 个模型，并解析为 `qwen3-0.6b` ；未在该桌面运行时上逐一查询其他别名。 `qwen3-0.6b-generic-cpu:4`Azure Local 快照确认的是目录条目，而不是每台设备上的桌面 SDK 可用性。未找到已发布的逐模型退役时间表或八个月保证。仅在正文中出现的名称包括 | 。这些名称并未被记载为可运行的 Foundry Local 别名。 `Phi-4`、单独的 `deepseek-r1`以及 `llama-3.2`; `phi-4-mini-cpu` 仅作为反例出现。 |
| Ollama 本地标签： `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`；正文中/的示例名称包括 `phi3`, `gemma3`, `llama3`, `mistral`和 `codellama` | Ollama 本地模型，分布在 Module03/至 06 以及 WorkshopForAgentic 中 | 已检查官方 [Ollama 标签页面](https://ollama.com/library) ，检查日期为 2026-12-12；已将确切的 TinyLlama 标签修正为当前列出的标签。在 Linux 验证环境中无法直接获取页面。 | Ollama 的 [模型生命周期指南](https://docs.ollama.com/cloud/model-lifecycle)，检查日期为 2026-12-12，指出云端退役不影响本地模型，且未列出计划中的云端退役。未公布逐标签退役日期；当前库列表并不构成生命周期保证。 |
| 自定义 Ollama Modelfile 名称： `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | 用户创建的本地名称，并非上游模型 ID | 由英文示例中的本地 Modelfile 创建 | 上游退役日期不适用于用户创建的名称；请分别检查底层模型和来源。 |
| Hugging Face/开放权重 ID： `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`，以及 `mnist-12` ONNX 模型 | 本地/Modules02–06、Module08、Workshop 和 WorkshopForAgentic 中的自托管或浏览器示例 | 仓库引用了这些 ID；已于 2026-12-12 检查官方 [Hugging Face 模型卡片](https://huggingface.co/models) 以及特定的链接卡片（在可访问的情况下）。有些模型托管站无法直接获取。 | 所引用的模型卡片元数据中未发现已发布的退役日期。必须在使用时检查可用性；这并不能证明有八个月的保证。 `vibevoice/VibeVoice-7B` 仍在此分支中被引用；堆叠 PR #230 将用官方方案替换该实验路径 `microsoft/VibeVoice-Realtime-0.5B`. |

仅以系列文字、反例或用户提供的自定义 Ollama Modelfile 名称出现的模型名称，不视为已选定的部署。未对任何云端模型进行推理测试；也未验证云端身份验证是否可用。

### 云端生命周期截止日期检查

官方 [Microsoft 退役时间表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 区分了弃用字段和退役日期。候选项 `gpt-4.1-nano` 版本 `2025-04-14` 在 [Foundry 模型目录](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)中列为 GA，且 [区域可用性表](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) 列明其在 East US 2 提供 Global Standard。其生命周期条目注明弃用日期 **“不早于 2027-04-14”** ，退役日期为 **2028-04-13**. 退役日期晚于截止日期，但公布的最早弃用日期早于截止日期；因此，这一候选项无法证明该模型在 2027-08-12 前一直未被弃用。根据用户确认的政策，不予选用。部署名称/资源设置仍为占位符。

该 [退役时间表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 将 `gpt-oss-120b` 版本 `1` 列为 GA，退役日期为 2027-09-15，而 [Microsoft Foundry 模型目录](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 则将该产品标为 Preview。由于这些官方页面对生命周期状态的说法不一致，因此不将其作为推荐项。

### Foundry Local 别名目录交叉核对

2026-12-09 的 Azure Local 目录快照包含英文源清单中全部 13 个可运行 Foundry Local 别名当前对应的 CPU 聊天补全制品。该快照是 Foundry Local on Azure Local 的注册表/目录参考；它并不保证每个制品都会出现在每台 Foundry Local SDK 2.5.0 桌面设备上。确切的运行时可用性仍取决于硬件/目录。

| 可运行别名 | 列出的 CPU 模型变体 |
|---|---|
| `qwen3-0.6b` | `qwen3-0.6b-generic-cpu:4` |
| `qwen3-1.7b` | `qwen3-1.7b-generic-cpu:2` |
| `phi-4-mini` | `Phi-4-mini-instruct-generic-cpu:5` |
| `phi-3.5-mini` | `Phi-3.5-mini-instruct-generic-cpu:2` |
| `qwen2.5-0.5b` | `qwen2.5-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-1.5b` | `qwen2.5-1.5b-instruct-generic-cpu:4` |
| `qwen2.5-7b` | `qwen2.5-7b-instruct-generic-cpu:4` |
| `qwen2.5-14b` | `qwen2.5-14b-instruct-generic-cpu:4` |
| `qwen2.5-coder-0.5b` | `qwen2.5-coder-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-coder-7b` | `qwen2.5-coder-7b-instruct-generic-cpu:4` |
| `gpt-oss-20b` | `gpt-oss-20b-generic-cpu:1` |
| `deepseek-r1-7b` | `deepseek-r1-distill-qwen-7b-generic-cpu:4` |
| `mistral-7b-v0.2` | `mistralai-Mistral-7B-Instruct-v0-2-generic-cpu:3` |

## 阶段 4：示例和笔记本验证

状态区分静态验证与实际运行时测试。 `🔒` 表示所需的本地服务、凭据、硬件或平台导致运行时验证受阻。 `❌` 表示有文档记录的干净安装/构建目前无法完成。

Windows 笔记本在隔离进程中运行，并进行了明确的环境设置；完成这些隔离安装后，跳过了笔记本中的软件包安装单元。验证器没有更改已保存的 Foundry 设置或默认模型缓存。

| 示例或笔记本组 | 状态 | 命令/证据和限制 |
|---|---|---|
| Module07 平台示例 | 🔒 需要平台验证 | 此检出版本中只有文档；未找到可构建的 Windows 项目。Windows ML/在 Linux 上无法运行 Phi Silica。 |
| Module08 示例 01 | ✅ 针对性成功和失败路径测试通过；笔记本待验证 | 在精确的 Windows head `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，针对性 HTTP 200 推理和结构化 404 处理均正常退出。笔记本仍需要已配置的 HTTP 终结点。 |
| Module08 示例 02 | ✅ 精确源代码中的默认流式传输用例通过；完整示例待验证 | 在精确的源代码修订版本 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`上，原始流式传输路径使用了 `max_tokens=512` 以及源代码中添加的 `/no_think` 开关，返回了 565 个可见内容字符， `finish_reason=stop`无警告，退出代码为 0。此前的 `f2c75e...` 空/长度结果仍在下文记录；不推断其原因。不声称完整示例或笔记本已通过。 |
| Module08 示例 03 | ✅ 基准测试已完成 | 针对精确 head 的 Windows 检查 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` 已完成基准测试流程。未作出更广泛的发现或模型生命周期声明。 |
| Module08 示例 04 | 🔒 软件包可用性阻碍 | Chainlit 已更新至 2.12.0，但其 `literalai` 依赖项无法在隔离的验证环境中安装。更新后的 SDK 集成尚未经过干净安装或运行时检查。 |
| Module08 示例 05 | ✅ 定向成功和失败路径测试通过 | 在确切的 Windows 头版本上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，定向 HTTP 200 和结构化 404 案例均正常退出。此前的三次调用推理也已通过；不声称完整运行了笔记本。 |
| Module08 示例 06 | ✅ 定向成功和失败路径测试通过；笔记本待运行 | 在确切的 Windows 头版本上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，定向 HTTP 200 和结构化 404 案例均正常退出。笔记本隔离保护仍受测试框架限制。 |
| Module08 示例 07 | 🔒 软件包可用性阻碍 | 依赖项要求已与 SDK 2.5.0 对齐；验证环境中的依赖项安装受阻，因此未测试直接 API、流式处理和 SDK 调用。 |
| Module08 示例 08 (Electron) | 🔒 未运行；未验证干净安装 | JavaScript SDK 2.0.0/运行时 2.5.0 指南和代码已更新。Node/npm 安装和运行时检查未经授权；缺少 `package-lock.json` 仍然无法实现可复现的干净安装，Electron 构建器清单问题也仍未解决。 |
| Module08 示例 09 | ❌ 因不完整的 agentic_system 软件包 | 在 Windows 上， `f55fc4844a2d2b516176afbae08904bfebb9746c`，SDK/OpenAI 导入成功，但示例在缺少 `agentic_system.base_agent`处停止。检出的软件包还缺少其编排器导入的其他模块；这需要更广泛的实现，不能说成是 SDK 故障。 |
| Module08 示例 10 | ✅ 定向成功和失败路径测试通过 | 在确切的 Windows 头版本上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，该工具在 HTTP 200 时返回文本，在 404 时返回结构化失败；两个子进程均正常退出。 |
| Workshop Python 会话 01–06 (8 个脚本) | ⚠️ 仅测试选定案例；未通过完整脚本/笔记本测试 | 在 `f2c75e...`，会话 01 标准/流式处理返回 442/503 个字符，会话 05 研究/最终输出为 25/25，会话 06 流水线计划/步骤/最终输出为 236/82/175/161/171；均以 `stop`结尾。保留模型的路由器摘要返回 131 个字符，其中包含 `finish_reason=length` 并显示了截断警告。在确切的源代码修订版本 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`上，原始路由器摘要路径返回 785 个可见字符，其中包含 `max_tokens=512`，由源代码添加的 `/no_think`, `finish_reason=stop`，没有警告，退出码为 0。只有会话 01 先前的推理预算原因经过直接测量；未推断路由器先前长度结果的原因。未调用任何未缓存路由。会话 02 RAG 评估/推理仍因缺少 `sentence_transformers`而受阻；此外，RAGAS 0.4.4 在隔离的 Python 3.12 环境中安装成功 `pip check` 且 API 导入兼容性检查通过。 |
| Module08 笔记本 (尝试了 5 个) | ⚠️ 仅静态检查；未在更新后的头版本上执行 | 在前一个头版本上 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`，无头模式下 `nbconvert` 尝试运行 13 个笔记本，端到端测试通过数为零。最初的失败原因是缺少 `BASE_URL`、Chainlit、旧版 SDK 导入或测试框架保护机制。此后笔记本已迁移并通过语法检查，但尚未证明在当前头版本上进行推理或完整执行。 |
| Workshop 笔记本 (选定单元格，以及 session04 的定向检查) | ⚠️ 仅选定的设置检查；未完整执行笔记本 | 下方记录了先前选定的设置检查和 session04 修复。在确切的 Windows 头版本上 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`，session04 笔记本的定向设置检查和一次真实的非空推理均已通过。不声称完整运行了笔记本。session06 路由器未缓存代码/分类模型仍受下载保护机制阻止。 |
| WorkshopForAgentic Act 1 笔记本 (4) | 🔒 未执行 | 静态语法检查已通过；在 Windows 前一个版本上的检查启动了首个代码单元格，但因缺少依赖项而停止。未验证 Ollama 模型下载和当前 Agent Framework 行为。 |
| WorkshopForAgentic Acts 2–3 | 🔒 需要 Ollama / Agent Framework / 音频运行时 | Python 编译已通过；未运行工作流、DevUI、语音生成和人工审批关卡。静态审查发现 API 用法不兼容。 |
| 模块 03–06 的内联代码 | 🔒 未执行 | 仅对 Markdown 代码片段进行了静态审查。未找到专用的可执行测试框架。 |

### Windows 运行时证据

原始 Windows 检查是在已冻结的前一个 PR 头版本上进行的 `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`。环境使用 Windows、Python **3.13.14**, Foundry Local SDK **2.5.0**, OpenAI SDK **3.65.0**, 以及对 CLI 的只读检查 **0.14.0**. CLI 帮助已确认 `model info`, `model download`和 `model unload`；这不属于命令执行。 **2/2 项模拟实用工具测试**, 这 **8/8 项静态验证器**, 对 **53 个 Python 文件**, 以及对 **17 个笔记本** 的 AST 和语法检查均已通过。单独的无头模式 `nbconvert` 尝试运行 13 个笔记本，端到端测试通过数为零；上表记录了阻碍因素。在 Foundry Local SDK 2.5.0 冒烟测试中，进程内聊天/流式处理和 localhost HTTP 聊天/SSE 均通过，别名为 `qwen3-0.6b`，解析为 `qwen3-0.6b-generic-cpu:4` (593 MB、CPU，未标记为弃用；该运行时目录中列出了 51 个模型)。SDK 2.5.0 要求 `openai>=2.24.0`；Workshop 旧版 OpenAI 固定版本和较旧的示例专用 SDK 固定版本不兼容，现已对齐。应用、缓存和日志路径均已隔离；未更改已保存的 Foundry 设置和默认缓存。

在 PR 头版本上进行的另一项 Windows 检查 `f55fc4844a2d2b516176afbae08904bfebb9746c` 确认了此前对原始 Module08 示例 01/05/06 的 HTTP 200 推理；在此前的头版本上，示例 02 也收到了流式 HTTP 200。在确切的运行时测试头版本 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`上，Module08 示例 01/05/06/10 的定向成功和结构化 404 案例均正常退出，示例 03 的基准测试也已完成。示例 02 收到 HTTP 200，但显示的响应字符数为零；之后再次运行时返回了 247 个内容字符，并以 `finish_reason=length`结束；其原因仍未确认。在同一头版本上，Workshop session03 基准测试执行、session04 受控的同模型比较以及共享辅助函数均已通过。session01 标准/流式处理、session05 最终输出、session06 流水线的第三个/最终输出，以及保留模型的路由器摘要均显示字符数为零，尽管 HTTP 200。另一次诊断直接测得 Workshop session01 的标准响应将 120 个完成令牌中的 119 个用于推理，内容为零；流式令牌用量不可用。 [Qwen3-0.6B 模型卡](https://huggingface.co/Qwen/Qwen3-0.6B) 将 `/no_think` 记录为软开关；这些证据支持仅将其应用于 session01。

在源代码修订版本 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` 上进行的有限复测运行了五个进程，收到 11 个 HTTP 200 响应，且没有进程失败或超时。Module08 示例 02 的流式处理在 `finish_reason=length`仍返回零个可见内容字符；出现了达到限制时内容为空的警告。Workshop session01 标准/流式处理返回 442/503 个内容字符，其中 `finish_reason=stop` 以及 `/no_think` 均存在于源代码提供的提示中。Workshop session05 研究/最终输出为 25/25 个字符；session06 流水线计划、步骤 1–3 和最终输出返回了 236/82/175/161/171 个字符；均以 `stop`结尾。此前 session05 和流水线的空输出在这些选定案例中未再出现。保留模型的路由器摘要返回 131 个字符，以 `length`结尾，并显示了截断警告 (演示预览显示 100 个字符)。这些是针对源代码流程的定向检查，并非完整示例或笔记本执行；未推断示例 02 或路由器输出的原因。未调用任何未缓存路由器路由；session02 的依赖项阻碍和上文记录的 session04 定向笔记本结果均未变化。

在确切的源代码修订版本 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`上，Windows 会话仅运行了两个请求的原始源代码默认路径，每个流程各发送一个 HTTP 200 请求。Module08 示例 02 流式处理使用了 `max_tokens=512` 以及源代码添加的 `/no_think` 开关，返回 565 个可见字符，以 `finish_reason=stop`结尾，没有显示警告，退出码为 0。Workshop session06 路由器使用了来自 `__main__.tests[1]`的未更改源提示，并采用相同的源代码设定选项；返回了 785 个可见字符 (演示预览显示 100 个)，以 `stop`结尾，没有显示警告，退出码为 0。测试框架没有覆盖提示/选项、额外流程、重试、失败或超时。此结果验证了这两个默认路径，但并未确定先前截断的原因，也不代表完整示例/或笔记本运行通过。Windows 会话报告称，两个模型均已卸载，两个管理器均已关闭，两个自有服务均已停止，没有遗留私有 Python 进程，临时应用/日志/元数据状态已清除。该会话未进行安装、下载、源代码或 GitHub 更改，也未更改已保存设置/或默认缓存。

在 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` 上进行的有限 Windows 复验确认，使用 `Configuration.WebService(urls=...)`成功初始化辅助函数；Workshop sessions 01/03/04/05/06 流水线的真实 HTTP 200 推理均已通过，其中 session01 使用流式处理。session02 仍因缺少 `sentence_transformers`而受阻。session06 路由器的一般摘要使用了保留模型，而所选的未缓存专用模型被下载保护机制拒绝。七个直接端点策略案例均已通过 (远程 HTTP 被拒绝、HTTPS 在语法上被接受，并允许环回 HTTP)；未发出远程端点请求。Module08 示例 05 的 HTTP 404 现在会以非零状态退出；示例 10 的 HTTP 200 和结构化 404 探测均正常退出，且未出现 atexit 异常。此头版本上选定的八项笔记本设置检查并非完整笔记本执行；结果记录在上方。在确切的当前头版本 `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`上，原始 session04 单元格 7/9/13/15 已通过 `nbconvert`；端点设置已完成，并绑定了返回的客户端。通过笔记本原始 `run()` 进行的有限断言返回了 HTTP 200、非空问候文本，以及使用保留模型变体时总计 28 个令牌。此项定向成功不代表完整执行笔记本，也不会改变尚存的阻碍。所有自有资源均已停止/关闭并卸载；没有遗留私有 Python 进程。临时 SDK/Jupyter 状态已清理；未进行安装、模型下载、源代码/公共更改，也未更改已保存设置/或默认缓存。

其他验证：

- 静态 JSON/代码单元格语法检查：17 个笔记本和 148 个普通 Python 代码单元格；AST 解析时排除了 IPython 魔法命令。
- `node --check Module08/samples/08/electron.js`：已通过；这不能替代依赖项安装或 Electron 测试。
- `python Workshop/scripts/lint_markdown_cli.py --verbose`：已对 97 个 Markdown 文件通过。Workshop 测试套件已通过 **12/12**; Workshop 示例验证已通过 **8/8**. 已更改的示例/笔记本代码已通过 Python 编译、笔记本 JSON 解析和已更改代码单元格语法检查。
- 在 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 进行的精确源代码复测确认，两个默认路径均能在源代码设定的 Qwen3 选项下返回非空文本 `finish_reason=stop` 。此结果无法确定先前截断的原因，也不能证明完整示例/笔记本执行完成。
- 由于先前的软件包可用性阻碍，尚未验证完整安装 Workshop 依赖项；在 Python 3.12 上，RAGAS 0.4.4 及其依赖项的定向隔离安装已成功，且 `pip check` 加上示例 API 导入探测也已通过。未包含内部软件包源的详细信息。定向 Windows 环境确认 Foundry Local SDK 2.5.0 要求 `openai>=2.24.0`，依赖项要求现已对齐。 `pip-audit` 不可用； `npm audit --omit=dev` 无法运行，因为缺少 Electron lockfile；未找到 .NET 项目文件 `dotnet list package --vulnerable`.
- Linux 环境缺少 `foundry`, `ollama`，以及 `jupyter`/`nbconvert`；Windows 提供了上文所述的隔离 SDK 和笔记本检查。未找到 .NET 项目文件。未安装 Azure CLI，因此未验证云身份验证，也未运行云测试。GPU 和 NPU 验证无法进行。
- 2026-12-13 SDK/API 刷新，在 Windows 上使用 Python 3.13.14，于隔离的虚拟环境中运行，并使用配置的软件包索引 (未记录软件包源详细信息):
  - **依赖解析:** 已更新的 Workshop 集合已安装， `pip check` 结果干净，并且 Python 3.11、3.12 和 3.13 的仅二进制文件解析均通过。示例 09 在相同版本上也已解析。示例 10 在 Python 3.13 上安装成功， `pip check` 结果干净，但由于 Semantic Kernel 的 `pybars4` 依赖项仅发布源代码分发包，跨版本试运行受阻。由于测试索引中缺少 Chainlit 固定版本的 `literalai==0.1.201`（该版本已发布到 PyPI），Module08 的解析仍受阻。
  - **使用的 OpenAI 版本:** 测试索引中最新的 OpenAI 版本是 3.65.0，因此 API 形式是用 3.65.0 而非最低要求的 3.68.0 检查的。
  - **仓库检查:** Workshop 测试通过 12/12，示例验证通过 8/8，Markdown CLI lint 也通过。
  - **RAGAS 端到端运行:** 迁移后的 Session 2 脚本运行了两次，退出代码均为 0。其 notebook 代码单元也运行成功，三个指标均已执行，退出代码为 0。两者均使用 `FOUNDRY_LOCAL_ENDPOINT` 在一个隔离的 SDK 2.5.0 Web 服务上，该服务托管缓存的 `qwen3.5-0.8b-generic-cpu:3`，而非默认 `qwen3-0.6b`.
  - **LangChain 和 Semantic Kernel:** LangChain `create_agent` 和 Semantic Kernel 的聊天与 `kernel.invoke` 调用均在同一端点上成功。由于该模型拒绝结构化工具调用，因此未运行工具调用执行。
  - **隔离:** 应用和日志路径均已隔离，缓存的模型文件未更改。SDK 以相同大小重写了缓存的 `foundry.modelinfo.json` 元数据文件；未比较其内容。

## 阶段 5：安全审查

| ID | 领域 | 发现 | 严重性 | CVE 或 CWE | 修复 | 披露途径 |
|---|---|---|---|---|---|---|
| S1 | 受限安全后续跟进 | 经过删节的扫描在可访问的历史记录中发现潜在的凭据模式匹配。有效性和影响尚未确认；详情不予披露。 | 高 (暂定；需要私下验证) | 不予披露 | 私下验证；若有效则撤销/并轮换凭据，评估历史记录补救措施。此处不包含公开详情或凭据值。 | 私下报告途径；未提交报告。 |
| S2 | 本地服务器暴露 | 此前有几个本地示例绑定到所有网络接口。 | 低 | CWE-668 | 已将本地默认设置改为回环地址；云容器示例仍绑定到容器地址，现在要求使用经过身份验证且受访问控制的入口。 | 公开文档修复 |
| S3 | Chainlit 依赖项 | 此前声明的版本受到私有依赖项警报影响；详情不予披露。 | 高 (警报详情不予披露) | 不予披露 | 已将声明的版本更新为 2.12.0；由于测试环境中的软件包不可用，干净安装和运行时验证仍受阻。 | 公开依赖项更新；公告详情仍属私密信息 |
| S4 | RAG 评估依赖项 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) 将 `>=0.2.3, <=0.4.3` 列为受影响版本，且没有已修补版本。 [上游 RAGAS 0.4.4 发行说明](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) 明确指出其中修复了 CVE-2026-6587。 | 低 | CVE-2026-6587 | 已将 Workshop 的 RAGAS 固定到 0.4.4，避开受影响版本范围。在隔离的 Python 3.12 安装中， `pip check` 通过；示例中的旧版指标导入 `Dataset`, `ChatOpenAI`以及 `evaluate` 参数均兼容。未运行完整评估/模型推理。2026-12-13 后续跟进：示例和 notebook 现在使用 `ragas.metrics.collections` API，阶段 4 记录了它们的端到端运行。 | 公开依赖项更新 |
| S5 | Workshop 远程端点 | 非回环 HTTP 端点可能在未加密传输的情况下发送提示和响应。 | 中 | CWE-319 | 该辅助程序现在要求使用 HTTPS，localhost/回环地址除外；一项针对性单元测试和七个 Windows 端点策略用例均通过。未向远程端点发送请求。 | 已在此 PR 中修复 |

经过删节的扫描尝试扫描全部六个本地 ref 和稀疏工作树。扫描时涵盖了仅存在于分支中的七个提交，但由于缺少 2,785 个 Git 对象，在完成全部历史记录扫描前便停止；未扫描稀疏检出排除项和被忽略的工作树文件。后续跟进更改的变更文件另行使用 Gitleaks 扫描，未发现匹配项。此检出不是浅克隆，有 656 个提交可从 `origin/main`到达，但这并不代表已完整覆盖秘密扫描。历史发现需要私下验证；私有公告/报告端点不可用，因此未提交报告。协调人员确认已启用 Dependabot 警报和安全更新、秘密扫描及推送保护；未返回未处理的秘密扫描警报。单独的私有依赖项警报详情仍不予披露，且其版本未更改。S4 记录了公开的 RAGAS 公告和上游 v0.4.4 发行版修复。这并不意味着所有依赖项或示例都安全： `pip-audit`, `npm audit`，且未完成 .NET 漏洞检查。在已检查的工作流集合中未找到 CodeQL 工作流，但 PR 的 CodeQL 状态检查已通过。此处不复述任何凭据值或位置。

针对性的只读代码审查发现了 S5。当前源代码更改应用了 HTTPS 要求，回归测试和七个 Windows 端点策略用例均已通过；未向远程端点发送请求，最终缓解措施尚未经过独立复审。历史匹配项和未完成的依赖项审计仍未解决。

## 阶段 6：新发现问题分流

| ID | 模块或路径 | 发现 | 类别 / 标签 | 严重性 | 决定 | 关联 issue 或 PR |
|---|---|---|---|---|---|---|
| T1 | 英文文档和 Workshop notebook | Foundry Local CLI 命令已过时，端点假设固定不变 | 内容错误 / `documentation` | 高 | 在此分支中修复；剩余旧 SDK/API 用法需要针对性后续跟进 | #214 与 Module06 相关；大多数路径没有直接匹配项 |
| T2 | Module02 和简介 | 模型标识符错误、模型能力声明缺乏支持，以及缺少来源的量化声明 | 内容错误 / `documentation` | 中到高 | 已应用修复；不确定的声明已作限定或删除 | 未发现 |
| T3 | Workshop/脚本 | 验证脚本存在语法/导入/状态/输出处理缺陷 | 损坏的示例 / `bug` | 中 | 在此分支中修复；验证器通过 8/8 | 未发现 |
| T4a | Module08 示例 01–07 和 09–10 | Foundry Local Python SDK 调用与声明的依赖项版本不完全一致 | 损坏的示例 / `bug` | 高 | 已提交获批的 issue [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219)；记录支持的版本，并迁移或固定受影响的示例。 | 没有直接匹配项； #214 涉及翻译报告 |
| T4b | WorkshopForAgentic Acts 1–3 | Agent Framework 和 Ollama 示例使用的 API 与依赖项不一致或已过时 | 损坏的示例 / `bug` | 高 | 已提交获批的 issue [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223)；在声称支持端到端运行前，统一软件包版本、API 和设置说明。 | 未发现 |
| T5 | Module08 示例 08 | 声明的 Electron builder 版本无效，缺少 lockfile，README/中的脚本路径缺失 | 损坏的示例 / `bug` | 高 | 已提交获批的 issue [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224)；修复清单和所引用的文件，然后验证安装/构建/测试。 | 未发现 |
| T8 | 依赖项 | 一项私有警报没有已修补版本；软件包/公告详情在此不予披露 | 安全 / 私密 | 低 (警报元数据) | 记录供维护者参考；在上游修复之前未更改版本。 | 私有 Dependabot 警报 |
| T6a | Module01 | 平台和推理示例包含不受支持或过时的 API 用法 | 内容错误 / `documentation` | 中到高 | 已提交获批的 issue [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218)；根据官方参考资料检查可运行代码片段。 | 未发现 |
| T6b | Module04 | 优化框架命令、标志和软件包 extras 需要验证和更正 | 内容错误 / `documentation` | 高 | 已提交获批的 issue [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222)；验证每个框架操作指南并更新不受支持的步骤。 | #210 是一项独立的硬件指南改进 |
| T6c | Module05 | 蒸馏和微调示例包含不受支持的 Azure ML/Olive 入口点或未经验证的配置 | 内容错误 / `documentation` | 中到高 | 已提交获批的 issue [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220)；Azure ML 调用模式已更正，Olive CLI 模式已根据官方文档检查，但仍需验证方案选择和其他配置。 | 未发现 |
| T6d | Module06 | Agent Framework、函数调用和 MCP 示例需要验证 API/版本 | 内容错误 / `documentation` | 高 | 已提交获批的 issue [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221)；根据当前官方参考资料更新示例和传输术语。 | #214 与翻译报告相关； #211 提议了一个独立的 MCP 资源 |
| T7 | 受限安全发现 | 潜在敏感数据匹配项需要私下验证；详情不予披露 | 安全 / 私密 | 待验证，尚未分配 | 需要私下报告；由于端点不可用，未提交报告。 | 无公开 issue/PR |

Fleet PR #226，处理 issue #218（涉及 Module01）仅依据索引摘录检查了供应商文档。无法进行硬件执行，多个供应商网站无法访问，且自动秘密扫描和 CodeQL 不可用；新增文本已手动检查。这并不能证明硬件验证或自动安全/代码扫描覆盖完整。其后续 head `268fd9f2d00835a165d51783aa0ae7200677db17` 报告更新了 Python/.NET 前置条件和 SDK/CLI 指引，但仅进行了 CPU API 检查。未进行 TensorRT GPU、Apple Metal 和 Qualcomm/NPU 验证。该 PR 还记录了针对 Olive 0.13.0 导入失败的条件性 `opentelemetry-sdk<1.46` 解决方法。

其他独立堆叠 PR 的证据不能作为本 PR 或其基线的证据。Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05，head `6adbac677ed383566eae997e78607048e378336c`) 报告了 Azure SDK 导入和离线作业构建、Olive 0.13.0 标志/extras，以及围栏代码语法验证。未运行云端训练、GPU 微调、模型下载或 ONNX 转换。蒸馏 API 仍处于实验阶段，且未验证符合条件的八个月云模型弃用日期。Fleet PR [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06) 报告了官方 SDK 参考资料/签名、Python 语法、计算器/企业模拟，以及真实 MCP 2.3.0 回环往返测试；未运行实时模型推理，也未进行专门的自动秘密扫描、审查或 CodeQL 扫描。 #214 的英文目录已能正常解析； #228 修复了缺失的围栏和计算器，翻译内容未更改。这些验证仅适用于各自独立的堆叠 PR。

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08/示例/08 Electron，head `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 报告了九项隔离测试、现有 Node 语法检查、JSON/路径检查和八项依赖项元数据检查。未运行 npm、启动应用、生成 lockfile，也未验证 Windows 安装、推理、打包或实时目录；目录/网站 DNS 不可用，因此仅检查了已发布的 SDK 2.5.0 接口。Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgentic，head `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) 报告了软件包安装、API 签名、编译和七项模拟 notebook/审批测试。未运行端到端 Ollama、DevUI、网页搜索或音频流程，也未进行专门的公告、秘密、审查或 CodeQL 扫描。其后续 head `2532c0d06178ed1a6ddbed40e07060a01b948ba3` 将社区版 VibeVoice-7B 路径替换为官方 `microsoft/VibeVoice-Realtime-0.5B` 版本，并报告生成了一个 21.5 秒的双人声 CPU 音频片段；完整节目、GPU/MPS 和可听免责声明的聆听检查仍未验证。这些验证仅适用于各自独立的堆叠 PR。

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231)，处理问题 #222，并通过五个 Module04 演练进行处理，目标是 `content-validation/2026-12-12`，报告了 Linux 上成功完成的/Python 3.12 OpenVINO/NNCF 合成 CPU 量化与压缩，以及 QNN ONNX 准备和参考推理。还报告了 21 项 Python、53 项 Bash 和 1 项 JSONL 语法检查；已发布 Olive wheel 的标志检查和 MLX 解析器检查；以及 GenAI API 检查。未运行原生 llama.cpp 构建、完整模型导出/生成、Metal/GPU/NPU/QNN SDK 执行，也未下载任何权重。Olive 源码返回 404，Qualcomm 直接获取失败，因此采用了已发布软件包和官方搜索结果作为依据。托管式审查、CodeQL、机密扫描和公告工具均不可用；本地模式扫描和 `pip check` 均通过。这仍是独立的 Fleet 证据，并非对 #225 的验证；未合并或关闭任何事项。

用户批准试运行计划后，提交了上述七个公开问题。每个问题都使用现有的错误报告模板和现有的 `bug` 或 `documentation` 标签。受限的安全问题未公开提交。

## 阶段 7：内容更新范围

修改着重于已确认且可信度高的更正，而非重写每一课。各模块 README 尚未统一采用概述/目标/先决条件/设置/运行/故障排除/安全/后续步骤结构，而且一些代码示例仍与当前软件包不兼容。未编辑任何翻译。 `CHANGELOG.md` 记录了本次审查的更新。

## 阶段 8：交付阻碍与建议的后续步骤

- 私下核实受限扫描的匹配项；如果它是有效凭据，应立即轮换并评估如何修复历史记录。未提交私人报告；由于无法获取所需的 Git 对象，扫描对完整历史记录的覆盖并不完整。
- 在声称 Module08 或 Workshop 端到端兼容之前，先修复当前的 Foundry Local SDK 不匹配问题。
- 修复 Electron 示例的依赖清单/和锁文件，并补齐缺失的引用文件，然后运行其单元测试和构建检查。
- 将 WorkshopForAgentic 迁移到当前的 Agent Framework/和 Ollama API，并运行第 1 至第 3 幕，包括审批关卡。
- 将 Module01/04/05/06 中未经验证的 API 代码片段替换掉，或明确标注为概念示例，然后根据可访问的官方来源进行验证。
- 在已配置的环境中运行笔记本并进行依赖项审计；在受支持的硬件上验证仅适用于 Windows 的示例以及 GPU/和 NPU 示例。
- 在维护者权限下检查 Dependabot、机密扫描和 CodeQL 设置；仅在代码库所有者确定策略后添加 CodeQL。
- 与维护者一起审查单独的私人依赖项警报；没有有依据的缓解措施时，不要更改其要求。
- 本报告随审查 PR 一同提交。上述端到端验证和私人后续处理的限制仍予以明确说明，并需维护者关注。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->