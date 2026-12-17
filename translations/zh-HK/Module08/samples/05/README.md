# 第 5 節範例：多代理程式協調

此範例示範使用 Foundry Local 的 OpenAI 相容端點，實作協調器 + 專家模式。

## 執行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK 會下載並載入預設的 `qwen3-0.6b` 模型，然後啟動其選用的 HTTP 服務。

## 疑難排解
- 如果 VS Code 將 `import specialists` 標示為在 `coordinator.py`中未能解析，請確保以模組方式執行，並確保解譯器指向 `Module08/.venv`:
	- 執行： `python -m samples.05.agents.coordinator`
	- 選取解譯器： `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## 參考資料
- Foundry Local (了解): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents 概覽： https://learn.microsoft.com/azure/ai-services/agents/overview
- 函式呼叫範例 (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->