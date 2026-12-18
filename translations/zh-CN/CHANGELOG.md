# 更新日志

此处记录了 EdgeAI for Beginners 的所有重要变更。本项目按日期记录条目，并采用 Keep a Changelog 风格 (新增、变更、修复、移除、文档、迁移).

## 2026-12-13

### 变更
- 将 Azure 云示例从已注明日期的 `2024-08-01-preview` 端点迁移至正式发布的 Microsoft Foundry Models v1 API，地址为 `/openai/v1/`.
- 将课程要求和安装示例中的 Python OpenAI SDK 最低版本更新为 3.68.0。
- 说明 Foundry Local 是正式发布的产品，但其当前 Python SDK 软件包在 PyPI 上仍处于 Alpha 阶段，CLI 仍处于 Preview 阶段；由于尚未确认有正式发布的 Python SDK，因此课程保留最新 Python 软件包版本固定项。
- 将 Workshop 依赖项版本固定更新为支持课程最低 Python 3.11 要求的最新版本：datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1 和 Rich 15.0.0。NumPy 2.5 和 scikit-learn 1.10 需要 Python 3.12。
- 更新 Module08 `requests` 版本固定项为 2.34.2。
- 将 Workshop Session 2 的 RAGAS 示例和笔记本从已弃用的 `ragas.metrics` 实例和 `evaluate()` 调用迁移至 `ragas.metrics.collections` ，使用 `llm_factory`.
- 更新 Module08 示例 10 中的 LangChain 和 Semantic Kernel 示例，以使用 LangChain 1.x `create_agent` 以及 Semantic Kernel 的 `async_client` 和 keyword `kernel.invoke` 参数，并提高对应的最低版本要求。

### 移除
- 从 Module08 示例 09 和 10 中移除已弃用的 `asyncio` PyPI backport； `asyncio` 随 Python 一同提供。
- 从 Module08 示例 10 中移除未使用的 `langchain-community` 依赖项。

## 2026-12-12

### 变更
- 更新 Foundry Local CLI 示例，以使用当前的 `foundry run`, `foundry server`以及模型/缓存命令。
- 说明 Foundry Local 会分配动态端口，示例应使用 `foundry server status`.
- 移除缺乏依据的课程总时长和 Phi Silica 性能声明。
- 更新 Gemma 和 Qwen 指南，区分可用的模型权重与许可条款，并引用最新的模型卡。

### 修复
- 修正 Workshop 验证脚本的导入匹配问题和一处 Python 语法错误。
- 更新 Workshop 冒烟测试运行器，以模块形式调用示例，并使用当前的 Foundry Local 状态命令。
- 修正 Markdown CLI 检查器，使其允许受支持的 `foundry model info`, `download`和 `unload` 命令；恢复其英文示例并添加回归测试。
- 将 Module08 聊天示例的 Chainlit 依赖项更新为当前已修补的版本。

## 2025-10-30

### 新增 - Module06 AI Agents 综合增强
- **Microsoft Agent Framework 集成** (`Module06/01.IntroduceAgent.md`):
  - 新增 Microsoft Agent Framework 完整章节，介绍如何开发适用于生产环境的智能体
  - 介绍与 Foundry Local 集成以进行边缘部署的详细模式
  - 提供使用专用 SLM 模型进行多智能体编排的示例
  - 介绍包含资源管理和监控的企业部署模式
  - 介绍边缘智能体系统的安全与合规功能
  - 真实世界的实施示例 (零售、医疗保健、客户服务)

- **生产级 SLM 智能体部署策略**:
  - **Foundry Local**: 完整的企业级边缘 AI 运行时文档，涵盖安装、配置和生产模式
  - **Ollama**: 增强面向社区的部署，提供全面的监控和模型管理
  - **VLLM**: 高性能推理引擎，具有高级优化技术和企业功能
  - 为这三个平台提供生产部署清单和对比表

