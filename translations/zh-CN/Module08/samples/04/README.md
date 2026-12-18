# 示例 04：使用 Chainlit 构建生产级聊天应用

本示例全面展示了使用 Microsoft Foundry Local 构建生产就绪型聊天应用的多种方法，涵盖现代 Web 界面、流式响应和前沿浏览器技术。

## 包含内容

- **🚀 Chainlit 聊天应用** (`app.py`)：支持流式响应的生产就绪型聊天应用
- **🌐 WebGPU 演示** (`webgpu-demo/`)：借助硬件加速在浏览器中运行 AI 推理
- **🎨 Open WebUI 集成** (`open-webui-guide.md`)：类似 ChatGPT 的专业界面
- **📚 教育笔记本** (`chainlit_app.ipynb`)：交互式学习材料

## 快速开始

### 1. Chainlit 聊天应用

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

打开地址： `http://localhost:8080`

### 2. WebGPU 浏览器演示

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

打开地址： `http://localhost:5173`

### 3. Open WebUI 设置

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

打开地址： `http://localhost:3000`

## 架构模式

### 本地与云端决策矩阵

| 场景 | 建议 | 原因 |
|----------|----------------|--------|
| <strong>隐私敏感数据</strong> | 🏠 本地 (Foundry) | 数据绝不会离开设备 |
| <strong>复杂推理</strong> | ☁️ 云端 (Azure OpenAI) | 可使用更大型的模型 |
| <strong>实时聊天</strong> | 🏠 本地 (Foundry) | 延迟更低，响应更快 |
| <strong>文档分析</strong> | 🔄 混合 | 本地提取，云端分析 |
| <strong>代码生成</strong> | 🏠 本地 (Foundry) | 隐私保护 + 专用模型 |
| <strong>研究任务</strong> | ☁️ 云端 (Azure OpenAI) | 需要广泛的知识库 |

### 技术对比

| 技术 | 使用场景 | 优点 | 缺点 |
|------------|----------|------|------|
| **Chainlit** | Python 开发者、快速原型开发 | 易于设置，支持流式响应 | 仅支持 Python |
| **WebGPU** | 最高隐私保护、离线场景 | 浏览器原生运行，无需服务器 | 模型规模受限 |
| **Open WebUI** | 生产部署、团队协作 | 专业界面、用户管理 | 需要 Docker |

## 先决条件

- **Foundry Local**: 已安装并正在运行 ([下载](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 至 3.13，并使用虚拟环境
- **Chainlit**: 2.12.0，安装自 `Module08/requirements.txt`
- <strong>模型</strong>: 兼容的本地模型，例如 `qwen3-0.6b`
- <strong>浏览器</strong>: Chrome/支持 WebGPU 的 Edge，适用于演示
- **Docker**: 用于 Open WebUI (可选)

## 安装与设置

### 1. 设置 Python 环境

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. 设置 Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## 示例应用

### Chainlit 聊天应用

**功能:**
- 🚀 <strong>实时流式响应</strong>: 令牌生成后会立即显示
- 🛡️ <strong>稳健的错误处理</strong>: 优雅降级与恢复
- 🎨 <strong>现代化界面</strong>: 开箱即用的专业聊天界面
- 🔧 <strong>灵活配置</strong>: 环境变量和自动检测
- 📱 <strong>响应式设计</strong>: 可在桌面设备和移动设备上使用

**快速开始:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU 浏览器演示

**功能:**
- 🌐 **浏览器原生 AI**: 无需服务器，完全在浏览器中运行
- ⚡ **WebGPU 加速**: 可用时启用硬件加速
- 🔒 <strong>最高隐私保护</strong>: 数据绝不会离开你的设备
- 🎯 <strong>零安装</strong>: 可在任何兼容的浏览器中使用
- 🔄 <strong>优雅回退</strong>: WebGPU 不可用时回退到 CPU

**运行:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI 集成

**功能:**
- 🎨 **类似 ChatGPT 的界面**: 专业、熟悉的界面
- 👥 <strong>多用户支持</strong>: 用户帐户和对话历史记录
- 📁 <strong>文件处理</strong>: 上传和分析文档
- 🔄 <strong>模型切换</strong>: 轻松切换不同模型
- 🐳 **Docker 部署**: 生产就绪的容器化设置

**快速设置:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 配置参考

### 环境变量

| 变量 | 说明 | 默认值 | 示例 |
|----------|-------------|---------|----------|
| `MODEL` | 要使用的模型别名 | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local 端点 | 自动检测 | `http://localhost:<port>` |
| `API_KEY` | API 密钥 (本地使用时可选) | `""` | `your-api-key` |

## 故障排除

### 常见问题

**Chainlit 应用:**

1. **服务不可用:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **端口冲突:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python 环境问题:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU 演示:**

1. **不支持 WebGPU:**
   - 请更新到 Chrome/Edge 113+
   - 启用 WebGPU： `chrome://flags/#enable-unsafe-webgpu`
   - 检查 GPU 状态： `chrome://gpu`
   - 演示将自动回退到 CPU

2. **模型加载错误:**
   - 确保网络连接正常，以便下载模型
   - 检查浏览器控制台中是否存在 CORS 错误
   - 确认通过 HTTP 提供服务 (而不是 file://)

**Open WebUI:**

1. **连接被拒绝:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **未显示模型:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### 验证清单

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## 高级用法

### 性能优化

**Chainlit:**
- 使用流式响应提升用户感知的性能
- 实现连接池以支持高并发
- 缓存模型响应，以处理重复查询
- 对话历史较长时监控内存使用情况

**WebGPU:**
- 使用 WebGPU 获得最高隐私保护和速度
- 对模型进行量化以缩小模型规模
- 使用 Web Workers 在后台处理
- 在浏览器存储中缓存已编译的模型

**Open WebUI:**
- 使用持久卷保存对话历史记录
- 为 Docker 容器配置资源限制
- 为用户数据制定备份策略
- 设置反向代理以终止 SSL

### 集成模式

**混合本地/云端:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**多模态管道:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## 生产部署

### 安全注意事项

- **API 密钥**: 使用环境变量，切勿硬编码
- <strong>网络</strong>: 在生产环境中使用 HTTPS；团队访问时可考虑使用 VPN
- <strong>访问控制</strong>: 为 Open WebUI 实施身份验证
- <strong>数据隐私</strong>: 审查哪些数据保留在本地，哪些数据会发送到云端
- <strong>更新</strong>: 及时更新 Foundry Local 和容器

### 监控与维护

- <strong>运行状况检查</strong>: 实施端点监控
- <strong>日志记录</strong>: 集中管理所有组件的日志
- <strong>指标</strong>: 跟踪响应时间、错误率和资源使用情况
- <strong>备份</strong>: 定期备份对话数据和配置

## 参考资料与资源

### 文档
- [Chainlit 文档](https://docs.chainlit.io/) - 完整的框架指南
- [Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft 官方文档
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU 集成
- [Open WebUI 文档](https://docs.openwebui.com/) - 高级配置

### 示例文件
- [`app.py`](../../../../../Module08/samples/04/app.py) - 生产级 Chainlit 应用
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - 教育笔记本
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - 基于浏览器的 AI 推理
- [`open-webui-guide.md`](./open-webui-guide.md) - 完整的 Open WebUI 设置

### 相关示例
- [第 4 节文档](../../04.CuttingEdgeModels.md) - 完整的课程指南
- [Foundry Local 示例](https://github.com/microsoft/foundry-local/tree/main/samples) - 官方示例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->