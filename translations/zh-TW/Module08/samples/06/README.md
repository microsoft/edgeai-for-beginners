# 工作階段 6 範例：將模型作為工具

此範例實作精簡的路由器與工具登錄表，根據使用者提示選擇模型，並呼叫 Foundry Local 的 OpenAI 相容端點。

## 檔案
- `router.py`：簡易登錄表與啟發式路由；端點探索與健康狀態檢查。

## 執行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## 注意事項
- 路由器會載入每個已設定的目錄模型、解析其變體 ID、啟動選用的 SDK 網頁服務，並使用這些 ID 路由請求。
- 透過環境變數進行設定：
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## 參考資料
- Foundry Local (了解): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- 與推論 SDK 整合： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->