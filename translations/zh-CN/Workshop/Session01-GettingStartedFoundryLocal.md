# 第 1 节：开始使用 Foundry Local

## 摘要

学习如何安装、配置并运行你的第一个 AI 模型，使用 Microsoft Foundry Local。本次实操课程将逐步介绍本地推理，从安装到使用 Phi-4、Qwen 和 DeepSeek 等模型构建首个聊天应用。

**发布状态:** Foundry Local 是正式发布（GA）的产品，但当前 Python SDK
包在 PyPI 上被归类为 Alpha，CLI 则处于预览版。本工作坊
的示例使用当前 SDK 包；在生产环境中使用这些接口前，请查看 [软件包状态](https://pypi.org/project/foundry-local-sdk/)
以及 [CLI 生命周期](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
。

## 学习目标

完成本节后，你将能够：

- <strong>安装与配置</strong>: 正确设置 Foundry Local 并验证安装
- **掌握 CLI 操作**: 使用 Foundry Local CLI 管理和部署模型
- <strong>运行你的第一个模型</strong>: 成功部署本地 AI 模型并与之交互
- <strong>构建聊天应用</strong>: 使用 Foundry Local Python SDK 创建基础聊天应用
- **了解本地 AI**: 掌握本地推理和模型管理的基础知识

## 先决条件

### 系统要求

- **Windows**: Windows 11 (22H2 或更高版本) 或 **macOS**: macOS 11+ (支持有限)
- <strong>内存</strong>: 至少 8GB，建议 16GB 以上
- <strong>存储空间</strong>: 至少 10GB 可用空间，用于存放模型
- **Python**: 已安装 3.11 或更高版本
- <strong>管理员权限</strong>: 安装需要管理员权限

### 开发环境

- Visual Studio Code 和 Python 扩展 (建议使用)
- 命令行访问 (Windows 上使用 PowerShell，macOS 上使用终端)
- 用于克隆存储库的 Git (可选)

## 工作坊流程 (30 分钟)

### 步骤 1：安装 Foundry Local (5 分钟)

#### Windows 安装

使用 Windows 包管理器安装 Foundry Local：

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

替代方案：直接从 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### 下载 (macOS 安装)

> [!NOTE]
> 支持有限

macOS 支持目前处于预览阶段。请查阅官方文档，了解最新的可用情况。

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**如果可以使用，请通过 Homebrew 安装：:**
- macOS 用户的替代方案 (使用 Windows 11 虚拟机/Parallels) UTM
- 并按照 Windows 步骤操作 `FOUNDRY_LOCAL_ENDPOINT`

### 如果可用，可通过容器运行并进行配置 (步骤 2：验证安装)

3 分钟

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

安装完成后，重新启动终端并验证 Foundry Local 是否正常运行：

### 预期输出应显示版本信息和可用命令。 (步骤 3：设置 Python 环境)

5 分钟

**为本次工作坊创建专用的 Python 环境：:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**Windows/macOS:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Linux (步骤 4：运行你的第一个模型)

7 分钟!

#### 现在，让我们在本地运行第一个 AI 模型 (从 Phi-4 Mini 开始)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> 建议的首个模型 (此命令会在) 首次

#### 下载模型，并自动启动 Foundry Local 服务。

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### 查看正在运行的内容

尝试不同的模型

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### phi-4-mini 正常运行后，可以尝试其他模型： (步骤 5：构建你的第一个聊天应用)

10 分钟

#### 现在，让我们创建一个使用刚刚启动的模型的 Python 应用。

创建聊天脚本 `my_first_chat.py` (新建一个名为):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **的文件，或者使用提供的示例**: 相关示例
>
> - **如需了解更高级的用法，请参阅：**: `Workshop/samples/session01/chat_bootstrap.py` Python 示例
> - **- 包含流式响应和错误处理**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` Jupyter Notebook

#### - 提供带有详细说明的交互式版本

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

测试你的聊天应用

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

替代方案：直接使用提供的示例
或者查看交互式笔记本/在 VS Code 中打开工作坊/session01_chat_bootstrapnotebooks

.ipynb

- 尝试以下示例对话：
- “什么是 Microsoft Foundry Local？”
- “列出在本地运行 AI 模型的 3 个好处”

## “帮助我了解边缘 AI”

你已完成的内容! 恭喜

1. ✅ **你已成功：** 安装 Foundry Local
2. ✅ <strong>并验证其运行正常</strong> (启动你的第一个 AI 模型) qwen3-0.6b
3. ✅ <strong>在本地</strong> 测试不同的模型
4. ✅ <strong>通过命令行</strong> 构建聊天应用
5. ✅ **使其连接到你的本地 AI** 体验本地 AI 推理

## 无需依赖云服务

### 了解刚才发生了什么

- 本地 AI 推理
- AI 模型完全在你的计算机上运行
- 数据不会发送到云端/响应使用你的 CPU 在本地生成
- GPU

### 确保隐私和安全

- `foundry run` 模型管理
- <strong>下载并启动模型</strong> Foundry Local SDK 2.5.0
- 初始化管理器、可选的 Web 服务和目录模型
- 模型会缓存在本地，供日后使用
- 可以下载多个模型，但通常一次只运行一个

### 服务会自动管理模型生命周期

- **SDK 与 CLI 方法**: CLI 方法 `foundry run <model>`
- <strong>使用</strong>: 手动管理模型 `FoundryLocalManager` SDK 方法 `Configuration`初始化/并使用
- **，然后下载**: 并加载目录模型

## 建议

### 应用程序使用 SDK，测试和探索使用 CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### 常用命令参考

- **核心 CLI 命令**: 模型推荐
- **qwen3-0.6b**: 适合入门、可通过 CPU 运行的小型模型
- **phi-4-mini**: 功能更全面的大型通用模型
- **qwen2.5-0.5b**: 推理速度最快，内存占用极低
- **gpt-oss-20b**: 响应质量更高，但需要更多资源

## qwen2.5-coder-0.5b

### 针对编程和代码任务进行了优化

**故障排除:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### “找不到 Foundry 命令”

**解决方案:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### “模型加载失败”

**解决方案:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## “localhost 上的连接被拒绝”

### 解决方案

1. <strong>后续步骤</strong> 立即采取的下一步行动
2. <strong>试验</strong> 不同的模型和提示词
3. <strong>修改</strong> 你的聊天应用，尝试不同模型
4. <strong>创建</strong> 自己的提示词并测试响应

### 探索

1. **第 2 节：构建 RAG 应用**: 进阶学习路径 (第 2 节)
2. **使用 RAG 构建 AI 解决方案**: 检索增强生成
3. **第 3 节**: 比较不同的开源模型
4. **第 4 节**: 使用前沿模型

## 第 5 节 (构建多智能体 AI 系统)

环境变量

| 可选 | 如需更高级的用法，可以设置以下环境变量： | 变量 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 用途 | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | 示例 | `http://localhost:<port>/v1` |

要使用的默认模型 `.env` 覆盖终结点 URL
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

在项目目录中创建一个 `<port>` 文件： `foundry server status`.

## 将

### 替换为

- [所示的端口](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [其他资源](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [文档](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Foundry Local Python SDK 参考

- **Foundry Local 安装指南**: `Workshop/samples/session01/chat_bootstrap.py` 模型目录
- <strong>示例代码</strong>: `Workshop/notebooks/session01_chat_bootstrap.ipynb` Session01 Python 示例
- [- 包含流式传输功能的完整聊天应用](../Module08/samples/01/README.md) Session01 Notebook
- [- 交互式教程](../Module08/samples/02/README.md) Module08 Sample 01
- [- REST 聊天快速入门](../Module08/samples/03/README.md) Module08 Sample 02

### - OpenAI SDK 集成

- [Module08 Sample 03](https://github.com/microsoft/Foundry-Local/discussions)
- [- 模型发现与基准测试](https://techcommunity.microsoft.com/category/artificialintelligence)

---

<strong>社区</strong>: Foundry Local GitHub 讨论区
**Azure AI 社区**: 课程时长
**30 分钟动手实践 + 15 分钟问答**: 难度级别/初学者

## 先决条件

### Windows 11

**macOS 11+、Python 3.11+、管理员权限**: 工作坊示例场景

<strong>真实场景背景</strong>: 场景

### 某企业 IT 团队需要评估设备端 AI 推理，以便处理敏感的员工反馈，同时不将数据发送到外部服务。

你的目标

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### 证明本地 AI 模型能够在保持完整数据隐私的同时，以低于一秒的延迟提供高质量响应。

- 测试提示词
- 使用以下提示词验证你的设置：
- 成功标准
- ✅ 所有提示词均能在 2 秒内得到响应

✅ 没有数据离开本地计算机

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->