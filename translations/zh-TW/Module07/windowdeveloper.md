# Windows Edge AI 開發指南

## 簡介

歡迎使用 Windows Edge AI 開發指南！本指南將全面引導您使用 Microsoft 的 Windows AI Foundry 平台，建置善用裝置端 AI 強大功能的智慧型應用程式。本指南專為 Windows 開發人員設計，協助您將尖端 Edge AI 功能整合至應用程式，同時充分運用各種 Windows 硬體加速功能。

### Windows AI 的優勢

Windows AI Foundry 是一個統一、可靠且安全的平台，支援完整的 AI 開發者生命週期，從模型選擇與微調，到 CPU、GPU、NPU 及混合雲端架構上的最佳化與部署皆涵蓋在內。此平台提供以下功能，讓 AI 開發更加普及：

- <strong>硬體抽象化</strong>: 可在 AMD、Intel、NVIDIA 和 Qualcomm 晶片上順暢部署
- <strong>裝置端智慧</strong>: 完全在本機硬體上執行，保護隱私的 AI
- <strong>效能最佳化</strong>: 針對 Windows 硬體組態預先最佳化的模型
- <strong>適用於企業</strong>: 企業級安全性與合規性功能

### Windows ML 
Windows Machine Learning (ML) 可讓 C#、C++ 與 Python 開發人員透過 ONNX Runtime，在 Windows 電腦上於本機執行 ONNX AI 模型，並自動管理不同硬體的執行提供者 (CPU、GPU、NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) 可搭配 PyTorch、Tensorflow/Keras、TFLite、scikit-learn 及其他架構的模型使用。


