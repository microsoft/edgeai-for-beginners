# EdgeAI 入門：學習路徑與讀書時程

本課程包含導論與模組 01–08。請使用以下路徑
選擇符合您目標的順序，接著挑選相關練習與
範例。

此儲存庫未提供經驗證的總時數。Module08 列出各
單元的預估時間，但部分單元會重複使用相同的範例。請將這些
預估時間視為各單元的參考，而非完成整套課程所需的
時間。

## 導論

歡迎閱讀 EdgeAI 初學者讀書指南! 本文件旨在協助您有效瀏覽課程教材，並充分提升學習體驗。內容包括架構化的學習路徑、建議讀書時程、重要概念摘要，以及可加深您對 Edge AI 技術理解的補充資源。

請將本指南用於規劃學習，而非視為固定時長的課程。所需
時間取決於您完成的模組、選修範例與
練習。

## 課程概覽

本課程包含導論，接著是八個模組：

0. **EdgeAI 導論** - 奠定基礎並建立背景脈絡，介紹產業應用與學習目標
1. **EdgeAI 基礎與轉型** - 了解核心概念與技術轉變
2. <strong>小型語言模型基礎</strong> - 探索各種 SLM 系列及其架構
3. <strong>小型語言模型部署</strong> - 實作實用的部署策略
4. <strong>模型格式轉換與量化</strong> - 使用包括 OpenVINO 在內的 6 個框架進行進階最佳化
5. **SLMOps－小型語言模型營運** - 生產環境生命週期管理與部署
6. **SLM 代理系統** - AI 代理、函式呼叫與 Model Context Protocol
7. **EdgeAI 實作範例** - AI Toolkit、Windows 開發與平台專屬實作
8. **Microsoft Foundry Local－完整開發人員工具組** - 以本機優先方式開發，並與 Azure 混合整合 (模組 08)

## 如何使用本讀書指南

- <strong>循序學習</strong>: 依序學習各模組，獲得最連貫的學習體驗
- <strong>知識檢核點</strong>: 每個單元結束後，請使用自我評量問題
- <strong>動手練習</strong>: 完成建議的練習，以鞏固理論概念
- <strong>補充資源</strong>: 探索您最感興趣主題的其他教材

## 讀書時程建議

### 密集學習路徑

依序完成導論與模組 01–08。先專注於各
模組的學習目標，再選擇符合您
經驗與可用環境的練習。

### 兼職學習路徑

| 學習時段 | 重點 |
|-------------|-------|
| 1 | 模組 01–02：Edge AI 基礎與 SLM 模型系列 |
| 2 | 模組 03–04：本機與雲端部署及模型最佳化 |
| 3 | 模組 05–07：SLMOps、AI 代理與平台實作 |
| 4 | 模組 08：Foundry Local 範例與選修進階主題 |

## 模組 0：EdgeAI 導論

### 主要學習目標

- 了解什麼是 Edge AI，以及它在當今技術環境中的重要性
- 指出受 Edge AI 轉型的主要產業及其特定使用案例
- 了解小型語言模型的優勢 (SLM) 在邊緣部署方面的優勢
- 為完整課程建立明確的學習期望與成果
- 認識 Edge AI 領域的職涯機會與技能需求

### 學習重點

#### 單元 1：Edge AI 範式與定義
- <strong>重要概念</strong>: 
  - Edge AI 與傳統雲端 AI 處理的差異
  - 硬體、模型最佳化與商業需求的融合
  - 即時、保護隱私且具成本效益的 AI 部署

#### 單元 2：產業應用
- <strong>重要概念</strong>: 
  - 製造業與工業 4.0：預測性維護與品質管制
  - 醫療保健：診斷影像與病患監測
  - 自主系統：自駕車與交通運輸
  - 智慧城市：交通管理與公共安全
  - 消費科技：智慧型手機、穿戴式裝置與智慧家庭

#### 單元 3：小型語言模型基礎
- <strong>重要概念</strong>: 
  - SLM 特性與效能比較
  - 參數效率與能力之間的取捨
  - 邊緣部署限制與最佳化策略

