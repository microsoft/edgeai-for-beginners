# Open WebUI + Foundry Local 集成指南

本指南介绍如何将 Open WebUI 连接到 Microsoft Foundry Local，从而通过本地 AI 模型提供专业的 ChatGPT 式界面。

## 概述

Open WebUI 提供现代、易用的聊天界面，可连接到任何兼容 OpenAI 的 API。将其连接到 Foundry Local 后，您可以获得：

- <strong>专业界面</strong>: 采用现代设计的 ChatGPT 式界面
- <strong>本地隐私保护</strong>: 所有处理均在您的设备上进行
- <strong>模型切换</strong>: 轻松切换不同的本地模型
- <strong>对话历史记录</strong>: 持久保存聊天记录和上下文
- <strong>文件上传</strong>: 文档分析和文件处理功能
- <strong>自定义角色</strong>: 系统提示词和角色自定义

## 先决条件

### 所需软件

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### 加载模型

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## 快速设置 (推荐)

### 步骤 1：使用 Docker 运行 Open WebUI

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### 步骤 2：初始设置

1. <strong>打开浏览器</strong>: 访问 `http://localhost:3000`
2. <strong>创建账户</strong>: 设置管理员用户 (第一个用户将成为管理员)
3. <strong>验证连接</strong>: 模型应会自动显示在下拉菜单中

### 步骤 3：测试连接

1. 从下拉菜单中选择您的模型 (例如，“qwen3-0.6b”)
2. 输入测试消息：“你好! 你能介绍一下自己吗？”
3. 您应该会看到本地模型的流式响应

## 高级配置

### 环境变量

| 变量 | 用途 | 默认值 | 示例 |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local 端点 | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API 密钥 (必需，但在本地不会使用) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | 会话加密密钥 | 自动生成 | `your-secret-key` |
| `ENABLE_SIGNUP` | 允许新用户注册 | `True` | `False` |

### 手动配置 (替代方法)

如果环境变量不起作用，请手动配置：

1. <strong>打开设置</strong>: 点击“设置” (齿轮图标)
2. **导航到“连接”**: 设置 → 连接 → OpenAI
3. **设置 API 详细信息**:
   - API 基础 URL： `http://host.docker.internal:<port>/v1`
   - API 密钥： `foundry-local-key` (任意值均可)
4. <strong>保存并测试</strong>: 点击“保存”，然后使用模型进行测试

### 持久化数据存储

要持久保存对话和设置：

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 故障排除

### 连接问题

<strong>问题</strong>: "连接被拒绝”或模型未加载

<strong>解决方案</strong>:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### 模型未显示

<strong>问题</strong>: Open WebUI 的下拉菜单中没有模型

<strong>调试步骤</strong>:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

<strong>修复方法</strong>: 确保模型已正确加载：
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker 网络问题

<strong>问题</strong>: `host.docker.internal` 无法解析

**Windows 解决方案**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

<strong>替代方法</strong>: 查找您计算机的 IP：
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### 性能问题

<strong>响应缓慢</strong>:
1. 检查模型是否正在使用 GPU 加速： `foundry model ls`
2. 确认系统资源充足 (RAM/GPU 显存)
3. 测试时可以考虑使用较小的模型

<strong>内存问题</strong>:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## 使用指南

### 基本聊天

1. <strong>选择模型</strong>: 从下拉菜单中选择 (显示 Foundry Local 模型)
2. <strong>输入消息</strong>: 使用底部的文本输入框
3. <strong>发送</strong>: 按 Enter 或点击“发送”按钮
4. <strong>查看响应</strong>: 实时查看流式响应

### 高级功能

<strong>上传文件</strong>:
1. 点击回形针图标
2. 上传文档 (PDF、TXT 等)
3. 针对内容提问
4. 模型将分析文档并根据文档内容作出响应

<strong>自定义系统提示词</strong>:
1. 设置 → 个性化
2. 设置自定义系统提示词
3. 创建一致的 AI 个性/和行为

<strong>对话管理</strong>:
- <strong>新建聊天</strong>: 点击“+”开始新的对话
- <strong>聊天历史记录</strong>: 从侧边栏访问之前的对话
- <strong>导出</strong>: 将聊天记录下载为文本/JSON

<strong>模型比较</strong>:
1. 在多个浏览器标签页中打开同一个 Open WebUI
2. 在每个标签页中选择不同的模型
3. 比较模型对相同提示词的响应

### 集成模式

<strong>开发工作流</strong>:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## 生产环境部署

### 安全设置

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### 多用户设置

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### 监控和日志记录

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## 清理

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## 后续步骤

### 增强构想

1. <strong>自定义模型</strong>: 将您自己的微调模型添加到 Foundry Local
2. **API 集成**: 通过 Open WebUI 函数连接外部 API
3. <strong>文档处理</strong>: 设置高级 RAG 流水线
4. <strong>多模态</strong>: 配置视觉模型以进行图像分析

### 扩展注意事项

- <strong>负载均衡</strong>: 在反向代理后部署多个 Foundry Local 实例
- <strong>模型路由</strong>: 为不同使用场景配置不同模型
- <strong>资源管理</strong>: 针对并发用户优化 GPU 显存
- <strong>备份策略</strong>: 定期备份对话数据和配置

## 参考资料

- [Open WebUI 文档](https://docs.openwebui.com/)
- [Open WebUI GitHub 仓库](https://github.com/open-webui/open-webui)
- [Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker 安装指南](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->