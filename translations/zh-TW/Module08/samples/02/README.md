# 範例 02：OpenAI SDK 整合

示範如何進階整合 OpenAI Python SDK，同時支援 Microsoft Foundry Local 和 Azure OpenAI，並提供串流回應與適當的錯誤處理。

## 概觀

此範例展示：
- 可在 Foundry Local 和 Azure OpenAI 之間順暢切換
- 串流聊天完成，提供更好的使用者體驗
- 正確使用 FoundryLocalManager SDK
- 完善的錯誤處理與備援機制
- 適用於正式環境的程式碼模式

Azure 雲端路徑使用 GA Microsoft Foundry Models v1 API。設定
資源端點時不要包含路徑；此範例會附加 `/openai/v1/` 且不會
需要 `api-version` 設定。

## 必要條件

- **Foundry Local**: 已安裝 (SDK 會載入選取的模型，並可啟動選用的 HTTP 服務)
- **Python**: 3.11–3.13，搭配共用的 Module08 requirements 和 OpenAI SDK
- **Azure OpenAI**: 有效的端點和 API 金鑰 (用於雲端推論)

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

3. **選擇本機模型 (選用):** 將 `MODEL` 設定為目錄別名；預設值為 `qwen3-0.6b`.

串流範例會在模型未傳回可見文字或達到其輸出上限時發出警告。
HTTP 成功回應不一定代表答案已完整。
使用預設的 Foundry Local Qwen3 模型時，快速入門範例會加入文件中記載的
`/no_think` 切換設定，並使用至少 512 個輸出 token，讓簡短示範有足夠空間
顯示可見文字。其他提供者和模型別名則保留原有設定。

## 使用情境

### Foundry Local (預設)

**選項 1：使用 FoundryLocalManager (建議)**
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

## 程式碼架構

### 用戶端工廠模式

此範例使用工廠模式來建立適當的用戶端：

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

### 串流回應

此範例示範如何使用串流即時產生回應：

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

## 環境變數

### Foundry Local 設定

| 變數 | 說明 | 預設值 | 必要 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local 別名或 Azure 部署名稱 | `qwen3-0.6b` | 否 |

### Azure OpenAI 設定

| 變數 | 說明 | 預設值 | 必要 |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI 資源端點 | - | 是 |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API 金鑰 | - | 是 |
| `MODEL` | Azure 部署名稱 | `your-deployment-name` | 是 |

## 進階功能

### 自動探索服務

此範例會根據環境變數自動偵測適當的服務：

1. **Azure 模式**: 若 `AZURE_OPENAI_ENDPOINT` 和 `AZURE_OPENAI_API_KEY` 已設定
2. **Foundry Local**: 未設定 Azure 認證時預設使用

### 錯誤處理

- 提供清楚的錯誤訊息以利疑難排解
- 提供清楚的錯誤訊息以利疑難排解
- 妥善處理網路問題的例外狀況
- 驗證必要的環境變數

## 效能考量

### 本機與雲端的取捨

**Foundry Local 的優點:**
- ✅ 無 API 費用
- ✅ 資料隱私 (資料不會離開裝置)
- ✅ 支援模型的延遲時間低
- ✅ 可離線運作

**Azure OpenAI 的優點:**
- ✅ 可使用最新的大型模型
- ✅ 更高的輸送量
- ✅ 不需要本機運算資源
- ✅ 企業級 SLA

## 疑難排解

### 常見問題

1. **SDK 匯入錯誤:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure 驗證錯誤:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **模型無法使用:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### 健康狀態檢查

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## 後續步驟

- **範例 03**: 模型探索與效能評測
- **範例 04**: 建置 Chainlit RAG 應用程式
- **範例 05**: 多代理程式協調
- **範例 06**: 以模型作為工具的路由

## 參考資料

- [Azure OpenAI 文件](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API 生命週期](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK 參考資料](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK 文件](https://github.com/openai/openai-python)
- [串流完成指南](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->