#### 單元 4：學習架構與職涯路徑
- <strong>重要概念</strong>: 
  - 課程架構與循序精進方式
  - 技術技能與實作目標
  - 職涯發展機會與產業應用

### 自我評量問題

1. 促成 Edge AI 發展的三大技術趨勢是什麼？
2. 比較 Edge AI 與雲端 AI 的優勢和挑戰。
3. 列出三個 Edge AI 能創造關鍵商業價值的產業，並說明原因。
4. 小型語言模型如何讓 Edge AI 能在實際情境中部署？
5. 您將在本課程中培養哪些重要技術技能？
6. 描述本課程採用的四階段學習方法。

### 動手練習

1. <strong>產業研究</strong>: 選擇一項產業應用，並研究實際的 Edge AI 實作案例 (30 分鐘)
2. <strong>模型探索</strong>: 瀏覽 Hugging Face 上可用的小型語言模型，比較其參數數量與能力 (30 分鐘)
3. <strong>學習規劃</strong>: 檢視完整課程架構，並制定個人讀書時程 (15 分鐘)

### 補充教材

- [Edge AI 市場概覽－McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [小型語言模型概覽－Hugging Face](https://huggingface.co/blog/small-language-models)
- [Edge Computing Foundation](https://www.edgecomputing.org/)

## 模組 1：EdgeAI 基礎與轉型

### 主要學習目標

- 了解雲端 AI 與邊緣 AI 的差異
- 掌握資源受限環境的核心最佳化技術
- 分析 EdgeAI 技術的實際應用
- 為 EdgeAI 專案設定開發環境

### 學習重點

#### 單元 1：EdgeAI 基礎
- <strong>重要概念</strong>: 
  - 邊緣運算與雲端運算範式
  - 模型量化技術
  - 硬體加速選項 (NPU、GPU、CPU)
  - 隱私與安全優勢

- <strong>補充教材</strong>:
  - [TensorFlow Lite 說明文件](https://www.tensorflow.org/lite)
  - [ONNX Runtime GitHub](https://github.com/microsoft/onnxruntime)
  - [Edge Impulse 說明文件](https://docs.edgeimpulse.com)

#### 單元 2：實際案例研究
- <strong>重要概念</strong>: 
  - Microsoft Phi 與 Mu 模型生態系
  - 跨產業的實際應用
  - 部署考量

#### 單元 3：實作指南
- <strong>重要概念</strong>: 
  - 開發環境設定
  - 量化與最佳化工具
  - EdgeAI 實作的評估方法

#### 單元 4：邊緣部署硬體
- <strong>重要概念</strong>: 
  - 硬體平台比較
  - 特定硬體的最佳化策略
  - 部署考量

### 自我評量問題

1. 比較並對照雲端 AI 與邊緣 AI 的實作方式。
2. 說明三種用於邊緣部署的模型最佳化關鍵技術。
3. 在邊緣執行 AI 模型的主要優勢為何？
4. 描述模型量化的流程，以及量化如何影響效能。
5. 說明不同硬體加速器 (NPU、GPU、CPU) 如何影響 EdgeAI 部署。

### 動手練習

1. <strong>快速設定環境</strong>: 使用必要套件設定最精簡的開發環境 (30 分鐘)
2. <strong>模型探索</strong>: 下載並檢視預先訓練的小型語言模型 (1 小時)
3. <strong>基本量化</strong>: 嘗試對小型模型進行簡單量化 (1 小時)

## 模組 2：小型語言模型基礎

### 主要學習目標

- 了解不同 SLM 系列的架構原則
- 比較不同參數規模模型的能力
- 根據效率、能力與部署需求評估模型
- 辨識不同模型系列的適用情境

### 學習重點

#### 單元 1：Microsoft Phi 模型系列
- <strong>重要概念</strong>: 
  - 設計理念的演進
  - 以效率為優先的架構
  - 專門能力

#### 單元 2：Qwen 系列
- <strong>重要概念</strong>: 
  - 開放原始碼貢獻
  - 可擴充的部署選項
  - 進階推理架構

#### 單元 3：Gemma 系列
- <strong>重要概念</strong>: 
  - 以研究驅動的創新
  - 多模態能力
  - 行動裝置最佳化

#### 單元 4：BitNET 系列
- <strong>重要概念</strong>: 
  - 1-bit 量化技術
  - 推論最佳化架構
  - 永續性考量

#### 單元 5：Microsoft Mu 模型
- <strong>重要概念</strong>: 
  - 以裝置為優先的架構
  - 與 Windows 的系統整合
  - 保護隱私的運作方式

#### 單元 6：Phi-Silica
- <strong>重要概念</strong>: 
  - 針對 NPU 最佳化的架構
  - 效能指標
  - 開發人員整合

### 自我評量問題

1. 比較 Phi 與 Qwen 模型系列的架構方法。
2. 說明 BitNET 的量化技術與傳統量化有何不同。
3. Mu 模型在 Windows 整合方面有哪些獨特優勢？
4. 描述 Phi-Silica 如何運用 NPU 硬體最佳化效能。
5. 若行動應用程式的連線能力有限，哪個模型系列最合適？為什麼？

### 動手練習

1. <strong>模型比較</strong>: 快速比較兩種不同 SLM 模型的基準效能 (1 小時)
2. <strong>簡易文字生成</strong>: 以小型模型實作基本文字生成 (1 小時)
3. <strong>快速最佳化</strong>: 套用一種最佳化技術以提升推論速度 (1 小時)

## 模組 3：小型語言模型部署

### 主要學習目標

- 根據部署限制選擇合適的模型
- 掌握各種部署情境的最佳化技術
- 在本機與雲端環境中實作 SLM
- 為 EdgeAI 應用設計可供正式環境使用的設定

### 學習重點

#### 單元 1：SLM 進階學習
- <strong>重要概念</strong>: 
  - 參數分類架構
  - 進階最佳化技術
  - 模型取得策略

#### 單元 2：本機環境部署
- <strong>重要概念</strong>: 
  - Ollama 平台部署
  - Microsoft Foundry 本機解決方案
  - 框架比較分析

#### 單元 3：容器化雲端部署
- <strong>重要概念</strong>: 
  - vLLM 高效能推論
  - 容器協調
  - ONNX Runtime 實作

### 自我評量問題

1. 選擇本機部署或雲端部署時，應考慮哪些因素？
2. 比較 Ollama 與 Microsoft Foundry Local 作為部署選項的差異。
3. 說明容器化對 SLM 部署的優點。
4. 邊緣部署的 SLM 應監控哪些重要效能指標？
5. 描述從選擇模型到正式環境實作的完整部署工作流程。

### 動手練習

1. <strong>基本本機部署</strong>: 使用 Ollama 部署簡易 SLM (1 小時)
2. <strong>效能檢查</strong>: 對已部署的模型執行快速基準測試 (30 分鐘)
3. <strong>簡易整合</strong>: 建立使用已部署模型的最精簡應用程式 (1 小時)

## 模組 4：模型格式轉換與量化

### 主要學習目標

- 掌握從 1-bit 到 8-bit 精度的進階量化技術
- 了解格式轉換策略 (GGUF、ONNX)
- 在六個框架中實作最佳化 (Llama.cpp、Olive、OpenVINO、MLX、工作流程整合)
- 為 Intel、Apple 及跨平台硬體的正式版邊緣環境部署最佳化模型

### 學習重點

#### 單元 1：量化基礎
- <strong>重要概念</strong>: 
  - 精度分類架構
  - 效能與準確度之間的取捨
  - 記憶體占用最佳化

#### 單元 2：Llama.cpp 實作
- <strong>重要概念</strong>: 
  - 跨平台部署
  - GGUF 格式最佳化
  - 硬體加速技術

#### 單元 3：Microsoft Olive 套件
- <strong>重要概念</strong>: 
  - 硬體感知最佳化
  - 企業級部署
  - 自動化最佳化工作流程

#### 單元 4：OpenVINO Toolkit
- <strong>重要概念</strong>: 
  - Intel 硬體最佳化
  - 神經網路壓縮架構 (NNCF)
  - 跨平台推論部署
  - 用於 LLM 部署的 OpenVINO GenAI

#### 單元 5：Apple MLX Framework
- <strong>重要概念</strong>: 
  - Apple Silicon 最佳化
  - 統一記憶體架構
  - LoRA 微調功能

#### 單元 6：Edge AI 開發工作流程整合
- <strong>重要概念</strong>: 
  - 統一工作流程架構
  - 框架選擇決策樹
  - 正式環境就緒狀態驗證
  - 確保策略能因應未來需求

### 自我評量問題

1. 比較不同精度層級的量化策略 (1-bit 至 8-bit).
2. 說明 GGUF 格式對邊緣部署的優勢。
3. Microsoft Olive 的硬體感知最佳化如何提升部署效率？
4. OpenVINO 的 NNCF 在模型壓縮方面有哪些主要優點？
5. 描述 Apple MLX 如何運用統一記憶體架構進行最佳化。
6. 工作流程整合如何協助選擇最佳的最佳化框架？

### 動手練習

1. <strong>模型量化</strong>: 對模型套用不同量化層級並比較結果 (1 小時)
2. **OpenVINO 最佳化**: 使用 NNCF 為 Intel 硬體壓縮模型 (1 小時)
3. <strong>架構比較</strong>: 在三種不同的最佳化架構中測試相同模型 (1 小時)
4. <strong>效能基準測試</strong>: 衡量最佳化對推論速度和記憶體使用量的影響 (1 小時)

## 模組 5：SLMOps - 小型語言模型營運

### 主要學習目標

- 了解 SLMOps 生命週期管理原則
- 掌握適用於邊緣部署的蒸餾與微調技術
- 實作具備監控功能的正式環境部署策略
- 建立企業級 SLM 營運與維護工作流程

### 研習重點

#### 第 1 節：SLMOps 簡介
- <strong>優先概念</strong>: 
  - AI 營運中的 SLMOps 典範轉移
  - 成本效益與隱私優先架構
  - 策略性商業影響與競爭優勢

#### 第 2 節：模型蒸餾
- <strong>優先概念</strong>: 
  - 知識轉移技術
  - 兩階段蒸餾流程實作
  - Azure ML 蒸餾工作流程

#### 第 3 節：微調策略
- <strong>優先概念</strong>: 
  - 參數高效微調 (PEFT)
  - LoRA 與 QLoRA 進階方法
  - 多重配接器訓練與超參數最佳化

#### 第 4 節：正式環境部署
- <strong>優先概念</strong>: 
  - 用於正式環境的模型轉換與量化
  - Foundry Local 部署設定
  - 效能基準測試與品質驗證

### 自我評量問題

1. SLMOps 與傳統 MLOps 有何不同？
2. 說明模型蒸餾對邊緣部署的優點。
3. 在資源受限的環境中微調 SLM 時，有哪些重要考量？
4. 描述邊緣 AI 應用程式的完整正式環境部署流程。

### 實作練習

1. <strong>基礎蒸餾</strong>: 使用較大的教師模型建立較小的模型 (1 小時)
2. <strong>微調實驗</strong>: 針對特定領域微調模型 (1 小時)
3. <strong>部署管線</strong>: 設定基本的 CI/CD 模型部署管線 (1 小時)

## 模組 6：SLM 代理式系統 - AI 代理與函式呼叫

### 主要學習目標

- 使用小型語言模型，為邊緣環境建置智慧型 AI 代理
- 透過系統化工作流程實作函式呼叫功能
- 掌握模型上下文協定 (MCP) 整合，以支援標準化工具互動
- 建立無須大量人工介入的進階代理式系統

### 研習重點

#### 第 1 節：AI 代理與 SLM 基礎
- <strong>優先概念</strong>: 
  - 代理分類架構 (反射式、模型式、目標式、學習型代理)
  - SLM 與 LLM 的取捨分析
  - 邊緣專用代理設計模式
  - 代理資源最佳化

#### 第 2 節：小型語言模型中的函式呼叫
- <strong>優先概念</strong>: 
  - 系統化工作流程實作 (意圖偵測、JSON 輸出、外部執行)
  - 特定平台的實作方式 (Phi-4-mini、特定 Qwen 模型、Microsoft Foundry Local)
  - 進階範例 (多代理協作、動態工具選取)
  - 正式環境考量 (速率限制、稽核記錄、安全措施)

#### 第 3 節：模型上下文協定 (MCP) 整合
- <strong>優先概念</strong>: 
  - 協定架構與分層系統設計
  - 支援多種後端 (使用 Ollama 進行開發、使用 vLLM 部署至正式環境)
  - 連線協定 (STDIO 和 SSE 模式)
  - 實際應用 (網頁自動化、資料處理、API 整合)

### 自我評量問題

1. 邊緣 AI 代理有哪些重要的架構考量？
2. 函式呼叫如何提升代理的能力？
3. 說明模型上下文協定在代理通訊中的作用。

### 實作練習

1. <strong>簡易代理</strong>: 使用函式呼叫建置基本 AI 代理 (1 小時)
2. **MCP 整合**: 在代理應用程式中實作 MCP (30 分鐘)

## 工作坊：實作學習路徑

### 主要學習目標

- 使用 Foundry Local SDK 和最佳實務，建置可供正式環境使用的 AI 應用程式
- 實作完整的錯誤處理與使用者回饋模式
- 建立具備品質評估和效能監控功能的 RAG 管線
- 使用協調器模式開發多代理系統
- 掌握智慧型模型路由，以依據工作選取模型
- 使用保護隱私的架構部署在地優先的 AI 解決方案

### 研習重點

#### 工作階段 01：開始使用 Foundry Local
- <strong>優先概念</strong>:
  - 整合 FoundryLocalManager SDK 並自動探索服務
  - 基本聊天與串流聊天實作
  - 錯誤處理模式與使用者回饋
  - 依環境設定

#### 工作階段 02：使用 RAG 建置 AI 解決方案
- <strong>優先概念</strong>:
  - 使用 sentence-transformers 建立記憶體內向量嵌入
  - RAG 管線實作 (檢索 → 生成)
  - 使用 RAGAS 指標進行品質評估
  - 選用相依套件的匯入安全性

#### 工作階段 03：開放原始碼模型
- <strong>優先概念</strong>:
  - 多模型基準測試策略
  - 延遲與輸送量測量
  - 平順降級與錯誤復原
  - 跨模型系列的效能比較

#### 工作階段 04：尖端模型
- <strong>優先概念</strong>:
  - SLM 與 LLM 的比較方法
  - 型別提示與完整的輸出格式設定
  - 依模型進行錯誤處理
  - 用於分析的結構化結果

#### 工作階段 05：AI 驅動的代理
- <strong>優先概念</strong>:
  - 使用協調器模式進行多代理協作
  - 代理記憶體管理與狀態追蹤
  - 管線錯誤處理與階段記錄
  - 效能監控與統計資料

#### 工作階段 06：將模型作為工具
- <strong>優先概念</strong>:
  - 意圖偵測與模式比對
  - 以關鍵字為基礎的模型路由演算法
  - 多步驟管線 (規劃 → 執行 → 改進)
  - 完整的函式文件

### 自我評量問題

1. 與手動 REST 呼叫相比，FoundryLocalManager 如何簡化服務管理？
2. 說明為 sentence-transformers 等選用相依套件設定匯入防護的重要性。
3. 哪些策略能確保多模型基準測試時平順降級？
4. 協調器模式如何協調多個專業代理？
5. 智慧型模型路由器包含哪些元件？
6. 正式環境等級的錯誤處理有哪些重要元素？

### 實作練習

1. <strong>聊天應用程式</strong>: 實作具備錯誤處理功能的串流聊天 (45 分鐘)
2. **RAG 管線**: 建置具備品質評估功能的精簡 RAG (1 小時)
3. <strong>模型基準測試</strong>: 比較 3 個以上模型的效能 (1 小時)
4. <strong>多代理系統</strong>: 建立含有 2 個專業代理的協調器 (1.5 小時)
5. <strong>智慧型路由器</strong>: 建置依工作選取模型的功能 (1 小時)
6. <strong>正式環境部署</strong>: 新增監控與完整的錯誤處理 (45 分鐘)

### 時間分配

**密集學習 (1 週)**:
- 第 1 天：工作階段 01-02 (聊天 + RAG) - 3 小時
- 第 2 天：工作階段 03-04 (基準測試 + 比較) - 3 小時
- 第 3 天：工作階段 05-06 (代理 + 路由) - 3 小時
- 第 4 天：實作練習與驗證 - 2 小時

**兼讀學習 (2 週)**:
- 第 1 週：工作階段 01–03
- 第 2 週：工作階段 04–06 與選定的練習

## 模組 7：EdgeAI 實作範例

### 主要學習目標

- 掌握 Visual Studio Code 的 AI Toolkit，以建置完整的 EdgeAI 開發工作流程
- 深入了解 Windows AI Foundry 平台與 NPU 最佳化策略
- 在多種硬體平台和部署情境中實作 EdgeAI
- 使用平台專屬最佳化，建置可供正式環境使用的 EdgeAI 應用程式

### 研習重點

#### 第 1 節：Visual Studio Code 的 AI Toolkit
- <strong>優先概念</strong>: 
  - VS Code 中完整的 Edge AI 開發環境
  - 用於邊緣部署的模型目錄與探索
  - 本機測試、最佳化與代理開發工作流程
  - 針對邊緣情境進行效能監控與評估

#### 第 2 節：Windows EdgeAI 開發指南
- <strong>優先概念</strong>: 
  - Windows AI Foundry 平台完整概觀
  - 用於高效 NPU 推論的 Phi Silica API
  - 用於影像處理與 OCR 的電腦視覺 API
  - 用於本機開發與測試的 Foundry Local CLI

#### 第 3 節：特定平台的實作
- <strong>優先概念</strong>: 
  - 部署至 NVIDIA Jetson Orin Nano (67 TOPS AI 效能)
  - 使用 .NET MAUI 和 ONNX Runtime GenAI 的行動應用程式
  - 採用雲端與邊緣混合架構的 Azure EdgeAI 解決方案
  - 支援通用硬體的 Windows ML 最佳化
  - 採用注重隱私的 RAG 實作的 Foundry Local 應用程式

### 自我評量問題

1. AI Toolkit 如何簡化 EdgeAI 開發工作流程？
2. 比較不同硬體平台的部署策略。
3. Windows AI Foundry 對邊緣開發有哪些優勢？
4. 說明 NPU 最佳化在現代邊緣 AI 應用程式中的作用。
5. Phi Silica API 如何運用 NPU 硬體來最佳化效能？
6. 比較本機部署與雲端部署在隱私敏感應用程式上的優點。

### 實作練習

1. **設定 AI Toolkit**: 設定 AI Toolkit 並最佳化模型 (1 小時)
2. **Windows AI Foundry**: 使用 Phi Silica API 建置簡易的 Windows AI 應用程式 (1 小時)
3. <strong>跨平台部署</strong>: 在兩個不同的平台上部署相同模型 (1 小時)
4. **NPU 最佳化**: 使用 Windows AI Foundry 工具測試 NPU 效能 (30 分鐘)

## 模組 8：Microsoft Foundry Local – 完整開發人員工具組 (現代化)

### 主要學習目標

- 使用現代 SDK 整合安裝並設定 Foundry Local
- 使用協調器模式實作進階多代理系統
- 建置可依工作自動選取模型的智慧型模型路由器
- 部署具備完整監控功能、可供正式環境使用的 AI 解決方案
- 與 Azure AI Foundry 整合，以支援混合式部署情境
- 掌握使用 FoundryLocalManager 和 OpenAI 用戶端的現代 SDK 模式

### 研習重點

#### 第 1 節：現代化安裝與設定
- <strong>優先概念</strong>: 
  - FoundryLocalManager SDK 整合
  - 自動探索服務與健康狀態監控
  - 依環境設定模式
  - 正式環境部署考量

#### 第 2 節：進階多代理系統
- <strong>優先概念</strong>: 
  - 使用專業代理的協調器模式
  - 檢索、推理與執行代理專業化
  - 用於改進的回饋迴圈機制
  - 效能監控與統計資料追蹤

#### 第 3 節：智慧型模型路由
- <strong>優先概念</strong>: 
  - 以關鍵字為基礎的模型選取演算法
  - 支援多種模型 (一般、推理、程式碼、創意)
  - 以環境變數設定，提升彈性
  - 服務健康狀態檢查與錯誤處理

#### 第 4 節：可供正式環境使用的實作
- <strong>優先概念</strong>: 
  - 完整的錯誤處理與後援機制
  - 要求監控與效能追蹤
  - 附有基準測試的互動式 Jupyter Notebook 範例
  - 與現有應用程式的整合模式

### 自我評量問題

1. 現代化的 FoundryLocalManager 方法與手動 REST 呼叫有何不同？
2. 說明協調器模式，以及它如何協調專業代理。
3. 智慧型路由器如何根據查詢內容選取適當模型？
4. 可供正式環境使用的 AI 代理系統有哪些重要元件？
5. 如何為 Foundry Local 服務實作完整的健康狀態監控？
6. 比較現代化方法與傳統實作模式的優點。

### 實作練習

1. **設定現代 SDK**: 使用自動服務探索設定 FoundryLocalManager (30 分鐘)
2. <strong>多代理系統</strong>: 執行進階協調器與專業代理 (30 分鐘)
3. <strong>智慧型路由</strong>: 使用不同查詢類型測試模型路由器 (30 分鐘)
4. <strong>互動式探索</strong>: 使用 Jupyter Notebook 探索進階功能 (45 分鐘)
5. <strong>正式環境部署</strong>: 實作監控與錯誤處理模式 (30 分鐘)
6. <strong>混合式整合</strong>: 設定 Azure AI Foundry 後援情境 (30 分鐘)


## 時間分配指南

請依據選擇的主題和實作活動安排時間。本儲存庫
並未提供課程與工作坊合計時間的驗證數據。

| 活動 | 建議重點 |
|----------|-----------------|
| 核心教材 | 閱讀符合您學習目標的模組。 |
| 實作練習 | 根據您可使用的執行環境和硬體選擇練習。 |
| 自我評量 | 使用各節之後的問題檢查您的理解程度。 |
| 迷你專案 | 將一項或多項課程概念應用於小型實作專案。 |

### 選擇學習範圍

**若要快速入門:**
- 閱讀簡介，並從模組 01–03 選擇核心概念。
- 完成一項可在您目前環境中執行的練習。

**若要概覽課程:**
- 依序學習模組 01–08 的學習目標。
- 根據您的興趣選擇實作練習和迷你專案。

**若要深入練習:**
- 除了模組課程外，還可完成選用範例和 Notebook。
- 如適用，請納入 Workshop 或 WorkshopForAgentic 素材。

## 重要資源

以下精選資源最能善用您有限的學習時間：

### 必讀文件
- [ONNX Runtime 入門](https://onnxruntime.ai/docs/get-started/with-python.html) - 最有效率的模型最佳化工具
- [Ollama 快速入門](https://github.com/ollama/ollama#get-started) - 在本機部署 SLM 的最快方式
- [Microsoft Phi 模型](https://ai.azure.com/explore/models?q=phi) - 瀏覽目前的 Phi 模型目錄
- [OpenVINO 文件](https://docs.openvino.ai/2025/index.html) - Intel 的完整最佳化工具組
- [適用於 VS Code 的 AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/overview) - 整合式 EdgeAI 開發環境
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - Windows 專用的 EdgeAI 開發平台

### 節省時間的工具
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - 快速存取及部署模型
- [Gradio](https://www.gradio.app/docs/interface) - 快速開發 AI 示範介面
- [Microsoft Olive](https://github.com/microsoft/Olive) - 簡化模型最佳化流程
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - 高效率的 CPU 推論
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - 神經網路壓縮架構
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - 大型語言模型部署工具組

## 進度追蹤範本

使用此範本追蹤你的學習進度：

| 模組 | 完成日期 | 花費時數 | 重要心得 |
|--------|----------------|-------------|---------------|
| 模組 0：EdgeAI 簡介 | | | |
| 模組 1：EdgeAI 基礎概念 | | | |
| 模組 2：SLM 基礎 | | | |
| 模組 3：SLM 部署 | | | |
| 模組 4：模型最佳化 | | | |
| 模組 5：SLMOps | | | |
| 模組 6：AI 代理程式 | | | |
| 模組 7：開發工具 | | | |
| 工作坊：實作學習 | | | |
| 模組 8：Foundry Local 工具組 | | | |
| 實作練習 | | | |
| 迷你專案 | | | |

## 迷你專案構想

考慮完成下列其中一個專案，練習 EdgeAI 概念 (每個專案預計需時 2 到 4 小時):

### 初階專案 (每個專案需時 2 到 3 小時)
1. **Edge 文字助理**: 使用小型語言模型建立簡易的離線文字補全工具
2. <strong>模型比較儀表板</strong>: 建立基本視覺化介面，比較不同 SLM 的效能指標
3. <strong>最佳化實驗</strong>: 測量不同量化等級對相同基礎模型的影響

### 中階專案 (每個專案需時 3 到 4 小時)
4. **AI Toolkit 工作流程**: 使用 VS Code AI Toolkit 從頭到尾最佳化並部署模型
5. **Windows AI Foundry 應用程式**: 使用 Phi Silica API 和 NPU 最佳化建立 Windows 應用程式
6. <strong>跨平台部署</strong>: 在 Windows 上部署相同的最佳化模型 (使用 OpenVINO) 以及行動裝置 (使用 .NET MAUI)
7. <strong>函式呼叫代理程式</strong>: 為 Edge 情境建置具備函式呼叫能力的 AI 代理程式

### 進階整合專案 (每個專案需時 4 到 5 小時)
8. **OpenVINO 最佳化管線**: 使用 NNCF 和 GenAI 工具組實作完整的模型最佳化流程
9. **SLMOps 管線**: 實作完整的模型生命週期，涵蓋從訓練到 Edge 部署
10. **多模型 Edge 系統**: 在 Edge 硬體上部署多個協同運作的專用模型
11. **MCP 整合系統**: 使用 Model Context Protocol 建置可與工具互動的代理式系統

## 參考資料

- Microsoft Learn (Foundry Local)
  - 概觀： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - 開始使用： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - CLI 參考： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - 與推論 SDK 整合： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Open WebUI 使用指南： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - 編譯 Hugging Face 模型： https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - 概觀： https://learn.microsoft.com/en-us/azure/ai-foundry/
  - 代理程式 (概觀): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- 最佳化與推論工具
  - Microsoft Olive (文件): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (入門指南): https://onnxruntime.ai/docs/get-started/with-python.html
  - ONNX Runtime Olive 整合： https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (文件): https://docs.openvino.ai/2025/index.html
  - Apple MLX (文件): https://ml-explore.github.io/mlx/build/html/index.html
- 部署架構與模型
  - Llama.cpp： https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers： https://huggingface.co/docs/transformers/index
  - vLLM (文件): https://docs.vllm.ai/
  - Ollama (快速入門): https://github.com/ollama/ollama#get-started
- 開發人員工具 (Windows 和 VS Code)
  - 適用於 VS Code 的 AI Toolkit： https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (概觀): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## 學習社群

加入討論，並與其他學習者交流：
- 在以下專案的 GitHub 討論區 [EdgeAI for Beginners 存放庫](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## 結語

EdgeAI 將 AI 功能帶到使用這些功能的裝置和服務附近。本指南將協助你打好基礎、透過精選範例進行練習，並依照自己的步調探索進階主題。

本課程刻意保持精簡，聚焦於最重要的概念，讓你無須投入過多時間，就能迅速累積寶貴的專業知識。請記得，動手練習，即使只是簡單的範例，也是鞏固所學的關鍵。

祝你學習愉快!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->