# AGENTS.md

> **EdgeAI for Beginners 贡献者开发指南**
> 
> 本文档为使用此代码库的开发者、AI 智能体和贡献者提供全面信息，涵盖环境设置、开发工作流、测试和最佳实践。
> 
> <strong>最后更新</strong>: 2026 年 12 月 12 日 | <strong>文档版本</strong>: 3.1

## 目录

- [项目概述](#project-overview)
- [代码库结构](#repository-structure)
- [先决条件](#prerequisites)
- [设置命令](#setup-commands)
- [开发工作流](#development-workflow)
- [测试说明](#testing-instructions)
- [代码风格指南](#code-style-guidelines)
- [拉取请求指南](#pull-request-guidelines)
- [翻译系统](#translation-system)
- [Foundry Local 集成](#foundry-local-integration)
- [构建和部署](#build-and-deployment)
- [常见问题和故障排除](#common-issues-and-troubleshooting)
- [其他资源](#additional-resources)
- [项目特定说明](#project-specific-notes)
- [获取帮助](#getting-help)

## 项目概述

EdgeAI for Beginners 是一个全面的教育代码库，旨在教授使用小型语言模型进行边缘 AI 开发 (SLM)。课程涵盖 EdgeAI 基础知识、模型部署、优化技术，以及使用 Microsoft Foundry Local 和各种 AI 框架进行生产级实现。

**关键技术:**
- 通用示例使用 Python 3.8+；Foundry Local SDK 示例使用 Python 3.11+
- .NET C# (AI/ML 示例)
- JavaScript/使用 Electron 的 Node.js (桌面应用程序)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- AI 框架：LangChain、Semantic Kernel、Chainlit
- 模型优化：Llama.cpp、Microsoft Olive、OpenVINO、Apple MLX

**代码库类型:** 教育内容代码库，包含 8 个模块和 10 个全面的示例应用程序

**架构:** 多模块学习路径，配有演示边缘 AI 部署模式的实践示例

## 代码库结构

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## 先决条件

### 必需工具

- **Python 3.11+** - 用于 Foundry Local SDK 2.5.0 示例；其他示例可能有各自的要求
- **Node.js 16+** - 用于 Electron 示例应用程序
- **Git** - 用于版本控制
- **Microsoft Foundry Local** - 用于在本地运行 AI 模型

### 推荐工具

- **Visual Studio Code** - 配备 Python、Jupyter 和 Pylance 扩展
- **Windows Terminal** - 提供更好的命令行使用体验 (Windows 用户)
- **Docker** - 用于容器化开发 (可选)

### 系统要求

- <strong>内存</strong>: 至少 8GB；多模型场景建议使用 16GB 以上
- <strong>存储空间</strong>: 为模型和依赖项预留 10GB 以上可用空间
- <strong>操作系统</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>硬件</strong>: 支持 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 可选，但建议使用

### 知识准备

- 具备 Python 编程基础
- 熟悉命令行界面
- 了解 AI/ML 概念 (用于示例开发)
- Git 工作流和拉取请求流程

## 设置命令

### 代码库设置

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Python 示例设置 (Module08 和 Workshop 示例)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Node.js 示例设置 (示例 08 - Windows 聊天应用)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Foundry Local 设置

运行示例需要 Foundry Local。请从官方代码库下载并安装：

**安装:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- <strong>手动</strong>: 从以下位置下载 [发布页面](https://github.com/microsoft/Foundry-Local/releases)

**快速入门:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

<strong>注意</strong>: Foundry Local 会根据你的硬件自动选择最佳模型变体 (CUDA GPU、Qualcomm NPU 或 CPU).

### GA 状态和 API 指引

- Microsoft 已宣布 Foundry Local 正式发布，但不要假设每个 SDK 或工具都处于相同的生命周期阶段。截至 2026-12-13，最新的 Python 包 `foundry-local-sdk` 2.5.0 在 PyPI 上被归类为 Alpha；较早的 1.2.4 包也被归类为 Alpha。请在这些示例中使用固定版本 2.5.0 的包，但在官方包元数据确认 GA 版本之前，应将其 Python API 描述为 Alpha。
- Foundry Local CLI 在 Microsoft Learn 中标记为 Preview。最新 CLI 版本为 `cli-preview-0.14.0`；CLI 说明应标记为 Preview，而非 GA。
- 课程中的 Azure 云示例使用正式发布的 Microsoft Foundry Models v1 OpenAI 兼容 API。请将基础 URL 设置为 `<resource-endpoint>/openai/v1/`；不要添加带日期的 `api-version` 参数。课程目前未使用 `azure-ai-projects`，因此不要将其作为未使用的依赖项添加。
- 课程环境中 OpenAI Python 客户端的最低版本为 `3.68.0`。请确保 requirements 文件和 notebook 安装单元格中的最低版本一致。

官方状态参考：

- [Foundry Local GA 公告](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [PyPI 上的 Foundry Local Python SDK](https://pypi.org/project/foundry-local-sdk/)
- [Foundry Local CLI 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Microsoft Foundry Models v1 API 生命周期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [PyPI 上的 OpenAI Python SDK](https://pypi.org/project/openai/)

## 开发工作流

### 内容开发

此代码库主要包含 **Markdown 教育内容**. 进行更改时：

1. 编辑相应模块目录中的 `.md` 文件
2. 遵循现有格式规范
3. 确保代码示例准确并经过测试
4. 必要时更新相应的翻译内容 (或交由自动化处理)

### 示例应用程序开发

对于 Module08 Python 示例 (示例 01-07、09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

对于 Workshop Python 示例：
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

对于 Electron 示例 (示例 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### 示例应用程序测试

Python 示例没有自动化测试，但可以通过运行来验证：
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Electron 示例包含测试基础设施：
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## 测试说明

### 内容验证

此代码库使用自动化翻译工作流。翻译无需手动测试。

**内容更改的手动验证:**
1. 通过预览来检查 Markdown 渲染效果 `.md` 文件
2. 验证所有链接均指向有效目标
3. 测试文档中包含的代码片段
4. 检查图片是否能够正常加载

### 示例应用程序测试

**Module08/示例/08 (Electron 应用) 包含全面的测试:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Python 示例应手动测试:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## 代码风格指南

### Markdown 内容

- 使用一致的标题层级 (# 用于标题， ## 用于主要章节， ### 用于子章节)
- 代码块应注明语言： ```python, ```bash、 ```javascript
- 表格、列表和强调格式应遵循现有规范
- 保持行内容易读 (建议控制在 ~80-100 个字符，但不作严格要求)
- 内部引用使用相对链接

### Python 代码风格

- 遵循 PEP 8 规范
- 在适当情况下使用类型提示
- 为函数和类添加文档字符串
- 使用有意义的变量名称
- 保持函数职责明确、简洁

### JavaScript/Node.js 代码风格

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**主要规范:**
- 示例 08 中提供了 ESLint 配置
- 使用 Prettier 格式化代码
- 使用现代 ES6+ 语法
- 遵循代码库中的现有模式

## 拉取请求指南

### 贡献工作流

1. <strong>复刻代码库</strong> 并从以下位置创建新分支 `main`
2. <strong>进行更改</strong> 遵循代码风格指南
3. <strong>充分测试</strong> 按照上述测试说明进行
4. <strong>使用清晰的提交消息</strong> 遵循 Conventional Commits 格式
5. <strong>推送到你的复刻代码库</strong> 并创建拉取请求
6. <strong>回应反馈</strong> 回应维护者在审查期间提出的反馈

### 分支命名约定

- `feature/<module>-<description>` - 新功能或内容
- `fix/<module>-<description>` - 错误修复
- `docs/<description>` - 文档改进
- `refactor/<description>` - 代码重构

### 提交消息格式

遵循 [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**示例:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### 标题格式
```
[ModuleXX] Brief description of change
```
或
```
[Module08/samples/XX] Description for sample changes
```

### 行为准则

所有贡献者都必须遵守 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/)。请在贡献前查看 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) 。

### 提交前

**对于内容更改:**
- 预览所有已修改的 Markdown 文件
- 验证链接和图片是否正常
- 检查拼写和语法错误

**对于示例代码更改 (Module08/示例/08):**
```bash
npm run lint
npm test
```

**对于 Python 示例更改:**
- 测试示例能否成功运行
- 验证错误处理是否正常
- 检查与 Foundry Local 的兼容性

### 审查流程

- 教育内容更改将经过审查，以确保准确清晰
- 代码示例将经过功能测试
- 翻译更新由 GitHub Actions 自动处理

## 翻译系统

**重要:** 此代码库通过 GitHub Actions 使用自动翻译。

- 翻译位于 `/translations/` 目录中 (50 多种语言)
- 通过以下方式自动完成： `co-op-translator.yml` 工作流
- <strong>请勿手动编辑翻译文件</strong> - 它们会被覆盖
- 仅编辑根目录和模块目录中的英文源文件
- 推送到 `main` 分支时会自动生成翻译

## Foundry Local 集成

大多数 Module08 示例都需要运行中的 Microsoft Foundry Local。

### 安装和设置

**安装 Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**安装 Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 启动 Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### SDK 用法 (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### 验证 Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### 示例的环境变量

大多数示例会使用以下环境变量：
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

<strong>注意</strong>: Foundry Local SDK 2.5.0 默认在进程内运行推理。使用 OpenAI 兼容 HTTP 的示例必须显式启动可选 Web 服务，并使用其报告的 URL。目录别名和可用变体取决于硬件，并可能随时间变化。Python 包被归类为 Alpha；CLI 为 Preview。

## 构建和部署

### 内容部署

此代码库主要是文档内容，无需构建流程。

### 示例应用程序构建

**Electron 应用程序 (Module08/示例/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Python 示例:**
无需构建流程；直接使用 Python 解释器运行示例即可。

## 常见问题和故障排除

> <strong>提示</strong>: 请查看 [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) 了解已知问题和解决方案。

### 严重问题 (阻塞性)

#### Foundry Local 未运行
**问题:** 示例因连接错误而失败

**解决方案:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### 常见问题 (中等)

#### Python 虚拟环境问题
**问题:** 模块导入错误

**解决方案:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Electron 构建问题
**问题:** npm install 或构建失败

**解决方案:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### 工作流问题 (轻微)

#### 翻译工作流冲突
**问题:** 翻译 PR 与你的更改冲突

**解决方案:**
- 仅编辑英文源文件
- 让自动翻译工作流处理翻译
- 如果发生冲突，请在翻译合并后将 `main` 合并到你的分支

#### 模型下载失败
**问题:** Foundry Local 无法下载模型

**解决方案:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## 其他资源

### 学习路径
- **初级路径:** 模块 01-02 (7-9 小时)
- **中级路径:** 模块 03-04 (9-11 小时)
- **高级路径:** 模块 05-07 (12-15 小时)
- **专家路径:** 模块 08 (8-10 小时)
- **实践工作坊:** Workshop 材料 (6-8 小时)

### 关键模块内容
- **Module01:** EdgeAI 基础知识和真实案例研究
- **Module02:** 小型语言模型 (SLM) 系列和架构
- **Module03:** 本地和云部署策略
- **模块04:** 使用多种框架进行模型优化 (Llama.cpp、Microsoft Olive、OpenVINO、Qualcomm QNN、Apple MLX)
- **模块05:** SLMOps - 生产运营
- **模块06:** AI 智能体与函数调用
- **模块07:** 特定平台的实现
- **模块08:** Foundry Local 工具包，包含 10 个全面的示例

### 外部依赖项
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - 本地 AI 模型运行时，提供兼容 OpenAI 的 API
  - [文档](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - 优化框架
- [Microsoft Olive](https://microsoft.github.io/Olive/) - 模型优化工具包
- [OpenVINO](https://docs.openvino.ai/) - Intel 的优化工具包

## 项目特定说明

### 模块08示例应用

此代码库包含 10 个全面的示例应用：

1. **01-REST 聊天快速入门** - 基本的 OpenAI SDK 集成
2. **02-OpenAI SDK 集成** - 高级 SDK 功能
3. **03-模型发现与基准测试** - 模型比较工具
4. **04-Chainlit RAG 应用** - 检索增强生成
5. **05-多智能体编排** - 基本的智能体协调
6. **06-模型即工具路由器** - 智能模型路由
7. **07-直接 API 客户端** - 底层 API 集成
8. **08-Windows 11 聊天应用** - 原生 Electron 桌面应用
9. **09-高级多智能体系统** - 复杂的智能体编排
10. **10-Foundry Tools 框架** - LangChain/Semantic Kernel 集成

### 研讨会示例应用

研讨会包含 6 个循序渐进的环节，并提供实践实现：

1. **环节 01** - 使用 Foundry Local 集成启动聊天
2. **环节 02** - 使用 RAGAS 构建和评估 RAG 流水线
3. **环节 03** - 对开源模型进行基准测试
4. **环节 04** - 模型比较与选择
5. **环节 05** - 多智能体编排系统
6. **环节 06** - 模型路由与流水线管理

每个示例都展示了使用 Foundry Local 进行边缘 AI 开发的不同方面。

### 性能注意事项

- SLM 针对边缘部署进行了优化 (2-16GB RAM)
- 本地推理可在 50-500 毫秒内响应
- 量化技术可将体积缩小 75%，同时保留 85% 的性能
- 借助本地模型实现实时对话功能

### 安全与隐私

- 所有处理均在本地完成 - 不会向云端发送数据
- 适用于对隐私敏感的应用 (医疗保健、金融)
- 满足数据主权要求
- Foundry Local 完全在本地硬件上运行

## 获取帮助

### 文档

- **主 README**: [README.md](README.md) - 代码库概述和学习路径
- <strong>学习指南</strong>: [STUDY_GUIDE.md](STUDY_GUIDE.md) - 学习资源和时间安排
- <strong>支持</strong>: [SUPPORT.md](SUPPORT.md) - 获取帮助的方式
- <strong>安全</strong>: [SECURITY.md](SECURITY.md) - 报告安全问题

### 社区支持

- **GitHub Issues**: [报告错误或申请功能](https://github.com/microsoft/edgeai-for-beginners/issues)
- **GitHub Discussions**: [提问并分享想法](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Foundry Local Issues**: [Foundry Local 的技术问题](https://github.com/microsoft/Foundry-Local/issues)

### 联系方式

- <strong>维护者</strong>: 请参阅 [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- <strong>安全问题</strong>: 请遵循 [SECURITY.md](SECURITY.md)
- **Microsoft 支持**: 如需企业支持，请联系 Microsoft 客户服务

### 其他资源

- **Microsoft Learn**: [AI 和机器学习学习路径](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Foundry Local 文档**: [官方文档](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- <strong>社区示例</strong>: 请查看 [GitHub Discussions](https://github.com/microsoft/edgeai-for-beginners/discussions) 以了解社区贡献

---

**这是一个专注于教授边缘 AI 开发的教育类代码库。主要的贡献方式是改进教育内容并添加/增强用于展示边缘 AI 概念的示例应用.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->