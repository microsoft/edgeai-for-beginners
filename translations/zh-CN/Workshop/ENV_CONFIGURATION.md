# 环境配置指南

## 概述

Workshop 示例使用环境变量进行配置，这些变量集中在 `.env` 位于存储库根目录的文件中。这样无需修改代码即可轻松自定义。

## 快速入门

### 1. 验证先决条件

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. 配置环境

该 `.env` 文件已使用合理的默认值完成配置。大多数用户无需更改任何内容。

<strong>可选</strong>: 查看并自定义设置：
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. 应用配置

**对于 Python 脚本:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**对于笔记本:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## 环境变量参考

### 核心配置

| 变量 | 默认值 | 说明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | 示例的默认模型 |
| `FOUNDRY_LOCAL_ENDPOINT` | (空) | 连接到现有的 OpenAI 兼容服务 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 可选的本地 SDK Web 服务绑定 URL |
| `PYTHONPATH` | Workshop 路径 | Python 模块搜索路径 |

**设置时机 FOUNDRY_LOCAL_ENDPOINT:**
- 远程 Foundry Local 实例
- 对于非环回主机，请使用 HTTPS；仅 localhost 或环回 IP 地址接受 HTTP。

**示例:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### 特定会话变量

#### 会话 02：RAG 管道
| 变量 | 默认值 | 用途 |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 嵌入模型 |
| `RAG_QUESTION` | 已预配置 | 测试问题 |

#### 会话 03：基准测试
| 变量 | 默认值 | 用途 |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | 要进行基准测试的模型 |
| `BENCH_ROUNDS` | `3` | 每个模型的迭代次数 |
| `BENCH_PROMPT` | 已预配置 | 测试提示 |
| `BENCH_STREAM` | `0` | 测量首个令牌延迟 |

#### 会话 04：模型比较
| 变量 | 默认值 | 用途 |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | 小型语言模型 |
| `LLM_ALIAS` | `qwen2.5-7b` | 大型语言模型 |
| `COMPARE_PROMPT` | 已预配置 | 比较提示 |
| `COMPARE_RETRIES` | `2` | 重试次数 |

#### 会话 05：多智能体编排
| 变量 | 默认值 | 用途 |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 研究员智能体模型 |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | 编辑智能体模型 |
| `AGENT_QUESTION` | 已预配置 | 测试问题 |

### 可靠性配置

| 变量 | 默认值 | 用途 |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | 打印令牌用量 |
| `RETRY_ON_FAIL` | `1` | 启用重试逻辑 |
| `RETRY_BACKOFF` | `1.0` | 重试延迟 (秒) |

## 常见配置

### 开发环境设置 (快速迭代)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### 生产环境设置 (注重质量)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### 基准测试设置
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### 多智能体专业化
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### 远程开发
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## 推荐模型

### 按使用场景

**通用:**
- `phi-4-mini` - 质量与速度均衡

**快速响应:**
- `qwen2.5-0.5b` - 速度极快，适用于分类
- `phi-4-mini` - 速度快且质量良好

**高质量:**
- `qwen2.5-7b` - 质量最佳，但资源占用较高
- `phi-4-mini` - 质量良好，资源占用较低

**代码生成:**
- `qwen2.5-coder-0.5b` - 专为代码任务优化
- `phi-4-mini` - 通用代码生成

### 按可用资源

**低资源 (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**中等资源 (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**高资源 (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## 高级配置

### 自定义端点

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### 温度与采样 (在代码中覆盖)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Azure OpenAI 混合设置

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Azure 云示例使用正式发布的 Foundry Models v1 API，位于
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`；无需设置带日期的 `api-version` 设置。
请参阅 [v1 API 生命周期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## 故障排除

### 未加载环境变量

**症状:**
- 脚本使用了错误的模型
- 连接错误
- 变量未被识别

**解决方案:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### 服务连接问题

**症状:**
- 出现“连接被拒绝”错误
- “服务不可用”
- 超时错误

**解决方案:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 找不到模型

**症状:**
- 出现“找不到模型”错误
- “无法识别别名”

**解决方案:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### 导入错误

**症状:**
- 出现“找不到模块”错误

**解决方案:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## 测试配置

### 验证环境加载情况

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### 测试 Foundry Local 连接

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## 安全最佳实践

### 1. 切勿提交机密信息

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. 使用单独的 .env 文件

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. 轮换 API 密钥

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. 使用特定于环境的配置

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## SDK 文档

- <strong>主存储库</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **API 文档**: 请查看 SDK 存储库以获取最新信息

## 其他资源

- `QUICK_START.md` - 入门指南
- `Workshop/samples/*/README.md` - 特定示例指南

---

<strong>最后更新</strong>: 2025-01-08  
<strong>版本</strong>: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->