# Windows 和 Mac 上的 Foundry Local

本指南将帮助你在 Windows 和 Mac 上安装、运行并集成 Microsoft Foundry Local。所有步骤和命令均已根据 Microsoft Learn 文档验证。

- 开始使用： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 架构： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 参考： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 集成 SDK： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 编译 HF 模型 (自带模型): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI：本地与云端： https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) 安装 / 在 Windows 上升级

- 安装：
```cmd
winget install Microsoft.FoundryLocal
```
- 升级：
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- 版本检查：
```cmd
foundry --version
```
     
**安装 / Mac**

**macOS**: 
打开终端并运行以下命令：
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI 基础知识 (三种类别)

- 模型：
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- 服务：
```cmd
foundry server --help
foundry server status
foundry status
```
- 缓存：
```cmd
foundry cache --help
foundry cache list
```

注意：
- 该服务提供与 OpenAI 兼容的 REST API。端口是动态分配的；使用 `foundry server status` 来查找端口。
- 为方便起见，请使用 SDK；在支持的情况下，SDK 会自动查找端点。
- 对于 Windows Foundry Local v2.5.0，小型聊天别名 `qwen3-0.6b` 解析为 `qwen3-0.6b-generic-cpu:4`。在 CLI 中使用此别名，在与 OpenAI 兼容的请求中使用解析得到的变体 ID。目录条目和可用变体取决于设备、硬件和目录可用性；请在目标计算机上查看 `foundry model list` 。
- 请参阅 [Foundry Local v2.5.0 发行说明](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK 快速入门](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)，以及 [当前 SDK 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) 查找本地端点 (动态端口)

Foundry Local 每次启动服务时都会分配一个动态端口：
```cmd
foundry server status
```
将报告的 `http://localhost:<PORT>` 用作你的 `base_url` ，并搭配与 OpenAI 兼容的路径 (例如， `/v1/chat/completions`).

## 4) 通过 OpenAI Python SDK 快速测试

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
参考资料：
- SDK 集成： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) 自带模型 (使用 Olive 编译)

如果你需要目录中没有的模型，可以使用 Olive 将其编译为 ONNX，以供 Foundry Local 使用。

高级流程 (步骤请参阅文档):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
文档：
- 自带模型编译： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) 故障排除

- 检查服务状态和日志：
```cmd
foundry server status
foundry status
```
- 清除或移动缓存：
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- 更新到最新预览版：
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) 相关的 Windows 开发者体验

- Windows 本地与云端 AI 选项，包括 Foundry Local 和 Windows ML：
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- 使用 Foundry Local 的 VS Code AI Toolkit (使用 `foundry server status` 来获取聊天端点 URL):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[下一步：Windows 开发者](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->