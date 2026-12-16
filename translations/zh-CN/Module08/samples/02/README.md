# 样例 02：OpenAI SDK 集成

演示如何与 OpenAI Python SDK 进行高级集成，同时支持 Microsoft Foundry Local 和 Azure OpenAI，并提供流式响应和完善的错误处理。

## 概述

此示例展示了：
- 在 Foundry Local 和 Azure OpenAI 之间无缝切换
- 通过流式聊天补全提升用户体验
- 正确使用 FoundryLocalManager SDK
- 稳健的错误处理和回退机制
- 可用于生产环境的代码模式

Azure 云端路径使用正式发布版 Microsoft Foundry Models v1 API。将
资源终结点设置为不带路径；示例会追加 `/openai/v1/` ，且不会
要求提供 `api-version` 设置。

## 先决条件

- **Foundry Local**: 已安装 (SDK 会加载所选模型，并可启动可选的 HTTP 服务)
- **Python**: 3.11–3.13，并安装共享的 Module08 requirements 和 OpenAI SDK
- **Azure OpenAI**: 有效的终结点和 API 密钥 (用于云端推理)

## 安装

1. **设置 Python 环境:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **安装依赖项:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **选择本地模型 (可选):** 将 `MODEL` 设置为目录别名；默认值为 `qwen3-0.6b`.

流式示例会在模型未返回可见文本或达到其
输出上限时发出警告。HTTP 成功响应并不总是意味着回答已完成。
使用默认的 Foundry Local Qwen3 模型时，快速入门会添加文档中所述的
`/no_think` 开关，并使用至少 512 个输出 token，为简短演示留出足够空间
以显示可见文本。其他提供程序和模型别名保留其现有设置。

## 使用场景

### Foundry Local (默认)

**选项 1：使用 FoundryLocalManager (推荐)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## 代码架构

### 客户端工厂模式

此示例使用工厂模式来创建合适的客户端：

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### 流式响应

此示例演示如何使用流式传输实时生成响应：

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 环境变量

### Foundry Local 配置

| 变量 | 说明 | 默认值 | 必需 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 别名或 Azure 部署名称 | `qwen3-0.6b` | 否 |

### Azure OpenAI 配置

| 变量 | 说明 | 默认值 | 必需 |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 资源终结点 | - | 是 |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 密钥 | - | 是 |
| `MODEL` | Azure 部署名称 | `your-deployment-name` | 是 |

## 高级功能

### 自动服务发现

此示例会根据环境变量自动检测合适的服务：

1. **Azure 模式**: 如果设置了 `AZURE_OPENAI_ENDPOINT` 和 `AZURE_OPENAI_API_KEY` ，则
2. **Foundry Local**: 当未配置 Azure 凭据时默认使用

### 错误处理

- 提供清晰的错误消息以便排查问题
- 提供清晰的错误消息以便排查问题
- 妥善处理网络问题导致的异常
- 验证必需的环境变量

## 性能注意事项

### 本地与云端的权衡

**Foundry Local 的优势:**
- ✅ 无 API 费用
- ✅ 数据隐私 (数据不会离开设备)
- ✅ 支持的模型延迟较低
- ✅ 可离线运行

**Azure OpenAI 的优势:**
- ✅ 可使用最新的大型模型
- ✅ 更高的吞吐量
- ✅ 无需本地计算资源
- ✅ 企业级 SLA

## 故障排除

### 常见问题

1. **SDK 导入错误:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure 身份验证错误:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **模型不可用:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### 运行状况检查

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## 后续步骤

- **样例 03**: 模型发现与基准测试
- **样例 04**: 构建 Chainlit RAG 应用
- **样例 05**: 多智能体编排
- **样例 06**: 模型即工具路由

## 参考资料

- [Azure OpenAI 文档](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API 生命周期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK 参考](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK 文档](https://github.com/openai/openai-python)
- [流式补全指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->