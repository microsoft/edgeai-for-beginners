# Workshop 示例 - 快速参考卡

<strong>最后更新</strong>: 2025年10月8日

---

## 🚀 快速开始

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 示例概览

| 会话 | 示例 | 用途 | 耗时 |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | 基础聊天 + 流式传输 | ~30秒 |
| 02 | `rag_pipeline.py` | 使用嵌入的 RAG | ~45秒 |
| 02 | `rag_eval_ragas.py` | RAG 评估 | ~60秒 |
| 03 | `benchmark_oss_models.py` | 模型基准测试 | ~2分钟 |
| 04 | `model_compare.py` | SLM 与 LLM | ~45秒 |
| 05 | `agents_orchestrator.py` | 多智能体系统 | ~60秒 |
| 06 | `models_router.py` | 意图路由 | ~45秒 |
| 06 | `models_pipeline.py` | 多步流水线 | ~60秒 |

---

## 🛠️ 环境变量

### 必需项
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### 特定会话
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ 验证与测试

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 故障排除

### 连接错误
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### 导入错误
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### 未找到模型
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### 性能缓慢
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 常见模式

### 基础聊天
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### 获取客户端
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### 错误处理
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### 流式传输
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 模型选择

| 模型 | 大小 | 适用场景 | 速度 |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | 快速分类 | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | 快速代码生成 | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | 创意写作 | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | 代码、重构 | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | 通用、摘要 | ⚡⚡⚡ |
| `phi-4-mini` | 4B | 通用、摘要 | ⚡⚡ |
| `qwen2.5-7b` | 7B | 复杂推理 | ⚡ |

---

## 🔗 资源

- **SDK 文档**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- <strong>快速参考</strong>: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 提示

1. <strong>缓存客户端</strong>: `workshop_utils` 会为你缓存
2. <strong>使用较小的模型</strong>: 从 `qwen3-0.6b` 开始测试
3. <strong>启用用量统计</strong>: 设置 `SHOW_USAGE=1` 以跟踪令牌用量
4. <strong>批处理</strong>: 按顺序处理多个提示
5. **降低 max_tokens**: 可降低延迟，快速返回响应

---

## 🎯 示例工作流

### 测试所有内容
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### 对模型进行基准测试
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG 流水线
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### 多智能体系统
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

<strong>快速帮助</strong>: 运行任意示例时使用 `--help` 来自 `samples` 目录中的内容，或查看文档字符串：
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**所有示例均已于2025年10月更新，采用 Foundry Local SDK 最佳实践** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->