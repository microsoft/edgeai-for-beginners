# 第 06 章：SLM Agentic Systems：全面概覽

本章介紹 AI 代理及小型語言模型 (SLM) ，內容分為三節：代理概念及有文件記錄的本機整合、函數呼叫，以及 Model Context Protocol (MCP)。範例會區分可執行的 Python 程式碼與概念性比較，讓你可以根據最新文件核對各 API。

## [第 1 節：AI 代理與小型語言模型基礎](./01.IntroduceAgent.md)

第一節介紹代理概念、小型模型及邊緣部署的取捨。內容包括一個有文件記錄的 Python 範例，示範如何使用 Microsoft Agent Framework 與 Foundry Local。與其他執行環境的比較屬於概念性說明，並非安裝指引或經驗證的 API 範例。

### 涵蓋的主要概念：
- <strong>代理概念</strong>: 模型、工具與應用程式如何協同運作
- **SLM 基礎知識**: 本機模型的大小與能力如何影響裝置需求
- <strong>邊緣部署的取捨</strong>: 模型格式、硬件及本機推論方面的考量
- <strong>有文件記錄的整合</strong>: 將代理連接至 Foundry Local 的 Python 範例

本課程以概念層面說明其他執行環境方案。課程並未聲稱僅靠本機處理便能確保私隱、安全或離線運作。

## [第 2 節：小型語言模型中的函數呼叫](./02.FunctionCalling.md)

第二節深入探討 <strong>函數呼叫能力</strong>, 這種機制可將靜態語言模型轉化為能與現實世界互動的動態 AI 代理。本節深入探討從意圖偵測到回應整合的完整工作流程。

### 核心實作範疇：
- <strong>系統化工作流程</strong>: 詳細探討工具整合、函數定義、意圖偵測、JSON 輸出產生及外部執行
- **Foundry Local 整合**: 使用最新 SDK 及相容於 OpenAI 的工具呼叫請求格式的 Python 範例
- <strong>概念模式</strong>: 自訂工具、多步驟工作流程及應用程式端驗證的範例
- <strong>正式環境考量</strong>: 速率限制、審計記錄、安全措施及效能最佳化策略

本課程會區分可執行的 Foundry Local 範例，以及需要各自配置最新套件和服務的概念性或外部代管整合。

## [第 3 節：Model Context Protocol (MCP) 整合](./03.IntroduceMCP.md)

最後一節介紹 **Model Context Protocol (MCP)**, ，這是一項用於將 AI 應用程式連接至工具和資料的開放標準。範例使用官方 Python SDK `mcp` 2.3.0，並涵蓋 stdio 及最新的 Streamable HTTP 傳輸方式。

### 整合重點：
- <strong>協定架構</strong>: 主機、用戶端、伺服器，以及它們提供的工具、資源和提示
- <strong>目前的協定流程</strong>: 探索中繼資料、無狀態 HTTP POST 請求，以及以請求為範圍的回應
- <strong>傳輸方式</strong>: stdio 用於本機子程序，Streamable HTTP 用於網絡存取；舊有的 GET 串流方式已屬過時做法
- <strong>安全性</strong>: 來源驗證、本機繫結、驗證機制、不可信任的工具輸出及沙盒化

MCP 不受模型大小或供應商限制。連接伺服器並不會自動令其工具變得安全；主機應用程式必須驗證輸出並控制權限。

## 策略影響

這三節內容由代理基礎知識開始，逐步探討函數呼叫，最後介紹 MCP 互通性：

- <strong>模型選擇</strong> 須在任務品質與裝置限制之間取得平衡
- <strong>由應用程式控制的工具</strong> 可擴展模型的能力
- **MCP** 提供連接用戶端與伺服器的共用協定
- <strong>安全控制</strong> 仍由應用程式及伺服器負責

在有文件記錄的本機整合可供使用時，課程會採用該整合，並清楚標示未經驗證的程式碼模式屬概念性內容。將範例應用於其他應用程式前，請確認套件版本、模型能力及安全行為。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->