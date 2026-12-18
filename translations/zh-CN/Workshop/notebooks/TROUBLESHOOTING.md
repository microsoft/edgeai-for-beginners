# Workshop 笔记本 - 故障排除指南

## 目录

- [常见问题与解决方案](#common-issues-and-solutions)
- [第 04 节的特定问题](#session-04-specific-issues)
- [第 05 节的特定问题](#session-05-specific-issues)
- [第 06 节的特定问题](#session-06-specific-issues)
- [特定硬件问题](#hardware-specific-issues)
- [诊断命令](#diagnostic-commands)
- [获取帮助](#getting-help)

---

## 常见问题与解决方案

### 🔴 CUDA 内存不足

**错误消息:**
```
CUDA failure 2: out of memory
```

**根本原因:** GPU 的显存不足，无法加载模型。

**解决方案:**

#### 选项 1：使用 CPU 变体 (推荐)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 选项 2：在 GPU 上使用更小的模型
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 选项 3：清理 GPU 内存
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 选项 4：增加 GPU 内存 (如果可能)
- 关闭浏览器标签页、视频编辑器或其他 GPU 应用
- 减少 Windows 视觉效果
- 如果同时有集成显卡和独立显卡，请使用独立显卡

---

### 🔴 APIConnectionError：连接错误

**错误消息:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**根本原因:** Foundry Local 服务未运行或无法访问。

**解决方案:**

#### 步骤 1：检查服务状态
```bash
foundry server status
```

#### 步骤 2：如果服务已停止，则启动服务
```bash
foundry server start
```

#### 步骤 3：验证终结点
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 步骤 4：加载所需模型
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 步骤 5：重启笔记本内核
启动服务并加载模型后，重启笔记本内核并重新运行所有单元格。

---

### 🔴 目录中找不到模型

**错误消息:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**根本原因:** 模型尚未下载或加载到 Foundry Local 中。

**解决方案:**

#### 选项 1：下载并加载模型
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 选项 2：使用自动选择模式
更新 CATALOG，使用基础模型名称 (不带 `-cpu` 后缀):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK 将自动选择最合适的变体 (CPU、GPU 或 NPU) 以适配你的硬件。

---

### 🔴 HttpResponseError：500 - 模型加载失败

**错误消息:**
```
HttpResponseError: 500 - Failed loading model
```

**根本原因:** 模型文件已损坏或与硬件不兼容。

**解决方案:**

#### 重新下载模型
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### 使用其他变体
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError：未找到模块

**错误消息:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**根本原因:** 尚未安装 foundry-local-sdk 软件包。

**解决方案:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � 首次请求速度慢

**症状:** 首次补全需要 30 秒以上，后续请求则很快。

**根本原因:** 这是正常现象——服务会在首次请求时将模型加载到内存中。

**解决方案:**

#### 预加载模型
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### 保持服务运行
```bash
# Start service manually and leave it running
foundry server start
```

---

## 第 04 节的特定问题

### 端口配置错误

**问题:** 笔记本使用了过时或错误的终结点。

**解决方案:**

1. 检查 Foundry Local 正在使用哪个终结点：
```bash
foundry server status
# Use the URL shown in the status output.
```

2. 更新笔记本中的单元格 10：
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. 重启内核并重新运行单元格 6、8、10、12、16、20、22

---

### 模型选择错误

**问题:** 笔记本显示的是 gpt-oss-20b 或 qwen2.5-7b，而不是 qwen2.5-1.5b

**解决方案:**

1. 重启笔记本内核 (清除旧的变量状态)
2. 重新运行单元格 10 (设置模型别名)
3. 重新运行单元格 12 (显示配置)
4. **验证:** 单元格 12 应显示 `LLM Model: qwen2.5-1.5b`

---

### 诊断单元格运行失败

**问题:** 单元格 16 显示“❌ 未找到 Foundry Local 服务!"

**解决方案:**

1. 确认服务正在运行：
```bash
foundry server status
```

2. 手动测试终结点：
```bash
curl http://localhost:<port>/v1/models
```

3. 如果 curl 正常，但笔记本不行：
   - 重启笔记本内核
   - 按顺序重新运行单元格：6、8、10、12、14、16

4. 如果 curl 失败：
   - 启动服务： `foundry server start`
   - 加载模型： `foundry run phi-4-mini` 以及 `foundry run qwen2.5-1.5b`

---

### 预检失败

**问题:** 尽管诊断通过，单元格 20 仍显示连接错误

**解决方案:**

1. 检查模型是否已加载：
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. 如果缺少模型：
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. 模型加载后重新运行单元格 20

---

### 比较结果中出现 None 值

**问题:** 单元格 22 已完成，但延迟显示为 None

**解决方案:**

1. 先确认预检已通过 (单元格 20)
2. 重新运行单元格 22——模型可能需要在首次请求时预热
3. 确认两个模型都已加载： `foundry model list`

---

## 第 05 节的特定问题

### 代理使用了错误的模型

**问题:** 代理未使用预期的模型

**解决方案:**

验证配置：
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

如果模型不正确，请重启内核。

---

### 内存上下文溢出

**问题:** 代理的响应质量随时间下降

**解决方案:** 已自动处理——代理的内存中只保留最近 6 条消息。

---

## 第 06 节的特定问题

### CPU 与 GPU 模型混淆

**问题:** 使用默认配置时出现 CUDA 错误

**解决方案:** 默认配置现在使用 CPU 模型。如果看到 CUDA 错误：

1. 确认你使用的是默认 CPU 目录：
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. 重启内核并重新运行所有单元格

---

### 意图检测无法正常工作

**问题:** 提示被路由到错误的模型

**解决方案:**

测试意图检测：
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

如果需要调整模式，请更新 RULES。

---

## 特定硬件问题

### NVIDIA GPU

**检查 GPU 状态:**
```bash
nvidia-smi
```

**常见问题:**
- <strong>驱动程序过时</strong>: 更新 NVIDIA 驱动程序
- **CUDA 版本不匹配**: 重新安装 Foundry Local
- **GPU 内存碎片化**: 重启系统

### Qualcomm NPU

**检查 NPU 状态:**
```bash
foundry device info
```

**常见问题:**
- **未安装 NPU 驱动程序**: 安装 Qualcomm NPU 驱动程序
- **没有可用的 NPU 变体**: 使用 CPU 变体
- **Windows 版本过旧**: 更新到最新的 Windows 11

### 仅使用 CPU 的系统

**推荐模型:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**性能提示:**
- 使用最小的模型
- 减少 max_tokens
- 首次请求时要更有耐心

---

## 诊断命令

### 检查所有项
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### 在 Python 中
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## 获取帮助

### 1. 检查日志
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub Issues
- 搜索现有问题： https://github.com/microsoft/Foundry-Local/issues
- 创建新问题并提供：
  - 错误消息 (完整文本)
  - 的输出 `foundry server status`
  - 的输出 `foundry --version`
  - GPU/NPU 信息 (nvidia-smi 等)
  - 复现步骤

### 3. 文档
- <strong>主代码库</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 参考**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>故障排除</strong>: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## 快速修复检查清单

遇到问题时，请按顺序尝试以下操作：

- [ ] 检查服务是否正在运行： `foundry server status`
- [ ] 重启服务： `foundry server stop && foundry server start`
- [ ] 确认模型是否存在： `foundry model list | grep phi-4-mini`
- [ ] 加载所需模型： `foundry run phi-4-mini`
- [ ] 检查 GPU 内存： `nvidia-smi` (如果使用 NVIDIA)
- [ ] 使用支持 CPU 的基础别名，例如 `qwen3-0.6b`；让目录选择相应变体
- [ ] 重启笔记本内核
- [ ] 清除笔记本输出并重新运行所有单元格
- [ ] 重新安装 SDK： `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] 重启系统 (最后的手段)

---

## 预防提示

### 最佳实践

1. **始终先检查服务:**
   ```bash
   foundry server status
   ```

2. **默认使用 CPU 变体:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **运行笔记本前预加载模型:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **保持服务运行:**
   - 不要无故停止并/启动服务
   - 在不同会话之间让服务在后台运行

5. **监控资源:**
   - 运行前检查 GPU 内存
   - 关闭不必要的 GPU 应用
   - 使用任务管理器 / nvidia-smi

6. **定期更新:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**最后更新于:** 2025 年 10 月 8 日

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->