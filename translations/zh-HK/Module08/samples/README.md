# 模組 08 範例：Foundry Local 開發指南

## 概覽

這個全面的範例集展示了 **Foundry Local SDK** 和 **Shell Command** 兩種用來建置可投入生產環境的 AI 應用程式的方法。每個範例都展示邊緣 AI 開發的不同層面，從基本的 REST 整合到進階的多代理程式系統。

Python 範例使用 Foundry Local Python SDK 2.5.0。它們會初始化
`FoundryLocalManager`，明確下載/載入目錄模型，啟動
選用的 HTTP 服務，並使用 `manager.urls[0]` 發出與 OpenAI 相容的請求。
外部用戶端可以使用 `foundry server status`.

## 開發方式：SDK 與 Shell 指令

### 適用於以下情況：使用 Foundry Local SDK

- <strong>程式化控制</strong>: 需要全面控制代理程式生命週期、評估或部署工作流程
- <strong>自訂工具</strong>: 圍繞 Foundry Local 建置自動化 (CI/CD 整合、多代理程式協調)
- <strong>精細存取控制</strong>: 需要詳細的代理程式中繼資料、版本管理或評估執行器控制
- **Python 整合**: 在以 Python 為主的環境中工作，或將 Foundry 邏輯嵌入更廣泛的應用程式
- <strong>企業工作流程</strong>: 實作符合 Microsoft 參考架構的模組化工作流程和可重現的評估管道

### 適用於以下情況：使用 Shell 指令

- <strong>快速測試</strong>: 進行快速本機測試、手動啟動代理程式或驗證設定
- **CLI 簡便操作**: 需要簡單直接的 CLI 操作來啟動/停止代理程式、檢查記錄或進行基本評估
- <strong>輕量級自動化</strong>: 在不需要完整 SDK 整合的情況下編寫簡單的自動化指令碼
- <strong>快速反覆開發</strong>: 偵錯和開發週期，尤其是在受限環境或資源群組層級部署中
- <strong>設定與驗證</strong>: 初始環境設定和快速驗證工作

## 最佳做法與建議工作流程

根據代理程式生命週期管理、相依性追蹤和最小權限可重現性原則：

### 第 1 階段：基礎與設定
1. **從 Shell 指令開始** 用於初始設定和快速驗證
2. <strong>驗證環境</strong> 使用 CLI 工具和基本模型部署
3. <strong>測試連線</strong> 使用簡單的 REST 呼叫和健康狀態檢查

### 第 2 階段：開發與整合
1. **轉用 SDK** 以建置可擴展且可追蹤的工作流程
2. <strong>實作程式化控制</strong> 以處理複雜的代理程式互動
3. <strong>建置自訂工具</strong> 以建立適用於社群的範本，並整合 Azure OpenAI

### 第 3 階段：正式環境與擴展
1. <strong>混合方式</strong> 結合 CLI 進行作業，以及使用 SDK 處理應用程式邏輯
2. <strong>企業整合</strong> 納入監察、記錄和部署管道
3. <strong>社群貢獻</strong> 透過可重用範本和最佳做法」}

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->