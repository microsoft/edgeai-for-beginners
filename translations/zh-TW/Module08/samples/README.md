# 模組 08 範例：Foundry Local 本機開發指南

## 概觀

這套完整範例展示了 **Foundry Local SDK** 與 **Shell 命令** 兩種建置可用於正式環境的 AI 應用程式的方法。每個範例都呈現邊緣 AI 開發的不同面向，從基本的 REST 整合到進階的多代理程式系統。

Python 範例使用 Foundry Local Python SDK 2.5.0。它們會初始化
`FoundryLocalManager`，明確下載/載入目錄模型，啟動
選用的 HTTP 服務，並使用 `manager.urls[0]` 進行與 OpenAI 相容的要求。
外部用戶端可以使用 `foundry server status`.

## 開發方式：SDK 與 Shell 命令

### 適合使用 Foundry Local SDK 的情況：

- <strong>程式控制</strong>: 需要完整控制代理程式的生命週期、評估或部署工作流程
- <strong>自訂工具</strong>: 圍繞 Foundry Local 建置自動化 (CI/CD 整合、多代理程式協調)
- <strong>細緻存取</strong>: 需要詳細的代理程式中繼資料、版本管理或評估執行器控制
- **Python 整合**: 在以 Python 為主的環境中工作，或將 Foundry 邏輯嵌入更廣泛的應用程式
- <strong>企業工作流程</strong>: 實作模組化工作流程與可重現的評估管線，並符合 Microsoft 參考架構

### 適合使用 Shell 命令的情況：

- <strong>快速測試</strong>: 進行快速本機測試、手動啟動代理程式或驗證設定
- **CLI 簡便操作**: 需要簡單直接的 CLI 操作來啟動/停止代理程式、檢查記錄或進行基本評估
- <strong>輕量自動化</strong>: 不需要完整 SDK 整合即可編寫簡單的自動化指令碼
- <strong>快速反覆開發</strong>: 偵錯與開發週期，尤其是在受限環境或資源群組層級部署時
- <strong>設定與驗證</strong>: 初始環境設定與快速驗證工作

## 最佳做法與建議工作流程

根據代理程式生命週期管理、相依性追蹤及最低權限可重現性原則：

### 階段 1：基礎與設定
1. **從 Shell 命令開始** 進行初始設定與快速驗證
2. <strong>驗證環境</strong> 使用 CLI 工具與基本模型部署
3. <strong>測試連線能力</strong> 使用簡單的 REST 呼叫與健康狀態檢查

### 階段 2：開發與整合
1. **轉換為 SDK** 以建立可擴充且可追蹤的工作流程
2. <strong>實作程式控制</strong> 以處理複雜的代理程式互動
3. <strong>建置自訂工具</strong> 以建立適用於社群的範本並整合 Azure OpenAI

### 階段 3：正式環境與規模擴展
1. <strong>混合式方法</strong> 使用 CLI 執行作業，並使用 SDK 處理應用程式邏輯
2. <strong>企業整合</strong> 搭配監控、記錄與部署管線
3. <strong>社群貢獻</strong> 透過可重複使用的範本與最佳做法

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->