![WindowsML 示意圖：ONNX 模型經由 Windows ML 執行，接著使用 NPU、GPU 和 CPU。](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML 提供 Windows 全系統共用的 ONNX Runtime 複本，並可動態下載執行提供者 (EP).

### 為什麼選擇 Windows 進行 Edge AI 開發？

<strong>廣泛支援各種硬體</strong>
Windows ML 可在整個 Windows 生態系統中自動最佳化硬體，確保 AI 應用程式不論底層晶片架構為何，都能發揮最佳效能。

**整合式 AI 執行階段**
內建的 Windows ML 推論引擎免除複雜的設定需求，讓開發人員能專注於應用程式邏輯，而非基礎架構問題。

**針對 Copilot+ PC 進行最佳化**
專為新一代 Windows 裝置設計的 API，這些裝置配備專用神經網路處理器 (NPU) 提供出色的每瓦效能。

<strong>開發人員生態系統</strong>
提供豐富的工具，包括 Visual Studio 整合、完整的文件及範例應用程式，協助加快開發週期。

## 學習目標

完成本 Windows Edge AI 開發指南後，您將掌握在 Windows 平台上建置可投入正式環境的 AI 應用程式所需的核心技能。

### 核心技術能力

**精通 Windows AI Foundry**
- 了解 Windows AI Foundry 平台的架構與元件
- 熟悉 Windows 生態系統中的完整 AI 開發生命週期
- 為裝置端 AI 應用程式實作安全性最佳實務
- 針對不同 Windows 硬體組態最佳化應用程式

**API 整合專業知識**
- 精通適用於文字、視覺及多模態應用程式的 Windows AI API
- 整合 Phi Silica 語言模型，以進行文字生成與推理
- 使用內建影像處理 API 部署電腦視覺功能
- 使用 LoRA 自訂預先訓練的模型 (低秩適應) 技術

**Foundry Local 實作**
- 使用 Foundry Local CLI 瀏覽、評估及部署開放原始碼語言模型
- 了解本機部署的模型最佳化與量化
- 實作不需網際網路連線即可運作的離線 AI 功能
- 在正式環境中管理模型生命週期與更新

**Windows ML 部署**
- 使用 Windows ML 將自訂 ONNX 模型導入 Windows 應用程式
- 善用 CPU、GPU 和 NPU 架構的自動硬體加速
- 以最佳資源使用率實作即時推論
- 為各種 Windows 裝置類別設計可擴充的 AI 應用程式

### 應用程式開發技能

**跨平台 Windows 開發**
- 使用 .NET MAUI 建置 AI 驅動的應用程式，部署至各種 Windows 裝置
- 將 AI 功能整合至 Win32、UWP 和漸進式 Web 應用程式
- 實作能配合 AI 處理狀態調整的回應式 UI 設計
- 以完善的使用者體驗模式處理非同步 AI 作業

<strong>效能最佳化</strong>
- 分析並最佳化不同硬體組態上的 AI 推論效能
- 為大型語言模型實作有效率的記憶體管理
- 設計能依可用硬體功能妥善調整效能的應用程式
- 為常用的 AI 作業套用快取策略

<strong>正式環境就緒</strong>
- 實作完整的錯誤處理與備援機制
- 為 AI 應用程式效能設計遙測與監控
- 為本機 AI 模型的儲存與執行套用安全性最佳實務
- 為企業與消費者應用程式規劃部署策略

### 商業與策略理解

**AI 應用程式架構**
- 設計可在本機與雲端 AI 處理之間取得最佳平衡的混合式架構
- 評估模型大小、準確度與推論速度之間的取捨
- 規劃能維護隱私並提供智慧功能的資料流程架構
- 實作可隨使用者需求擴充且符合成本效益的 AI 解決方案

<strong>市場定位</strong>
- 了解 Windows 原生 AI 應用程式的競爭優勢
- 找出裝置端 AI 能提供更佳使用者體驗的應用情境
- 為 AI 強化的 Windows 應用程式制定上市策略
- 讓應用程式善用 Windows 生態系統的優勢

## Windows App SDK AI 範例

Windows App SDK 提供完整的範例，展示如何在多種架構與部署情境中整合 AI。這些範例是了解 Windows AI 開發模式的重要參考。

### Windows AI Foundry 範例

| 範例 | 架構 | 重點領域 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API 整合 | 完整的 WinUI 應用程式，示範 Windows AI API、ARM64 最佳化及封裝部署 |

**主要技術:**
- Windows AI API
- WinUI 3 架構
- ARM64 平台最佳化
- 相容於 Copilot+ PC
- 封裝應用程式部署

**先決條件:**
- 建議使用搭載 Copilot+ PC 的 Windows 11
- Visual Studio 2022
- ARM64 建置組態
- Windows App SDK 1.8.1 以上版本

### Windows ML 範例

#### C++ 範例

| 範例 | 類型 | 重點領域 | 主要功能 |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | Windows ML 基本功能 | EP 探索、命令列選項、模型編譯 |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | 架構相依部署 | 共用執行階段、較小的部署大小 |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | 獨立部署 | 獨立部署，不需執行階段相依項目 |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | 程式庫使用方式 | 在共用程式庫中使用 WindowsML、記憶體管理 |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 示範 | ResNet 教學課程 | 模型轉換、EP 編譯、Build 2025 教學課程 |

#### C# 範例

<strong>主控台應用程式</strong>

| 範例 | 類型 | 重點領域 | 主要功能 |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 主控台應用程式 | 基本 C# 整合 | 使用共用輔助程式、命令列介面 |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 示範 | ResNet 教學課程 | 模型轉換、EP 編譯、Build 2025 教學課程 |

**GUI 應用程式**

| 範例 | 架構 | 重點領域 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | 桌面 GUI | 使用 WPF 介面進行影像分類 |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | 傳統 GUI | 使用 Windows Forms 進行影像分類 |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | 新式 GUI | 使用 WinUI 3 介面進行影像分類 |

#### Python 範例

| 範例 | 語言 | 重點領域 | 主要功能 |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | 影像分類 | WinML Python 繫結、批次影像處理 |

### 範例的先決條件

**系統需求:**
- 執行 24H2 版 Windows 11 的電腦 (組建 26100) 或更新版本
- 安裝含 C++ 和 .NET 工作負載的 Visual Studio 2022
- Windows App SDK 1.8.1 或更新版本
- 在 x64 和 ARM64 裝置上執行 Python 範例需使用 Python 3.10-3.13

**Windows AI Foundry 特定需求:**
- 建議使用 Copilot+ PC，以獲得最佳效能
- Windows AI 範例需採用 ARM64 建置組態
- 必須具備套件識別 (不再支援未封裝的應用程式)

### 常見範例工作流程

大多數 Windows ML 範例都遵循以下標準模式：

1. <strong>初始化環境</strong> - 建立 ONNX Runtime 環境
2. <strong>註冊執行提供者</strong> - 探索並註冊可用的硬體加速器 (CPU、GPU、NPU)
3. <strong>載入模型</strong> - 載入 ONNX 模型，並可選擇針對目標硬體進行編譯
4. <strong>預先處理輸入</strong> - 將影像/資料轉換成模型輸入格式
5. <strong>執行推論</strong> - 執行模型並取得預測結果
6. <strong>處理結果</strong> - 套用 softmax 並顯示最高分的預測結果

### 使用的模型檔案

| 模型 | 用途 | 是否隨附 | 備註 |
|-------|---------|----------|-------|
| SqueezeNet | 輕量型影像分類 | ✅ 隨附 | 已預先訓練，可直接使用 |
| ResNet-50 | 高準確度影像分類 | ❌ 需要轉換 | 使用 [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) 進行轉換 |

### 硬體支援

所有範例都會自動偵測並運用可用硬體：
- **CPU** - 支援所有 Windows 裝置
- **GPU** - 自動偵測可用的圖形硬體並進行最佳化
- **NPU** - 利用支援裝置上的神經網路處理器 (Copilot+ PC)

## Windows AI Foundry 平台元件

### 1. Windows AI API

Windows AI API 提供由裝置端模型驅動的即用型 AI 功能，針對 Copilot+ PC 裝置上的效率與效能進行最佳化，且只需極少的設定。

#### 核心 API 類別

**Phi Silica 語言模型**
- 小巧但功能強大的語言模型，可用於文字生成與推理
- 針對即時推論進行最佳化，耗電量極低
- 支援使用 LoRA 技術進行自訂微調
- 與 Windows 語意搜尋及知識擷取整合

**電腦視覺 API**
- **文字辨識 (OCR)**: 以高準確度從影像中擷取文字
- <strong>影像超解析度</strong>: 使用本機 AI 模型放大影像
- <strong>影像分割</strong>: 識別並隔離影像中的特定物件
- <strong>影像描述</strong>: 為視覺內容產生詳細的文字描述
- <strong>物件移除</strong>: 使用 AI 修補技術從影像中移除不需要的物件

<strong>多模態功能</strong>
- <strong>視覺與語言整合</strong>: 結合文字和影像理解能力
- <strong>語意搜尋</strong>: 支援以自然語言查詢多媒體內容
- <strong>知識擷取</strong>: 使用本機資料打造智慧搜尋體驗

### 2. Foundry Local

Foundry Local 讓開發人員能快速存取 Windows Silicon 上可立即使用的開放原始碼語言模型，並可瀏覽、測試、互動及將模型部署至本機應用程式。

#### Foundry Local 範例應用程式

此 [Foundry Local 存放庫](https://github.com/microsoft/Foundry-Local/tree/main/samples) 提供多種程式語言與架構的完整範例，展示各種整合模式與應用情境。

| 範例 | 語言/架構 | 重點領域 | 主要功能 |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG 實作 | 整合 Semantic Kernel、Qdrant 向量儲存、JINA 嵌入、文件匯入、串流聊天 |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | 桌面聊天應用程式 | 跨平台聊天、本機與/雲端模型切換、OpenAI SDK 整合、即時串流 |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | 基本整合 | 簡易 SDK 使用方式、模型初始化、基本聊天功能 |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | 基本整合 | Python SDK 使用方式、串流回應、相容於 OpenAI 的 API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | 系統整合 | 低階 SDK 使用方式、非同步作業、reqwest HTTP 用戶端 |

#### 依應用情境分類的範例

**RAG (檢索增強生成)**
- **dotNET/rag**: 使用 Semantic Kernel、Qdrant 向量資料庫及 JINA 嵌入的完整 RAG 實作
- <strong>架構</strong>: 文件匯入 → 文字分塊 → 向量嵌入 → 相似度搜尋 → 根據情境提供回應
- <strong>技術</strong>: Microsoft.SemanticKernel、Qdrant.Client、BERT ONNX 嵌入、串流聊天完成

<strong>桌面應用程式</strong>
- **electron/foundry-chat**: 可在本機與/雲端模型之間切換的正式環境就緒聊天應用程式
- <strong>功能</strong>: 模型選取器、串流回應、錯誤處理、跨平台部署
- <strong>架構</strong>: Electron 主程序、IPC 通訊、安全的預先載入指令碼

**SDK 整合範例**
- **JavaScript (Node.js)**: 基本模型互動與串流回應
- **Python**: 使用相容於 OpenAI 的 API，並搭配非同步串流
- **Rust**: 使用 reqwest 和 tokio 進行低階整合與非同步作業

#### Foundry Local 範例的先決條件

**系統需求:**
- 已安裝 Foundry Local 的 Windows 11
- JavaScript 需使用 Node.js v16+/Electron 範例
- C# 需使用 .NET 8.0+# 範例
- Python 範例需使用 Python 3.10+
- Rust 範例需使用 Rust 1.70+

**安裝:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### 特定範例的設定

**dotNET RAG 範例:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Electron 聊天範例:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Rust 範例:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### 主要功能

<strong>模型目錄</strong>
- 豐富且經過預先最佳化的開放原始碼模型集合
- 針對 CPU、GPU 和 NPU 最佳化的模型，可立即部署
- 支援熱門模型系列，包括 Llama、Mistral、Phi，以及專門領域模型

**CLI 整合**
- 用於模型管理和部署的命令列介面
- 自動化最佳化和量化工作流程
- 與熱門開發環境和 CI/CD 管線整合

<strong>本機部署</strong>
- 完全離線運作，不依賴雲端
- 支援自訂模型格式和設定
- 透過自動硬體最佳化有效率地提供模型服務

### 3. Windows ML

Windows ML 是 Windows 上的核心 AI 平台和整合式推論執行階段，讓開發人員能在廣泛的 Windows 硬體生態系統中有效率地部署自訂模型。

#### 架構優勢

<strong>通用硬體支援</strong>
- 自動針對 AMD、Intel、NVIDIA 和 Qualcomm 晶片最佳化
- 支援 CPU、GPU 和 NPU 執行，並可透明切換
- 硬體抽象層可免除平台專屬的最佳化工作

<strong>模型彈性</strong>
- 支援 ONNX 模型格式，並可自熱門架構自動轉換
- 以正式環境等級的效能部署自訂模型
- 與現有 Windows 應用程式架構整合

<strong>企業整合</strong>
- 相容於 Windows 安全性和法規遵循架構
- 支援企業部署和管理工具
- 與 Windows 裝置管理和監控系統整合

## 開發工作流程

### 階段 1：環境設定與工具組態

<strong>準備開發環境</strong>
1. 安裝包含 C++ 和 .NET 工作負載的 Visual Studio 2022
2. 安裝 Windows App SDK 1.8.1 或更新版本
3. 設定 Windows AI Foundry CLI 工具
4. 設定 Visual Studio Code 的 AI Toolkit 擴充功能
5. 準備效能分析和監控工具
6. 確保 ARM64 組建組態，以針對 Copilot+ PC 進行最佳化

<strong>範例存放庫設定</strong>
1. 複製 [Windows App SDK Samples 存放庫](https://github.com/microsoft/WindowsAppSDK-Samples)
2. 瀏覽至 `Samples/WindowsAIFoundry/cs-winui` 以查看 Windows AI API 範例
3. 瀏覽至 `Samples/WindowsML` 以查看完整的 Windows ML 範例
4. 檢閱 [組建需求](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) 以確認適用於目標平台的需求

**探索 AI Dev Gallery**
- 探索範例應用程式和參考實作
- 透過互動式示範測試 Windows AI API
- 檢閱原始程式碼，了解最佳做法和模式
- 找出適合特定使用情境的範例

### 階段 2：模型選取與整合

<strong>需求分析</strong>
- 定義 AI 功能的功能需求
- 設定效能限制和最佳化目標
- 評估隱私權和安全性需求
- 規劃部署架構和擴充策略

<strong>模型評估</strong>
- 使用 Foundry Local 測試適用於您使用情境的開放原始碼模型
- 根據自訂模型需求評測 Windows AI API
- 評估模型大小、準確度和推論速度之間的取捨
- 以選定的模型製作整合方式的原型

### 階段 3：應用程式開發

<strong>核心整合</strong>
- 實作 Windows AI API 整合，並妥善處理錯誤
- 設計可配合 AI 處理工作流程的使用者介面
- 為模型推論實作快取和最佳化策略
- 新增遙測和監控，以追蹤 AI 作業效能

<strong>測試與驗證</strong>
- 在不同的 Windows 硬體組態上測試應用程式
- 在各種負載條件下驗證效能指標
- 為 AI 功能實作自動化測試，確保其可靠性
- 針對 AI 增強功能進行使用者體驗測試

### 階段 4：最佳化與部署

<strong>效能最佳化</strong>
- 分析應用程式在各種目標硬體組態上的效能
- 最佳化記憶體用量和模型載入策略
- 根據可用硬體功能實作自適應行為
- 針對不同的效能情境微調使用者體驗

<strong>正式環境部署</strong>
- 將應用程式連同必要的 AI 模型相依項目封裝
- 為模型和應用程式邏輯實作更新機制
- 為正式環境設定監控和分析
- 規劃企業和消費者部署的推出策略

## 實際實作範例

### 範例 1：智慧文件處理應用程式

建置 Windows 應用程式，運用多項 AI 功能處理文件：

**使用的技術:**
- 使用 Phi Silica 摘要文件並回答問題
- 使用 OCR API 從掃描文件擷取文字
- 使用影像描述 API 分析圖表和示意圖
- 使用自訂 ONNX 模型分類文件

**實作方式:**
- 設計可插接 AI 元件的模組化架構
- 為大型文件批次實作非同步處理
- 為長時間執行的作業加入進度指示器和取消支援
- 為敏感文件處理提供離線功能

### 範例 2：零售庫存管理系統

為零售應用程式建立 AI 驅動的庫存系統：

**使用的技術:**
- 使用影像分割識別產品
- 使用自訂視覺模型分類品牌和類別
- 使用 Foundry Local 部署專用零售語言模型
- 與現有 POS 和庫存系統整合

**實作方式:**
- 建置相機整合功能，以即時掃描產品
- 實作條碼和視覺產品辨識
- 使用本機語言模型新增自然語言庫存查詢
- 設計可供多家門市部署的可擴充架構

### 範例 3：醫療文件助理

開發保護隱私的醫療文件工具：

**使用的技術:**
- 使用 Phi Silica 產生醫療紀錄並提供臨床決策支援
- 使用 OCR 將手寫醫療紀錄數位化
- 透過 Windows ML 部署自訂醫療語言模型
- 使用本機向量儲存體擷取醫療知識

**實作方式:**
- 確保完全離線運作，以保護病患隱私
- 實作醫療術語驗證和建議功能
- 新增稽核記錄以符合法規要求
- 設計與現有電子健康紀錄系統的整合

## 效能最佳化策略

### 硬體感知開發

**NPU 最佳化**
- 設計應用程式以運用 Copilot+ PC 上的 NPU 功能
- 實作平順的 GPU 備援/在沒有 NPU 的裝置上改用 CPU
- 針對 NPU 專用加速最佳化模型格式
- 監控 NPU 使用率和熱特性

<strong>記憶體管理</strong>
- 實作有效率的模型載入和快取策略
- 對大型模型使用記憶體對應，以縮短啟動時間
- 為資源受限的裝置設計節省記憶體的應用程式
- 實作模型量化以最佳化記憶體使用

<strong>電池效率</strong>
- 最佳化 AI 作業，以盡可能降低耗電量
- 根據電池狀態實作自適應處理
- 為持續執行的 AI 作業設計有效率的背景處理
- 使用電源分析工具最佳化能源使用

### 擴充性考量

<strong>多執行緒</strong>
- 為並行處理設計具執行緒安全性的 AI 作業
- 在可用核心之間有效率地分配工作
- 使用 async/await 模式，以非封鎖方式執行 AI 作業
- 針對不同硬體組態規劃執行緒集區最佳化

<strong>快取策略</strong>
- 為常用的 AI 作業實作智慧型快取
- 為模型更新設計快取失效策略
- 為成本高昂的前置處理作業使用持續性快取
- 為多使用者情境實作分散式快取

## 安全性和隱私權最佳做法

### 資料保護

<strong>本機處理</strong>
- 確保敏感資料絕不離開本機裝置
- 為 AI 模型和暫存資料實作安全儲存
- 使用 Windows 安全性功能為應用程式建立沙箱
- 為儲存的模型和中間處理結果加密

<strong>模型安全性</strong>
- 載入和執行前驗證模型完整性
- 實作安全的模型更新機制
- 使用已簽署的模型以防止遭到竄改
- 為模型檔案和組態套用存取控制

### 法規遵循考量

<strong>法規遵循</strong>
- 設計應用程式以符合 GDPR、HIPAA 和其他法規要求
- 為 AI 決策流程實作稽核記錄
- 為 AI 產生的結果提供透明度功能
- 讓使用者能控制 AI 資料處理

<strong>企業安全性</strong>
- 與 Windows 企業安全性原則整合
- 支援透過企業管理工具進行受管理部署
- 為 AI 功能實作以角色為基礎的存取控制
- 為 AI 功能提供系統管理控制項

## 疑難排解與偵錯

### 常見開發挑戰

<strong>組建組態問題</strong>
- 確保 Windows AI API 範例使用 ARM64 平台組態
- 確認 Windows App SDK 版本相容性 (需要 1.8.1+)
- 確認已正確設定套件識別 (Windows AI API 必要條件)
- 確認組建工具支援目標架構版本

<strong>模型載入問題</strong>
- 驗證 ONNX 模型是否與 Windows ML 相容
- 檢查模型檔案完整性和格式需求
- 確認特定模型的硬體功能需求
- 偵錯模型載入期間的記憶體配置問題
- 確保已註冊硬體加速的執行提供者

<strong>部署模式考量</strong>
- <strong>獨立模式</strong>: 完全支援，但部署大小較大
- <strong>架構相依模式</strong>: 佔用空間較小，但需要共用執行階段
- <strong>未封裝的應用程式</strong>: Windows AI API 已不再支援
- 使用 `dotnet run -p:Platform=ARM64 -p:SelfContained=true` 進行獨立 ARM64 部署

<strong>效能問題</strong>
- 分析應用程式在不同硬體組態上的效能
- 找出 AI 處理管線中的瓶頸
- 最佳化資料前置處理和後置處理作業
- 實作效能監控和警示

<strong>整合困難</strong>
- 妥善處理錯誤並偵錯 API 整合問題
- 驗證輸入資料格式和前置處理需求
- 徹底測試邊界案例和錯誤狀況
- 實作完整記錄，以偵錯正式環境問題

### 偵錯工具和技巧

**Visual Studio 整合**
- 使用 AI Toolkit 偵錯工具分析模型執行
- 為 AI 作業實作效能分析
- 妥善處理例外狀況，以偵錯非同步 AI 作業
- 使用記憶體分析工具進行最佳化

**Windows AI Foundry 工具**
- 運用 Foundry Local CLI 測試和驗證模型
- 使用 Windows AI API 測試工具驗證整合
- 為 AI 作業監控實作自訂記錄
- 建立自動化測試，確保 AI 功能可靠

## 讓應用程式面向未來

### 新興技術

<strong>次世代硬體</strong>
- 設計應用程式以運用未來的 NPU 功能
- 為模型規模和複雜度增加做好準備
- 為持續演進的硬體實作自適應架構
- 考慮採用量子就緒演算法，以確保未來相容性

**進階 AI 功能**
- 為跨更多資料類型的多模態 AI 整合做好準備
- 規劃多裝置之間的即時協作 AI
- 為聯合式學習功能進行設計
- 考慮邊緣與雲端混合智慧架構

### 持續學習與調適

<strong>模型更新</strong>
- 實作順暢的模型更新機制
- 設計應用程式以適應改良後的模型功能
- 為現有模型規劃回溯相容性
- 實作 A/B 測試，以評估模型效能

<strong>功能演進</strong>
- 設計可支援新 AI 功能的模組化架構
- 規劃整合新興 Windows AI API
- 實作功能旗標，以逐步推出新功能
- 設計可配合增強 AI 功能調整的使用者介面

## 結論

Windows Edge AI 開發代表強大的 AI 功能與穩健、安全且可擴充的 Windows 平台匯聚一體。透過精通 Windows AI Foundry 生態系統，開發人員可以建立提供卓越使用者體驗的智慧型應用程式，同時維持最高標準的隱私權、安全性和效能。

Windows AI API、Foundry Local 和 Windows ML 的組合，為建置新一代智慧型 Windows 應用程式提供了無可比擬的基礎。隨著 AI 持續演進，Windows 平台可確保您的應用程式與新興技術同步擴充，同時在多樣化的 Windows 硬體生態系統中維持相容性和效能。

無論您正在建置消費者應用程式、企業解決方案或專業產業工具，Windows Edge AI 開發都能讓您打造智慧、靈敏且深度整合的體驗，充分發揮現代 Windows 裝置的全部潛力。

## 其他資源

### 文件與學習資源
- [Windows AI Foundry 文件](https://learn.microsoft.com/windows/ai/)
- [Windows AI API 參考資料](https://learn.microsoft.com/windows/ai/apis/)
- [開始使用 Windows AI API 建置應用程式](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local 入門](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML 概觀](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK 系統需求](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Windows App SDK 開發環境設定](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### 範例存放庫和程式碼
- [Windows App SDK 範例 - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK 範例 - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime 推論範例](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples 存放庫](https://github.com/microsoft/WindowsAppSDK-Samples)

### 開發工具
- [Visual Studio Code 的 AI Toolkit](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Windows AI 範例](https://learn.microsoft.com/windows/ai/samples/)
- [模型轉換工具](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### 技術支援
- [Windows ML 文件](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [ONNX Runtime 文件](https://onnxruntime.ai/docs/)
- [Windows App SDK 文件](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [回報問題 - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### 社群與支援
- [Windows 開發人員社群](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry 部落格](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI 訓練](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*本指南將隨著快速發展的 Windows AI 生態系統持續演進。定期更新可確保內容符合最新的平台功能和開發最佳做法.*

[08. 動手使用 Microsoft Foundry Local - 完整開發人員工具組](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->