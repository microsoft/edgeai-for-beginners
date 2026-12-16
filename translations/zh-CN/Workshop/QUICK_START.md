# Workshop 快速入门指南

## 先决条件

### 1. 安装 Foundry Local

请遵循官方安装指南：
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. 安装 Python 依赖项

在 Workshop 目录中运行：

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## 运行 Workshop 示例

### 会话 01：基础聊天

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**环境变量:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### 会话 02：RAG 流水线

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**环境变量:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### 会话 02：RAG 评估 (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

<strong>注意</strong>: 需要通过以下方式安装其他依赖项 `requirements.txt`

### 会话 03：基准测试

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**环境变量:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

<strong>输出</strong>: 包含延迟、吞吐量和首个令牌指标的 JSON

### 会话 04：模型比较

```bash
cd Workshop/samples
python -m session04.model_compare
```

**环境变量:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### 会话 05：多智能体编排

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**环境变量:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### 会话 06：模型路由器

```bash
cd Workshop/samples
python -m session06.models_router
```

<strong>测试路由逻辑</strong> 并处理多个意图 (代码、摘要、分类)

### 会话 06：流水线

```bash
python -m session06.models_pipeline
```

<strong>复杂的多步骤流水线</strong> 包含规划、执行和优化

## 脚本

### 导出基准测试报告

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

<strong>输出</strong>: Markdown 表格 + JSON 指标

### Markdown CLI 模式检查

```bash
python lint_markdown_cli.py --verbose
```

<strong>用途</strong>: 检测文档中已弃用的 CLI 模式

## 测试

### 冒烟测试

```bash
cd Workshop
python -m tests.smoke
```

<strong>测试</strong>: 关键示例的基本功能

## 故障排除

### 服务未运行

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### 模块导入错误

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### 连接错误

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### 未找到模型

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## 环境变量参考

### 核心配置
| 变量 | 默认值 | 说明 |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | 不固定 | 要使用的模型别名 |
| `FOUNDRY_LOCAL_ENDPOINT` | (空) | 连接到现有的 OpenAI 兼容服务 |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | 可选的本地 SDK 服务绑定 URL |
| `SHOW_USAGE` | `0` | 显示令牌使用统计信息 |
| `RETRY_ON_FAIL` | `1` | 启用重试逻辑 |
| `RETRY_BACKOFF` | `1.0` | 初始重试延迟 (秒) |

### 特定会话配置
| 变量 | 默认值 | 说明 |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | 嵌入模型 |
| `RAG_QUESTION` | 请参阅示例 | RAG 测试问题 |
| `BENCH_MODELS` | 不固定 | 逗号分隔的模型列表 |
| `BENCH_ROUNDS` | `3` | 基准测试迭代次数 |
| `BENCH_PROMPT` | 请参阅示例 | 基准测试提示 |
| `BENCH_STREAM` | `0` | 测量首个令牌延迟 |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | 主智能体模型 |
| `AGENT_MODEL_EDITOR` | 主模型 | 编辑器智能体模型 |
| `SLM_ALIAS` | `qwen3-0.6b` | 小型语言模型 |
| `LLM_ALIAS` | `qwen2.5-7b` | 大型语言模型 |
| `COMPARE_PROMPT` | 请参阅示例 | 比较提示 |

## 推荐模型

### 开发与测试
- **qwen3-0.6b** - 适合 CPU 的小型入门选择
- **phi-4-mini** - 在质量和速度之间取得平衡
- **qwen2.5-0.5b** - 分类速度非常快
- **qwen3-1.7b** - 更大的 Qwen 3 选项

### 生产场景
- **phi-4-mini** - 通用型
- **qwen2.5-coder-0.5b** - 代码生成
- **qwen2.5-7b** - 高质量响应

## SDK 文档

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## 获取帮助

1. 检查服务状态： `foundry server status`
2. 查看日志：检查 Foundry Local 服务日志
3. 查看 SDK 文档： https://github.com/microsoft/Foundry-Local
4. 查看示例代码：所有示例都包含详细的文档字符串

## 后续步骤

1. 按顺序完成所有 Workshop 会话
2. 尝试使用不同的模型
3. 根据你的使用场景修改示例

---

<strong>最后更新</strong>: 2025-01-08  
**Workshop 版本**: 最新  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->