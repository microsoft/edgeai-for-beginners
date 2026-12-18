# 第 6 节示例：将模型用作工具

此示例实现了一个精简的路由器和工具注册表，根据用户提示选择模型，并调用 Foundry Local 兼容 OpenAI 的端点。

## 文件
- `router.py`：简单的注册表和启发式路由；端点发现和运行状况检查。

## 运行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## 备注
- 路由器会加载每个已配置的目录模型，解析其变体 ID，启动可选的 SDK Web 服务，并使用这些 ID 路由请求。
- 通过环境变量进行配置：
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## 参考资料
- Foundry Local (了解): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- 与推理 SDK 集成： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->