- **边缘优化 SLM 框架增强**:
  - **ONNX Runtime**: 新增全面章节，介绍跨平台 SLM 智能体部署
  - 适用于 Windows、Linux、macOS、iOS 和 Android 的通用部署模式
  - 硬件加速选项 (CPU、GPU、NPU) 并支持自动检测
  - 适用于生产环境的功能和针对智能体的优化
  - 与 Microsoft Agent Framework 集成的完整实施示例

- <strong>参考资料与延伸阅读</strong>:
  - 包含 100 多个权威来源的综合资源库
  - 关于 AI 智能体和小型语言模型的核心研究论文
  - 所有主要框架和工具的官方文档
  - 行业报告、市场分析和技术基准
  - 教育资源、会议和社区论坛
  - 标准、规范和合规框架

### 变更 - Module06 内容现代化
- <strong>增强学习目标</strong>: 新增 Microsoft Agent Framework 掌握能力和边缘部署能力
- <strong>聚焦生产环境</strong>: 从概念性指导转向可直接实施的指导，并提供生产环境示例
- <strong>代码示例</strong>: 将所有示例更新为采用现代 SDK 模式和最佳实践
- <strong>架构模式</strong>: 新增分层智能体架构以及边缘到云端的协调机制
- <strong>性能优化</strong>: 补充资源管理和自动扩缩建议

### 文档 - Module06 结构增强
- **全面介绍 Agent Framework**: 从基础概念到企业部署
- <strong>生产部署策略</strong>: 提供 Foundry Local、Ollama 和 VLLM 的完整指南
- <strong>跨平台优化</strong>: 新增 ONNX Runtime，支持通用部署
- <strong>资源库</strong>: 提供丰富的参考资料，以便持续学习和实施

### 新增 - Module06 Model Context Protocol (MCP) 文档更新
- **MCP 入门介绍现代化** (`Module06/03.IntroduceMCP.md`):
  - 根据 modelcontextprotocol.io 上的最新 MCP 规范进行了更新 (2025-06-18 版本)
  - 新增官方 USB-C 类比，说明用于标准化 AI 应用连接的方式
  - 根据官方双层设计更新架构章节 (数据层 + 传输层)
  - 扩充核心原语文档，加入服务器原语 (工具、资源、提示) 以及客户端原语 (采样、引导、日志记录)

