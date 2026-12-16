# Workshop Notebooks - 快速入门指南

## 目录

- [先决条件](#prerequisites)
- [初始设置](#initial-setup)
- [第 04 讲：模型比较](#session-04-model-comparison)
- [第 05 讲：多智能体协调器](#session-05-multi-agent-orchestrator)
- [第 06 讲：基于意图的模型路由](#session-06-intent-based-model-routing)
- [环境变量](#environment-variables)
- [常用命令](#common-commands)

---

## 先决条件

### 1. 安装 Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**验证安装:**
```bash
foundry --version
```

### 2. 安装 Python 依赖项

```bash
cd Workshop
pip install -r requirements.txt
```

或逐个安装：
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## 初始设置

### 启动 Foundry Local 服务

**运行任何笔记本之前的必需步骤:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

预期输出：
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### 下载并加载模型

笔记本默认使用以下模型：

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### 验证设置

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 第 04 讲：模型比较

### 目的
比较小型语言模型 (SLM) 与大型语言模型 (LLM).

### 快速设置

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### 运行笔记本

1. <strong>打开</strong> `session04_model_compare.ipynb` 在 VS Code 或 Jupyter 中
2. <strong>重启内核</strong> (内核 → 重启内核)
3. <strong>运行所有单元格</strong> 按顺序

### 关键配置

**默认模型:**
- **SLM:** `phi-4-mini` (~4GB RAM，速度更快)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM，针对内存进行了优化)

**环境变量 (可选):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### 预期输出

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### 自定义

**使用不同的模型:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**自定义提示:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### 验证清单

- [ ] 单元格 12 显示正确的模型 (phi-4-mini、qwen2.5-1.5b)
- [ ] 单元格 12 显示正确的端点 (端口 <port>)
- [ ] 单元格 16 的诊断通过 (✅ 服务正在运行)
- [ ] 单元格 20 的运行前检查通过 (两个模型均正常)
- [ ] 单元格 22 的比较完成并显示延迟值
- [ ] 单元格 24 的验证显示 🎉 全部检查均已通过!

### 所需时间
- **首次运行:** 5-10 分钟 (包括模型下载时间)
- **后续运行:** 1-2 分钟

---

## 第 05 讲：多智能体协调器

### 目的
演示如何使用 Foundry Local SDK 实现多智能体协作——多个智能体协同工作，生成经过优化的输出。

### 快速设置

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### 运行笔记本

1. <strong>打开</strong> `session05_agents_orchestrator.ipynb`
2. <strong>重启内核</strong>
3. <strong>运行所有单元格</strong> 按顺序

### 关键配置

**默认设置 (两个智能体使用相同模型):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**高级设置 (使用不同模型):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### 架构

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### 预期输出

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### 扩展

**添加更多智能体:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**批量测试:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### 所需时间
- **首次运行:** 3-5 分钟
- **后续运行:** 每个问题 1-2 分钟

---

## 第 06 讲：基于意图的模型路由

### 目的
根据检测到的意图，将提示智能地路由到专用模型。

### 快速设置

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**注意:** 第 06 讲默认使用 CPU 模型，以实现最大兼容性。

### 运行笔记本

1. <strong>打开</strong> `session06_models_router.ipynb`
2. <strong>重启内核</strong>
3. <strong>运行所有单元格</strong> 按顺序

### 关键配置

**默认模型目录 (CPU 模型):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**替代方案 (GPU 模型):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### 意图检测

路由器使用正则表达式模式检测意图：

| 意图 | 模式示例 | 路由至 |
|--------|-----------------|-----------|
| `code` | “refactor”、“implement function” | phi-3.5-mini |
| `classification` | “categorize”、“classify this” | qwen2.5-0.5b |
| `summarize` | “summarize”、“tl;dr” | qwen3-0.6b |
| `general` | 其他所有内容 | qwen3-0.6b |

### 预期输出

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### 自定义

**添加自定义意图:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**启用令牌跟踪:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### 切换到 GPU 模型

如果你的显存至少为 8GB：

1. 在 **单元格 #6**, 注释掉 CPU 模型目录
2. 取消注释 GPU 模型目录
3. 加载 GPU 模型：
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. 重启内核并重新运行笔记本

### 所需时间
- **首次运行:** 5-10 分钟 (模型加载)
- **后续运行:** 每次测试 30-60 秒

---

## 环境变量

### 全局配置

在启动 Jupyter 前设置/VS Code：

**Windows (命令提示符):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### 笔记本内配置

在任何笔记本的开头设置：

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## 常用命令

### 服务管理

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### 模型管理

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### 测试端点

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### 诊断命令

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## 最佳实践

### 开始运行任何笔记本之前

1. **检查服务是否正在运行:**
   ```bash
   foundry server status
   ```

2. **确认模型已加载:**
   ```bash
   foundry model list
   ```

3. <strong>重启笔记本内核</strong> 重新运行时

4. <strong>清除所有输出</strong> 以便从头开始运行

### 资源管理

1. **默认使用 CPU 模型** 以确保兼容性
2. **切换到 GPU 模型** 仅当显存至少为 8GB 时
3. **关闭其他 GPU 应用程序** 运行之前
4. <strong>保持服务运行</strong> 以供不同笔记本会话使用
5. <strong>监控资源使用情况</strong> 使用任务管理器 / nvidia-smi

### 故障排除

1. <strong>始终先检查服务</strong> 再调试代码
2. <strong>重启内核</strong> 如果看到过时的配置
3. <strong>重新运行诊断单元格</strong> 每次更改后
4. <strong>检查模型名称</strong> 确认与已加载的模型一致
5. <strong>确认端点端口</strong> 与服务状态一致

---

## 快速参考：模型别名

### 常用模型

| 别名 | 大小 | 最适合用途 | RAM/VRAM | 变体 |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | 常规聊天、摘要 | 4-6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | 代码生成、重构 | 3-5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | 常规任务、高效处理 | 3-4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | 速度快、资源占用低 | 2-3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | 分类、资源占用极低 | 1-2GB | `-cpu`, `-cuda-gpu` |

### 变体命名

- <strong>基础名称</strong> (例如， `phi-4-mini`)：自动为你的硬件选择最佳变体
- **`-cpu`**: 针对 CPU 优化，适用于各种环境
- **`-cuda-gpu`**: 针对 NVIDIA GPU 优化，需要至少 8GB VRAM
- **`-npu`**: 针对 Qualcomm NPU 优化，需要 NPU 驱动程序

**建议:** 使用基础名称 (不带后缀) 并让 Foundry Local 自动选择最佳变体。

---

## 成功标志

看到以下内容即表示已准备就绪：

✅ `foundry server status` 显示“running”
✅ `foundry model list` 显示所需模型
✅ 服务可通过正确的端点访问
✅ 健康检查返回 200 OK
✅ 笔记本诊断单元格通过
✅ 输出中没有连接错误

---

## 获取帮助

### 文档
- <strong>主代码库</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 参考**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>故障排除</strong>: 请参阅 `troubleshooting.md` 此目录中的内容

### GitHub 问题
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**最后更新:** 2025 年 10 月 8 日
**版本:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->