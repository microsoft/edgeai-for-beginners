# 第 5 节示例：多智能体编排

此示例演示使用 Foundry Local 的 OpenAI 兼容终结点实现协调器 + 专家模式。

## 运行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK 会下载并加载默认 `qwen3-0.6b` 模型，然后启动其可选的 HTTP 服务。

## 故障排除
- 如果 VS Code 将 `import specialists` 标记为在 `coordinator.py`中未解析，请确保以模块形式运行，并且解释器指向 `Module08/.venv`:
	- 运行： `python -m samples.05.agents.coordinator`
	- 选择解释器： `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## 参考资料
- Foundry Local (了解): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents 概述： https://learn.microsoft.com/azure/ai-services/agents/overview
- 函数调用示例 (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->