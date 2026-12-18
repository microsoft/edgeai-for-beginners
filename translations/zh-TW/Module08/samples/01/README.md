# 範例 01：透過 OpenAI SDK 快速聊天

簡單的聊天範例，示範如何搭配 Microsoft Foundry Local 使用 OpenAI SDK 進行本機 AI 推論。

## 概觀

此範例說明如何：
- 搭配 Foundry Local 使用 OpenAI Python SDK
- 處理 Azure OpenAI 與本機 Foundry 設定
- 實作適當的錯誤處理與備援策略
- 使用 FoundryLocalManager 管理服務

## 必要條件

- **Foundry Local**: 已安裝且可從 PATH 使用
- **Python**: 3.11–3.13 (共用的 Module08 requirements)
- <strong>模型</strong>: Foundry Local 中可用的模型別名 (預設值： `qwen3-0.6b`)

## 安裝

1. **設定 Python 環境:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **安裝相依套件:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **選擇模型 (選用):** 設定 `MODEL` 為 Foundry Local 目錄中的別名。SDK 會下載並載入該模型。

## 使用方式

### Foundry Local (預設)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

雲端路徑使用正式推出的 Microsoft Foundry Models v1 API，網址為
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`；不需要設定帶日期的 API 版本。

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## 程式碼功能

### FoundryLocalManager 整合

此範例使用官方 Foundry Local SDK，以妥善管理服務：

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

### 錯誤處理

此範例會回報模型載入與要求錯誤。若已設定 Azure OpenAI 端點與金鑰，仍可使用 Azure OpenAI。

## 環境變數

| 變數 | 說明 | 預設值 | 必要 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 別名或 Azure 部署名稱 | `qwen3-0.6b` | 否 |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 資源端點，不含 `/openai/v1/` | - | 適用於 Azure |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 金鑰 | - | 適用於 Azure |

## 疑難排解

### 常見問題

1. **SDK 匯入錯誤:** 安裝已固定版本的 Module08 requirements。

2. **連線遭拒:**
   - 確認所選的目錄別名可用，且已安裝本機執行階段。

3. **找不到模型:**
   - 列出可用模型： `foundry model ls`
   - 使用以下內容檢查別名 `manager.catalog.list_models()` 然後重試下載。

### 驗證

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## 參考資料

- [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI 相容 API 參考資料](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->