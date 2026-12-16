# 示例 01：通过 OpenAI SDK 快速聊天

一个简单的聊天示例，演示如何将 OpenAI SDK 与 Microsoft Foundry Local 配合使用，以进行本地 AI 推理。

## 概述

此示例展示如何：
- 将 OpenAI Python SDK 与 Foundry Local 配合使用
- 同时处理 Azure OpenAI 和本地 Foundry 配置
- 实现适当的错误处理和回退策略
- 使用 FoundryLocalManager 管理服务

## 先决条件

- **Foundry Local**: 已安装且可通过 PATH 使用
- **Python**: 3.11–3.13 (共享的 Module08 requirements)
- <strong>模型</strong>: Foundry Local 中可用的模型别名 (默认值： `qwen3-0.6b`)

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

3. **选择模型 (可选):** 设置 `MODEL` 为 Foundry Local 目录中的别名。SDK 会下载并加载该模型。

## 用法

### Foundry Local (默认)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

云端路径使用正式发布的 Microsoft Foundry Models v1 API，地址为
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`；无需设置带日期的 API 版本。

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## 代码功能

### FoundryLocalManager 集成

此示例使用官方 Foundry Local SDK 来妥善管理服务：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### 错误处理

此示例会报告模型加载和请求错误。配置好 Azure OpenAI 的终结点和密钥后，仍可使用 Azure OpenAI。

## 环境变量

| 变量 | 说明 | 默认值 | 必需 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 别名或 Azure 部署名称 | `qwen3-0.6b` | 否 |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 资源终结点，不包含 `/openai/v1/` | - | 适用于 Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 密钥 | - | 适用于 Azure |

## 故障排除

### 常见问题

1. **SDK 导入错误:** 安装固定版本的 Module08 requirements。

2. **连接被拒绝:**
   - 确认所选目录别名可用，并且已安装本地运行时。

3. **未找到模型:**
   - 列出可用模型： `foundry model ls`
   - 检查别名，使用 `manager.catalog.list_models()` 然后重试下载。

### 验证

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## 参考资料

- [Foundry Local 文档](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI 兼容 API 参考](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->