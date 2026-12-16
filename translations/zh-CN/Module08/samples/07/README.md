# Foundry Local 作为 API 的示例

此示例使用 Foundry Local v2 Python SDK 加载目录中的模型并启动可选的 HTTP 服务，然后演示直接 HTTP 集成模式。

## 概述

此示例基于 Microsoft 的官方 Foundry Local 模式，提供以下功能：
- 使用 FoundryLocalManager 直接集成 REST API
- 自定义 HTTP 客户端实现
- 模型管理和运行状况监控
- 流式和非流式响应处理
- 可用于生产环境的错误处理和重试逻辑

## 先决条件

1. **安装 Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python 依赖项**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   请使用 Python 3.11–3.13，并安装共享的 Module08 requirements。

## 架构

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 主要功能

### 1. **直接 HTTP 集成**
- 纯 REST API 调用，无需依赖 SDK
- 自定义身份验证和标头
- 全面控制请求/响应处理

### 2. <strong>模型管理</strong>
- 动态加载和卸载模型
- 运行状况监控和状态检查
- 性能指标收集

### 3. <strong>生产环境模式</strong>
- 采用指数退避的重试机制
- 用于容错的熔断器
- 全面的日志记录和监控

### 4. <strong>灵活的响应处理</strong>
- 适用于实时应用的流式响应
- 适用于高吞吐量场景的批处理
- 自定义响应解析和验证

## 使用示例

### 基本 API 集成
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### 流式集成
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### 运行状况监控
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## 文件结构

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Local 集成

此示例遵循 Foundry Local v2.5.0 Python SDK 模式：

1. **SDK 集成**: 初始化 `Configuration` 并使用 `FoundryLocalManager` 单例
2. **REST 终结点**: 直接调用 `/v1/chat/completions` 以及其他终结点
3. <strong>身份验证</strong>: 使用本地服务 API 密钥值 `none`
4. <strong>模型管理</strong>: 通过模型句柄查找目录、下载、加载和卸载模型
5. <strong>错误处理</strong>: Microsoft 推荐的错误代码和响应

## 入门

1. <strong>安装依赖项</strong>
   ```bash
   pip install -r requirements.txt
   ```

2. <strong>运行基本示例</strong>
   ```bash
   python examples/basic_usage.py
   ```

3. <strong>试用流式处理</strong>
   ```bash
   python examples/streaming.py
   ```

4. <strong>生产环境设置</strong>
   ```bash
   python examples/production.py
   ```

## 配置

用于自定义的环境变量：
- `FOUNDRY_MODEL`：要使用的默认模型 (默认值："qwen3-0.6b")
- `FOUNDRY_TIMEOUT`：请求超时时间（秒） (默认值：30)
- `FOUNDRY_RETRIES`：重试次数 (默认值：3)
- `FOUNDRY_LOG_LEVEL`：日志级别 (默认值："INFO")

## 最佳实践

1. <strong>连接管理</strong>: 重复使用 HTTP 连接以提升性能
2. <strong>错误处理</strong>: 实现采用指数退避的适当重试逻辑
3. <strong>资源监控</strong>: 跟踪模型内存使用情况和性能
4. <strong>安全性</strong>: 即使是本地服务，也要使用适当的身份验证
5. <strong>测试</strong>: 同时包含单元测试和集成测试

## 故障排除

### 常见问题

<strong>服务无响应</strong>
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

<strong>模型加载问题</strong>
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

<strong>连接错误</strong>
- 检查所选模型别名是否存在于 SDK 目录中
- 检查防火墙设置
- 确保身份验证标头正确

## 性能优化

1. <strong>连接池</strong>: 对多个请求使用会话对象
2. <strong>异步操作</strong>: 利用 asyncio 发起并发请求
3. <strong>缓存</strong>: 在适当情况下缓存模型响应
4. <strong>监控</strong>: 跟踪响应时间并调整超时时间

## 学习成果

完成此示例后，您将了解：
- 与 Foundry Local 直接集成 REST API
- 自定义 HTTP 客户端实现模式
- 可用于生产环境的错误处理和监控
- Microsoft Foundry Local 服务架构
- 本地 AI 服务的性能优化技术

## 后续步骤

- 探索示例 08：Windows 11 聊天应用
- 试用示例 09：多智能体编排
- 学习示例 10：将 Foundry Local 集成为工具

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->