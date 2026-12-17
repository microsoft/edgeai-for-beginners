# Foundry Local 作為 API 範例

此範例使用 Foundry Local v2 Python SDK 載入目錄中的模型並啟動可選的 HTTP 服務，然後示範直接整合 HTTP 的模式。

## 概覽

此範例根據 Microsoft 官方的 Foundry Local 模式，提供以下功能：
- 使用 FoundryLocalManager 直接整合 REST API
- 自訂 HTTP 用戶端實作
- 模型管理及健康狀態監察
- 處理串流及非串流回應
- 適用於正式環境的錯誤處理及重試邏輯

## 先決條件

1. **安裝 Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Python 相依套件**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   使用 Python 3.11–3.13，並採用共用的 Module08 requirements。

## 架構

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

### 1. **直接整合 HTTP**
- 無需 SDK 相依套件，直接呼叫 REST API
- 自訂驗證及標頭
- 全面控制要求/及回應處理

### 2. <strong>模型管理</strong>
- 動態載入及卸載模型
- 健康狀態監察及狀態檢查
- 收集效能指標

### 3. <strong>正式環境模式</strong>
- 採用指數退避的重試機制
- 用於容錯的斷路器
- 全面的記錄及監察

### 4. <strong>靈活處理回應</strong>
- 為即時應用程式提供串流回應
- 為高吞吐量情境提供批次處理
- 自訂回應剖析及驗證

## 使用範例

### 基本 API 整合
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

### 串流整合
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

### 健康狀態監察
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## 檔案結構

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

## Microsoft Foundry Local 整合

此範例採用 Foundry Local v2.5.0 Python SDK 模式：

1. **SDK 整合**: 初始化 `Configuration` 並使用 `FoundryLocalManager` 單一執行個體
2. **REST 端點**: 直接呼叫 `/v1/chat/completions` 及其他端點
3. <strong>驗證</strong>: 使用本機服務 API 金鑰值 `none`
4. <strong>模型管理</strong>: 透過模型控制代碼查詢目錄、下載、載入及卸載模型
5. <strong>錯誤處理</strong>: Microsoft 建議的錯誤代碼及回應

## 開始使用

1. <strong>安裝相依套件</strong>
   ```bash
   pip install -r requirements.txt
   ```

2. <strong>執行基本範例</strong>
   ```bash
   python examples/basic_usage.py
   ```

3. <strong>試用串流功能</strong>
   ```bash
   python examples/streaming.py
   ```

4. <strong>正式環境設定</strong>
   ```bash
   python examples/production.py
   ```

## 設定

用於自訂的環境變數：
- `FOUNDRY_MODEL`：要使用的預設模型 (預設值：「qwen3-0.6b」)
- `FOUNDRY_TIMEOUT`：要求逾時時間（秒） (預設值：30)
- `FOUNDRY_RETRIES`：重試次數 (預設值：3)
- `FOUNDRY_LOG_LEVEL`：記錄層級 (預設值：「INFO」)

## 最佳做法

1. <strong>連線管理</strong>: 重用 HTTP 連線以提升效能
2. <strong>錯誤處理</strong>: 實作採用指數退避的適當重試邏輯
3. <strong>資源監察</strong>: 追蹤模型記憶體用量及效能
4. <strong>安全性</strong>: 即使是本機服務，也要使用適當的驗證
5. <strong>測試</strong>: 加入單元測試及整合測試

## 疑難排解

### 常見問題

<strong>服務沒有回應</strong>
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

<strong>模型載入問題</strong>
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

<strong>連線錯誤</strong>
- 檢查所選模型別名是否存在於 SDK 目錄中
- 檢查防火牆設定
- 確保驗證標頭設定正確

## 效能最佳化

1. <strong>連線集區</strong>: 使用工作階段物件處理多個要求
2. <strong>非同步作業</strong>: 運用 asyncio 處理並行要求
3. <strong>快取</strong>: 在適當情況下快取模型回應
4. <strong>監察</strong>: 追蹤回應時間並調整逾時設定

## 學習成果

完成此範例後，你將了解：
- 如何直接整合 Foundry Local REST API
- 自訂 HTTP 用戶端的實作模式
- 適用於正式環境的錯誤處理及監察
- Microsoft Foundry Local 服務架構
- 本機 AI 服務的效能最佳化技巧

## 後續步驟

- 探索範例 08：Windows 11 聊天應用程式
- 試用範例 09：多代理協調
- 了解範例 10：Foundry Local 作為工具整合

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->