- **全面的 MCP 参考资料与资源**:
  - 新增 **MCP 入门** 链接 (https://aka.ms/mcp-for-beginners) 
  - MCP 官方文档和规范 (modelcontextprotocol.io)
  - 开发资源，包括 MCP Inspector 和参考实现
  - 技术标准 (JSON-RPC 2.0、JSON Schema、OpenAPI、Server-Sent Events)


### 新增 - Module04 Qualcomm QNN 集成
- **新章节 7：Qualcomm QNN 优化套件** (`Module04/05.QualcommQNN.md`):
  - 全面的 400 多行指南，介绍 Qualcomm 的统一 AI 推理框架
  - 详细介绍异构计算 (Hexagon NPU、Adreno GPU、Kryo CPU)
  - 针对 Snapdragon 平台的硬件感知优化，并具备智能工作负载分配功能
  - 高级量化技术 (INT8、INT16、混合精度) 适用于移动设备部署
  - 针对电池供电设备和实时应用的高能效推理优化
  - 包含 QNN SDK 设置和环境配置的完整安装指南
  - 实用示例：PyTorch 到 QNN 的转换、多后端优化、上下文二进制文件生成
  - 高级用法模式：自定义后端配置、动态量化、性能分析
  - 全面的故障排查章节和社区资源

- **增强 Module04 结构**:
  - 更新 README.md，纳入 7 个循序渐进的章节 (原为 6 个)
  - 在性能基准表中新增 Qualcomm QNN (速度提升 5-15 倍，内存减少 50-80%)
  - 提供移动 AI 部署和功耗优化方面的全面学习成果

### 变更 - Module04 文档更新
- **增强 Microsoft Olive 文档** (`Module04/03.MicrosoftOlive.md`):
  - 新增全面的 Olive Recipes Repository 章节，介绍 100 多个预构建优化配方
  - 详细介绍支持的模型系列 (Phi、Llama、Qwen、Gemma、Mistral、DeepSeek)
  - 提供配方自定义和社区贡献的实用示例
  - 补充性能基准和集成指南

- **调整 Module04 章节顺序**:
  - Apple MLX 移至第 5 节 (原为第 6 节)
  - Workflow Synthesis 移至第 6 节 (原为第 7 节)  
  - Qualcomm QNN 定为第 7 节 (专用移动设备/边缘计算侧重点)
  - 相应更新所有文件引用和导航链接

### 修复 - Workshop 示例验证
- **chat_bootstrap.py 验证与修复**:
  - 修复损坏的导入语句 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 在 util 软件包中创建缺失的 `__init__.py` ，以正确解析 Python 模块
  - 安装所需依赖项 (openai、foundry-local-sdk) 在 conda 环境中
  - 成功验证示例使用默认提示和自定义提示均可执行
  - 确认与 Foundry Local 服务及模型加载的集成 (启用了 CUDA 优化的 phi-4-mini)

### 文档 - 综合指南更新
- **全面重组 Module04 README.md**:
  - 将 Qualcomm QNN 与 OpenVINO、Olive、MLX 一同列为主要优化框架
  - 更新章节学习成果，纳入移动 AI 部署和功耗优化
  - 通过 QNN 指标以及移动设备相关场景增强性能对比表/边缘用例
  - 保持从企业解决方案到平台专属优化的逻辑递进

- <strong>交叉引用和导航</strong>:
  - 更新所有内部链接和文件引用，以匹配新的章节编号
  - 扩充工作流综合说明，纳入移动设备、桌面和云端环境
  - 新增 Qualcomm 开发者生态的全面资源链接

## 2025-10-08

### 新增 - Workshop 综合更新
- **全面重写 Workshop README.md**:
  - 新增全面的引言，阐释 Edge AI 的价值主张 (隐私、性能、成本)
  - 制定 6 项核心学习目标，并详细说明相应能力
  - 新增学习成果表，包含交付成果和能力矩阵
  - 加入面向职业发展的技能章节，提升行业相关性
  - 新增快速入门指南，包含先决条件和三步设置流程
  - 为 Python 示例创建资源表 (8 个文件及其运行时间)
  - 新增 Jupyter 笔记本表 (8 个笔记本及其难度评级)
  - 创建文档表 (7 份关键文档及其使用时机指南)
  - 针对不同技能水平新增学习路径建议

- **Workshop 验证和测试基础设施**:
  - 创建 `scripts/validate_samples.py` ，用于全面验证语法、导入和最佳实践
  - 创建 `scripts/test_samples.py` ，用于对所有 Python 示例进行冒烟测试的运行器
  - 将验证文档添加到 `scripts/README.md`

- <strong>全面的文档</strong>:
  - 创建 `SAMPLES_UPDATE_SUMMARY.md` ，提供 400 多行的详细指南，介绍所有改进
  - 创建 `UPDATE_COMPLETE.md` ，总结更新完成情况
  - 创建 `QUICK_REFERENCE.md` ，作为 Workshop 快速参考卡

### 变更 - Workshop Python 示例现代化
- **更新全部 8 个 Python 示例，采用最佳实践**:
  - 在所有 I/O 操作周围使用 try-except 块，增强错误处理
  - 新增类型提示和全面的文档字符串
  - 实施一致的 [INFO]/[ERROR]/[RESULT] 日志记录模式
  - 为可选导入添加安装提示保护
  - 改进所有示例中的用户反馈

- **session01/chat_bootstrap.py**:
  - 增强客户端初始化，提供全面的错误消息
  - 通过区块验证改进流式处理的错误处理
  - 改进服务不可用时的异常处理

- **session02/rag_pipeline.py**:
  - 为 sentence-transformers 添加导入保护和安装提示
  - 增强嵌入和生成操作的错误处理
  - 通过结构化结果改进输出格式

- **session02/rag_eval_ragas.py**:
  - 为可选导入添加保护 (ragas、datasets) 并提供易于理解的错误消息
  - 新增评估指标的错误处理
  - 增强评估结果的输出格式

- **session03/benchmark_oss_models.py**:
  - 实现优雅降级 (模型发生故障时仍会继续运行)
  - 新增详细的进度报告和逐模型错误处理
  - 增强统计计算，提供全面的错误恢复机制

- **session04/model_compare.py**:
  - 新增类型提示 (Tuple 返回类型)
  - 通过结构化 JSON 结果改进输出格式
  - 实现逐模型错误处理和错误恢复

- **session05/agents_orchestrator.py**:
  - 增强 Agent.act() 并添加全面的文档字符串
  - 新增流水线错误处理，并按阶段记录日志
  - 改进内存管理和状态跟踪

- **session06/models_router.py**:
  - 完善所有路由组件的函数文档
  - 在 route() 函数中新增详细日志记录
  - 通过结构化结果改进测试输出

- **session06/models_pipeline.py**:
  - 为 chat() 辅助函数新增错误处理
  - 增强流水线() 并添加阶段日志记录和进度报告
  - 改进 main() 并加入全面的错误恢复机制

### 文档 - 增强 Workshop 文档
- 更新主 README.md，新增 Workshop 章节，重点介绍实践学习路径
- 增强 STUDY_GUIDE.md，新增全面的 Workshop 章节，包括：
  - 学习目标和学习重点
  - 自我评估问题
  - 动手练习及预计用时
  - 集中学习和兼职学习的时间安排
  - 将 Workshop 添加到进度跟踪模板
- 将时间安排指南从 20 小时更新为 30 小时 (其中包括 Workshop)
- 在 README 中新增 Workshop 示例说明和学习成果

### 修复
- 解决 Workshop 示例中错误处理模式不一致的问题
- 通过适当的保护措施修复可选依赖项导入错误
- 修正关键函数中缺失的类型提示
- 改进错误场景下用户反馈不足的问题
- 通过全面的测试基础设施修复验证问题

---

## 2025-09-23

### 已更改 - 主要模块 08 现代化改造
- **全面遵循 Microsoft Foundry-Local 仓库模式**
  - 更新所有代码示例，改用现代化的 `FoundryLocalManager` 以及 OpenAI SDK 集成
  - 将已弃用的手动 `requests` 调用替换为正确的 SDK 用法
  - 使实现模式与 Microsoft 官方文档和示例保持一致

- **05.AIPoweredAgents.md 现代化改造**:
  - 更新多智能体编排，采用现代 SDK 模式
  - 增强协调器实现，加入高级功能 (反馈循环、性能监控)
  - 添加全面的错误处理和服务运行状况检查
  - 集成对本地示例的适当引用 (`samples/05/multi_agent_orchestration.ipynb`)
  - 更新函数调用示例，采用现代化的 `tools` 参数，而非已弃用的 `functions`
  - 添加包含监控和统计跟踪功能的生产就绪模式

- **06.ModelsAsTools.md 全面重写**:
  - 将基础工具注册表替换为智能模型路由器实现
  - 添加基于关键词的模型选择，以适配不同任务类型 (通用、推理、代码、创意)
  - 集成基于环境的配置，支持灵活分配模型
  - 增强全面的服务运行状况监控和错误处理功能
  - 添加生产部署模式，支持请求监控和性能跟踪
  - 与本地实现保持一致，见 `samples/06/router.py` 和 `samples/06/model_router.ipynb`

- <strong>改进文档结构</strong>:
  - 添加概述部分，突出改造内容和 SDK 对齐情况
  - 添加表情符号并优化格式，提高可读性
  - 在文档中适当引用本地示例文件
  - 包含生产就绪的实现指南和最佳实践

### 新增
- 在模块 08 文件中添加全面的概述部分，突出对现代 SDK 的集成
- 架构亮点，展示高级功能 (多智能体系统、智能路由)
- 直接引用本地示例实现，便于动手体验
- 提供生产部署指南，介绍监控和错误处理模式
- 提供具有高级功能和基准测试的交互式 Jupyter 笔记本示例

### 修复
- 文档与实际示例实现之间的不一致
- 模块 08 中过时的 SDK 用法模式
- 缺少对全面本地示例库的引用
- 不同章节中的实现方法不一致

---

## 2025-09-18

### 新增
- 模块 08：Microsoft Foundry Local – 完整开发者工具包
  - 六个课程：设置、Azure AI Foundry 集成、开源模型、前沿演示、智能体和模型即工具
  - 可运行示例位于 `Module08/samples/01`–`06` 并附带 Windows cmd 说明
    - `01` REST 快速聊天 (`chat_quickstart.py`)
    - `02` OpenAI SDK 快速入门/支持 Foundry Local 和 Azure OpenAI (`sdk_quickstart.py`)
    - `03` CLI 列表与基准测试 (`list_and_bench.cmd`)
    - `04` Chainlit 演示 (`app.py`)
    - `05` 多智能体编排 (`python -m samples.05.agents.coordinator`)
    - `06` 模型即工具路由器 (`router.py`)
- 在第 2 课的 SDK 示例中支持 Azure OpenAI，并通过环境变量进行配置
- `.vscode/settings.json` 指向 `Module08/.venv` 并改进 Python 分析解析
- `.env` 使用 `PYTHONPATH` VS Code 提示/Pylance 感知

### 已更改
- 默认模型已更新为 `phi-4-mini` 在模块 08 文档和示例中；删除了模块 08 中残留的 `phi-3.5` 提及
- 路由器 (`Module08/samples/06/router.py`) 改进：
  - 通过以下方式发现端点： `foundry service status` 使用正则表达式解析
  - `/v1/models` 启动时进行运行状况检查
  - 支持通过环境变量配置模型注册表 (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 已更新依赖项： `Module08/requirements.txt` 现在包含 `openai` (以及 `requests`, `chainlit`)
- 已澄清 Chainlit 示例指南并补充故障排除内容；通过工作区设置解决导入解析问题

### 已修复
- 已解决导入问题：
  - 路由器不再依赖不存在的 `utils` 模块；函数已内联
  - 协调器使用相对导入 (`from .specialists import ...`) 并通过模块路径调用
  - VS Code/Pylance 配置，用于解析 `chainlit` 和软件包导入
- 更正了 `STUDY_GUIDE.md` 中的小拼写错误，并添加了模块 08 覆盖内容

### 已移除
- 删除了未使用的 `Module08/infra/obs.py` 并移除了空的 `infra/` 目录；文档中仍将可观测性模式作为可选内容保留

### 已迁移
- 将模块 08 演示整合到 `Module08/samples` 下，并按课程编号划分文件夹
  - 将 Chainlit 应用迁移到 `samples/04`
  - 将智能体迁移到 `samples/05` 并添加了 `__init__.py` 文件以支持软件包解析

### 文档
- 模块 08 的课程文档和所有示例 README 均补充了 Microsoft Learn 和可信供应商的参考资料
- `Module08/README.md` 已更新，添加示例概览、路由器配置和验证提示
- `Module07/README.md` Windows Foundry Local 部分已根据 Learn 文档完成验证
- `STUDY_GUIDE.md` 已更新：
  - 在概览、日程和进度跟踪器中添加模块 08
  - 添加全面的参考资料章节 (Foundry Local、Azure AI、Olive、ONNX Runtime、OpenVINO、MLX、Llama.cpp、vLLM、Ollama、AI Toolkit、Windows ML)

---

## 历史 (摘要)
- 课程架构和模块已建立 (模块 01–07)
- 迭代式内容现代化改造、格式标准化并新增案例研究
- 扩展优化框架的覆盖范围 (Llama.cpp、Olive、OpenVINO、Apple MLX)

## 未发布 / 待办事项 (提案)
- 可选的逐示例冒烟测试，用于验证 Foundry Local 是否可用
- 审查译文，使模型引用保持一致 (例如， `phi-4-mini`) 在适当情况下
- 如果团队倾向于在整个工作区启用严格检查，则添加最精简的 pyright 配置

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->