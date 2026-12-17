# Windows Edge AI 開發指南

## 簡介

歡迎使用 Windows Edge AI 開發指南——這是全面的指南，助你運用 Microsoft Windows AI Foundry 平台的裝置端 AI 強大功能，建構智能應用程式。本指南專為希望將尖端 Edge AI 功能整合至應用程式，同時充分利用各種 Windows 硬件加速功能的 Windows 開發人員而設。

### Windows AI 的優勢

Windows AI Foundry 是一個統一、可靠且安全的平台，支援完整的 AI 開發週期——由模型選擇和微調，到在 CPU、GPU、NPU 及混合雲端架構上進行最佳化和部署。此平台透過提供以下功能，讓更多人能夠參與 AI 開發：

- <strong>硬件抽象</strong>: 可在 AMD、Intel、NVIDIA 和 Qualcomm 晶片上無縫部署
- <strong>裝置端智能</strong>: 完全在本機硬件上執行、保障私隱的 AI
- <strong>最佳化效能</strong>: 已針對 Windows 硬件配置預先最佳化的模型
- <strong>適用於企業</strong>: 具備符合生產級別的安全性和合規功能

### Windows ML 
Windows Machine Learning (ML) 讓 C#、C++ 和 Python 開發人員透過 ONNX Runtime 在 Windows 電腦上本機執行 ONNX AI 模型，並為不同硬件自動管理執行提供者 (CPU、GPU、NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) 可搭配來自 PyTorch、Tensorflow/Keras、TFLite、scikit-learn 及其他框架的模型使用。


![WindowsML 示意圖，展示 ONNX 模型經 Windows ML 處理後傳送至 NPU、GPU 和 CPU。](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML 提供 Windows 全系統共用的 ONNX Runtime 副本，以及動態下載執行提供者的功能 (EP).

### 為何選擇 Windows 開發 Edge AI？

<strong>通用硬件支援</strong>
Windows ML 在整個 Windows 生態系統中提供自動硬件最佳化，確保 AI 應用程式無論底層晶片架構如何，都能發揮最佳效能。

**整合式 AI 執行階段**
內置的 Windows ML 推論引擎免除繁複的設定要求，讓開發人員專注於應用程式邏輯，而非基礎架構問題。

**針對 Copilot+ PC 最佳化**
專為配備專用神經網絡處理器的新一代 Windows 裝置而設計的 API (NPU) 帶來出色的每瓦效能。

<strong>開發人員生態系統</strong>
提供豐富的工具，包括 Visual Studio 整合、全面的文件和範例應用程式，助你加快開發週期。

## 學習目標

完成本 Windows Edge AI 開發指南後，你將掌握在 Windows 平台上建構可供生產環境使用的 AI 應用程式所需的基本技能。

### 核心技術能力

**精通 Windows AI Foundry**
- 了解 Windows AI Foundry 平台的架構和元件
- 掌握 Windows 生態系統中的完整 AI 開發週期
- 為裝置端 AI 應用程式實施安全最佳做法
- 針對不同 Windows 硬件配置最佳化應用程式

**API 整合專業知識**
- 精通用於文字、視覺和多模態應用程式的 Windows AI API
- 整合 Phi Silica 語言模型，以生成文字和進行推理
- 使用內置影像處理 API 部署電腦視覺功能
- 使用 LoRA 自訂預先訓練的模型 (低秩適應) 技術

**實作 Foundry Local**
- 使用 Foundry Local CLI 瀏覽、評估和部署開源語言模型
- 了解本機部署的模型最佳化和量化
- 實作無需互聯網連線即可運作的離線 AI 功能
- 在生產環境中管理模型生命週期和更新

**Windows ML 部署**
- 使用 Windows ML 將自訂 ONNX 模型整合至 Windows 應用程式
- 善用 CPU、GPU 和 NPU 架構的自動硬件加速
- 以最佳資源運用方式實作即時推論
- 為不同類型的 Windows 裝置設計可擴展的 AI 應用程式

### 應用程式開發技能

**跨平台 Windows 開發**
- 使用 .NET MAUI 建構 AI 應用程式，部署至各類 Windows 裝置
- 將 AI 功能整合至 Win32、UWP 和漸進式網頁應用程式
- 實作可因應 AI 處理狀態的自適應 UI 設計
- 採用合適的使用者體驗模式處理非同步 AI 操作

<strong>效能最佳化</strong>
- 分析並最佳化不同硬件配置下的 AI 推論效能
- 為大型語言模型實作有效的記憶體管理
- 設計可按可用硬件功能靈活調整的應用程式
- 為常用 AI 操作套用快取策略

<strong>投入生產環境的準備</strong>
- 實作全面的錯誤處理和後備機制
- 為 AI 應用程式效能設計遙測和監察功能
- 為本機 AI 模型的儲存和執行套用安全最佳做法
- 為企業和消費者應用程式規劃部署策略

### 商業和策略理解

**AI 應用程式架構**
- 設計混合式架構，最佳化本機和雲端 AI 處理之間的配置
- 評估模型大小、準確度和推論速度之間的取捨
- 規劃在保障私隱的同時實現智能功能的資料流架構
- 實作可隨使用者需求擴展且符合成本效益的 AI 解決方案

<strong>市場定位</strong>
- 了解原生 Windows AI 應用程式的競爭優勢
- 識別裝置端 AI 可帶來更佳使用者體驗的應用場景
- 為 AI 增強型 Windows 應用程式制定市場推廣策略
- 定位應用程式，善用 Windows 生態系統的優勢

## Windows App SDK AI 範例

Windows App SDK 提供全面的範例，展示如何在多種框架和部署情境中整合 AI。這些範例是了解 Windows AI 開發模式的重要參考。

### Windows AI Foundry 範例

| 範例 | 框架 | 重點範疇 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Windows AI API 整合 | 完整的 WinUI 應用程式，展示 Windows AI API、ARM64 最佳化和封裝部署 |

**主要技術:**
- Windows AI API
- WinUI 3 框架
- ARM64 平台最佳化
- 兼容 Copilot+ PC
- 封裝應用程式部署

**先決條件:**
- 建議使用配備 Copilot+ PC 的 Windows 11
- Visual Studio 2022
- ARM64 組建配置
- Windows App SDK 1.8.1 或更新版本

### Windows ML 範例

#### C++ 範例

| 範例 | 類型 | 重點範疇 | 主要功能 |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | Windows ML 基礎 | EP 探索、命令列選項、模型編譯 |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | 框架部署 | 共用執行階段、較小的部署佔用空間 |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 主控台應用程式 | 自包含部署 | 獨立部署，不依賴執行階段 |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | 程式庫使用方式 | 在共用程式庫中使用 WindowsML、記憶體管理 |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | 示範 | ResNet 教學課程 | 模型轉換、EP 編譯、Build 2025 教學課程 |

#### C# 範例

<strong>主控台應用程式</strong>

| 範例 | 類型 | 重點範疇 | 主要功能 |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 主控台應用程式 | C 基本# 整合 | 共用輔助程式使用方式、命令列介面 |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | 示範 | ResNet 教學課程 | 模型轉換、EP 編譯、Build 2025 教學課程 |

<strong>圖形介面應用程式</strong>

| 範例 | 框架 | 重點範疇 | 主要功能 |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | 桌面圖形介面 | 使用 WPF 介面進行影像分類 |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | 傳統圖形介面 | 使用 Windows Forms 進行影像分類 |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | 現代化圖形介面 | 使用 WinUI 3 介面進行影像分類 |

#### Python 範例

| 範例 | 語言 | 重點範疇 | 主要功能 |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | 影像分類 | WinML Python 繫結、批次影像處理 |

### 範例先決條件

**系統要求:**
- 執行 24H2 版本的 Windows 11 電腦 (組建 26100) 或更新版本
- 已安裝 C++ 和 .NET 工作負載的 Visual Studio 2022
- Windows App SDK 1.8.1 或更新版本
- 在 x64 和 ARM64 裝置上執行 Python 範例需使用 Python 3.10-3.13

**Windows AI Foundry 特定要求:**
- 建議使用 Copilot+ PC，以獲得最佳效能
- Windows AI 範例需使用 ARM64 組建配置
- 必須具備套件識別 (不再支援未封裝的應用程式)

### 常見範例工作流程

大部分 Windows ML 範例都遵循以下標準模式：

1. <strong>初始化環境</strong> - 建立 ONNX Runtime 環境
2. <strong>註冊執行提供者</strong> - 探索並註冊可用的硬件加速器 (CPU、GPU、NPU)
3. <strong>載入模型</strong> - 載入 ONNX 模型，並可選擇針對目標硬件進行編譯
4. <strong>預先處理輸入</strong> - 將影像/資料轉換為模型輸入格式
5. <strong>執行推論</strong> - 執行模型並取得預測結果
6. <strong>處理結果</strong> - 套用 softmax 並顯示排名最高的預測結果

### 使用的模型檔案

| 模型 | 用途 | 是否隨附 | 備註 |
|-------|---------|----------|-------|
| SqueezeNet | 輕量級影像分類 | ✅ 已隨附 | 已預先訓練，可立即使用 |
| ResNet-50 | 高準確度影像分類 | ❌ 需要轉換 | 使用 [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) 進行轉換 |

### 硬件支援

所有範例都會自動偵測並使用可用硬件：
- **CPU** - 支援所有 Windows 裝置
- **GPU** - 自動偵測並最佳化可用的圖形硬件
- **NPU** - 善用受支援裝置上的神經網絡處理器 (Copilot+ PC)

## Windows AI Foundry 平台元件

### 1. Windows AI API

Windows AI API 提供由裝置端模型驅動、可即時使用的 AI 功能，並針對 Copilot+ PC 裝置的效率和效能進行最佳化，所需設定極少。

#### 核心 API 類別

**Phi Silica 語言模型**
- 小巧而強大的語言模型，可用於文字生成和推理
- 針對即時推論進行最佳化，耗電量極低
- 支援使用 LoRA 技術進行自訂微調
- 整合 Windows 語意搜尋和知識擷取

**電腦視覺 API**
- **文字辨識 (OCR)**: 從影像中準確擷取文字
- <strong>影像超解像</strong>: 使用本機 AI 模型放大影像
- <strong>影像分割</strong>: 識別並分離影像中的特定物件
- <strong>影像描述</strong>: 為視覺內容生成詳細的文字描述
- <strong>物件移除</strong>: 使用 AI 修補技術從影像中移除不需要的物件

<strong>多模態功能</strong>
- <strong>視覺與語言整合</strong>: 結合文字和影像理解能力
- <strong>語意搜尋</strong>: 支援以自然語言查詢多媒體內容
- <strong>知識擷取</strong>: 使用本機資料建立智能搜尋體驗

### 2. Foundry Local

Foundry Local 讓開發人員可快速使用 Windows Silicon 上可即時使用的開源語言模型，並可瀏覽、測試、互動和部署模型至本機應用程式。

#### Foundry Local 範例應用程式

「 [Foundry Local 存放庫](https://github.com/microsoft/Foundry-Local/tree/main/samples) 」提供適用於多種程式語言和框架的全面範例，展示各種整合模式和應用場景。

| 範例 | 語言/框架 | 重點範疇 | 主要功能 |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | RAG 實作 | 整合 Semantic Kernel、Qdrant 向量儲存、JINA 嵌入、文件擷取、串流聊天 |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | 桌面聊天應用程式 | 跨平台聊天、本機/雲端模型切換、OpenAI SDK 整合、即時串流 |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | 基本整合 | 簡易 SDK 使用方式、模型初始化、基本聊天功能 |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | 基本整合 | Python SDK 使用方式、串流回應、兼容 OpenAI 的 API |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | 系統整合 | 低階 SDK 使用方式、非同步操作、reqwest HTTP 用戶端 |

#### 按應用場景分類的範例

**RAG (檢索增強生成)**
- **dotNET/rag**: 使用 Semantic Kernel、Qdrant 向量資料庫和 JINA 嵌入的完整 RAG 實作
- <strong>架構</strong>: 文件擷取 → 文字分塊 → 向量嵌入 → 相似度搜尋 → 知情境回應
- <strong>技術</strong>: Microsoft.SemanticKernel、Qdrant.Client、BERT ONNX 嵌入、串流聊天完成

<strong>桌面應用程式</strong>
- **electron/foundry-chat**: 適用於生產環境的聊天應用程式，支援本機/雲端模型切換
- <strong>功能</strong>: 模型選擇器、串流回應、錯誤處理、跨平台部署
- <strong>架構</strong>: Electron 主程序、IPC 通訊、安全的預載指令碼

**SDK 整合範例**
- **JavaScript (Node.js)**: 基本模型互動和串流回應
- **Python**: 使用兼容 OpenAI 的 API 及非同步串流
- **Rust**: 使用 reqwest 和 tokio 進行低階整合及非同步操作

#### Foundry Local 範例的先決條件

**系統要求:**
- 已安裝 Foundry Local 的 Windows 11
- JavaScript 範例需要 Node.js v16 或以上版本/Electron 範例
- .NET 8.0 或以上版本，適用於 C# 範例
- Python 範例需要 Python 3.10 或以上版本
- Rust 範例需要 Rust 1.70 或以上版本

**安裝:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### 個別範例的設定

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
- 全面收錄經預先最佳化的開源模型
- 針對 CPU、GPU 和 NPU 最佳化的模型，可即時部署
- 支援熱門模型系列，包括 Llama、Mistral、Phi，以及專門領域模型

**CLI 整合**
- 用於模型管理和部署的命令列介面
- 自動化最佳化和量化工作流程
- 與熱門開發環境及 CI/CD 管道整合

<strong>本機部署</strong>
- 完全離線運作，無須依賴雲端
- 支援自訂模型格式和設定
- 透過自動硬件最佳化，高效提供模型服務

### 3. Windows ML

Windows ML 是 Windows 上的核心 AI 平台和整合式推論執行階段，讓開發人員能夠在廣泛的 Windows 硬件生態系統中高效部署自訂模型。

#### 架構優勢

<strong>通用硬件支援</strong>
- 自動為 AMD、Intel、NVIDIA 和 Qualcomm 晶片最佳化
- 支援 CPU、GPU 和 NPU 執行，並可無縫切換
- 硬件抽象層可免除平台專屬的最佳化工作

<strong>模型靈活性</strong>
- 支援 ONNX 模型格式，並可從熱門架構自動轉換
- 以適合正式環境的效能部署自訂模型
- 與現有 Windows 應用程式架構整合

<strong>企業整合</strong>
- 兼容 Windows 安全性和合規性架構
- 支援企業部署和管理工具
- 與 Windows 裝置管理及監察系統整合

## 開發工作流程

### 階段 1：環境設定和工具配置

<strong>準備開發環境</strong>
1. 安裝 Visual Studio 2022，並選取 C++ 和 .NET 工作負載
2. 安裝 Windows App SDK 1.8.1 或更新版本
3. 配置 Windows AI Foundry CLI 工具
4. 為 Visual Studio Code 設定 AI Toolkit 擴充功能
5. 配置效能分析和監察工具
6. 確保使用 ARM64 組建配置，以便在 Copilot+ PC 上最佳化

<strong>設定範例儲存庫</strong>
1. 複製 [Windows App SDK Samples 儲存庫](https://github.com/microsoft/WindowsAppSDK-Samples)
2. 前往 `Samples/WindowsAIFoundry/cs-winui` 查看 Windows AI API 範例
3. 前往 `Samples/WindowsML` 查看完整的 Windows ML 範例
4. 查看 [組建需求](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) 以了解目標平台的要求

**探索 AI Dev Gallery**
- 探索範例應用程式和參考實作
- 透過互動示範測試 Windows AI API
- 參考原始程式碼中的最佳做法和模式
- 找出適合你特定用途的範例

### 階段 2：模型選擇和整合

<strong>需求分析</strong>
- 定義 AI 功能的功能需求
- 訂定效能限制和最佳化目標
- 評估私隱和安全性需求
- 規劃部署架構和擴展策略

<strong>模型評估</strong>
- 使用 Foundry Local 測試適用於你用途的開源模型
- 根據自訂模型需求，評測 Windows AI API
- 評估模型大小、準確度和推論速度之間的取捨
- 以選定的模型試作整合方案

### 階段 3：應用程式開發

<strong>核心整合</strong>
- 整合 Windows AI API，並妥善處理錯誤
- 設計可配合 AI 處理工作流程的使用者介面
- 為模型推論實作快取和最佳化策略
- 加入遙測和監察，以追蹤 AI 操作效能

<strong>測試和驗證</strong>
- 在不同 Windows 硬件配置上測試應用程式
- 在不同負載情況下驗證效能指標
- 為 AI 功能實作自動化測試，確保可靠性
- 針對 AI 增強功能進行使用者體驗測試

### 階段 4：最佳化和部署

<strong>效能最佳化</strong>
- 分析應用程式在目標硬件配置上的效能
- 最佳化記憶體使用量和模型載入策略
- 根據可用硬件功能實作自適應行為
- 針對不同效能情況微調使用者體驗

<strong>正式環境部署</strong>
- 將應用程式連同適當的 AI 模型相依項目一併封裝
- 為模型和應用程式邏輯實作更新機制
- 為正式環境配置監察和分析功能
- 規劃企業和消費者部署的推出策略

## 實用實作範例

### 範例 1：智能文件處理應用程式

建立 Windows 應用程式，運用多種 AI 功能處理文件：

**使用的技術:**
- 使用 Phi Silica 摘要文件和回答問題
- 使用 OCR API 從掃描文件中擷取文字
- 使用 Image Description API 分析圖表和示意圖
- 使用自訂 ONNX 模型分類文件

**實作方法:**
- 設計可插入 AI 元件的模組化架構
- 為大量文件批次處理實作非同步處理
- 為長時間執行的操作加入進度指示和取消支援
- 為敏感文件處理加入離線功能

### 範例 2：零售庫存管理系統

為零售應用程式建立 AI 庫存管理系統：

**使用的技術:**
- 使用 Image Segmentation 識別產品
- 使用自訂視覺模型分類品牌和類別
- 使用 Foundry Local 部署零售專用語言模型
- 與現有 POS 和庫存系統整合

**實作方法:**
- 建立相機整合功能，以即時掃描產品
- 實作條碼和視覺產品識別功能
- 使用本機語言模型加入自然語言庫存查詢
- 設計可擴展至多間店舖的架構

### 範例 3：醫療文件助理

開發能保障私隱的醫療文件工具：

**使用的技術:**
- 使用 Phi Silica 生成醫療記錄和提供臨床決策支援
- 使用 OCR 將手寫醫療記錄數碼化
- 透過 Windows ML 部署自訂醫療語言模型
- 使用本機向量儲存空間擷取醫療知識

**實作方法:**
- 確保完全離線運作，保障病人私隱
- 實作醫療術語驗證和建議功能
- 加入稽核記錄，以符合監管要求
- 設計與現有電子健康記錄系統的整合

## 效能最佳化策略

### 硬件感知開發

**NPU 最佳化**
- 設計應用程式以善用 Copilot+ PC 上的 NPU 功能
- 實作平順的 GPU 後備方案/為沒有 NPU 的裝置使用 CPU
- 針對 NPU 專用加速最佳化模型格式
- 監察 NPU 使用率和散熱特性

<strong>記憶體管理</strong>
- 實作高效的模型載入和快取策略
- 對大型模型使用記憶體映射，以縮短啟動時間
- 為資源有限的裝置設計節省記憶體的應用程式
- 透過模型量化最佳化記憶體使用量

<strong>電池效能</strong>
- 最佳化 AI 操作，盡量減少耗電量
- 根據電池狀態調整處理方式
- 為持續執行的 AI 操作設計高效的背景處理
- 使用電源分析工具最佳化能源使用

### 可擴展性考量

<strong>多執行緒</strong>
- 設計具備執行緒安全性的 AI 操作，以支援並行處理
- 在可用核心之間高效分配工作
- 使用 async/await 模式，讓 AI 操作以非阻塞方式執行
- 為不同硬件配置規劃執行緒集區最佳化

<strong>快取策略</strong>
- 為常用 AI 操作實作智能快取
- 為模型更新設計快取失效策略
- 為耗時的前置處理操作使用持續性快取
- 為多使用者情境實作分散式快取

## 安全性和私隱最佳做法

### 資料保護

<strong>本機處理</strong>
- 確保敏感資料不會離開本機裝置
- 為 AI 模型和暫存資料實作安全儲存
- 使用 Windows 安全性功能為應用程式設定沙盒
- 為儲存的模型和中間處理結果加密

<strong>模型安全性</strong>
- 載入和執行前驗證模型完整性
- 實作安全的模型更新機制
- 使用已簽署的模型以防止篡改
- 為模型檔案和配置套用存取控制

### 合規性考量

<strong>符合法規要求</strong>
- 設計應用程式以符合 GDPR、HIPAA 和其他法規要求
- 為 AI 決策流程實作稽核記錄
- 提供 AI 生成結果的透明度功能
- 讓使用者控制 AI 資料處理

<strong>企業安全性</strong>
- 整合 Windows 企業安全性政策
- 支援透過企業管理工具進行受管理部署
- 為 AI 功能實作以角色為本的存取控制
- 提供 AI 功能的管理控制項

## 疑難排解和偵錯

### 常見開發挑戰

<strong>組建配置問題</strong>
- 確認 Windows AI API 範例已配置 ARM64 平台
- 確認 Windows App SDK 版本相容性 (需要 1.8.1 或更新版本)
- 檢查套件身分識別是否已正確配置 (Windows AI API 必需)
- 確認組建工具支援目標架構版本

<strong>模型載入問題</strong>
- 驗證 ONNX 模型與 Windows ML 的相容性
- 檢查模型檔案完整性和格式要求
- 確認特定模型的硬件功能要求
- 偵錯模型載入期間的記憶體配置問題
- 確認已註冊硬件加速的執行提供者

<strong>部署模式考量</strong>
- <strong>自我包含模式</strong>: 完全支援，但部署大小較大
- <strong>依賴架構模式</strong>: 佔用空間較小，但需要共用執行階段
- <strong>未封裝的應用程式</strong>: Windows AI API 已不再支援
- 使用 `dotnet run -p:Platform=ARM64 -p:SelfContained=true` 進行自我包含的 ARM64 部署

<strong>效能問題</strong>
- 分析應用程式在不同硬件配置上的效能
- 找出 AI 處理管道中的瓶頸
- 最佳化資料前置處理和後置處理操作
- 實作效能監察和警示

<strong>整合困難</strong>
- 透過妥善處理錯誤，偵錯 API 整合問題
- 驗證輸入資料格式和前置處理要求
- 徹底測試邊界情況和錯誤條件
- 實作全面的記錄功能，以偵錯正式環境問題

### 偵錯工具和技巧

**Visual Studio 整合**
- 使用 AI Toolkit 偵錯工具分析模型執行
- 為 AI 操作實作效能分析
- 妥善處理例外狀況，偵錯非同步 AI 操作
- 使用記憶體分析工具進行最佳化

**Windows AI Foundry 工具**
- 善用 Foundry Local CLI 測試和驗證模型
- 使用 Windows AI API 測試工具驗證整合
- 為 AI 操作監察實作自訂記錄功能
- 建立自動化測試，確保 AI 功能可靠

## 讓應用程式面向未來

### 新興技術

<strong>新一代硬件</strong>
- 設計應用程式以善用未來的 NPU 功能
- 為模型規模和複雜程度增加作好準備
- 為不斷演進的硬件實作自適應架構
- 考慮採用適用於量子運算的演算法，以確保未來相容性

**進階 AI 功能**
- 為更多資料類型的多模態 AI 整合作好準備
- 規劃多部裝置之間的即時協作 AI
- 為聯邦式學習功能作好準備
- 考慮邊緣與雲端混合式智能架構

### 持續學習和調整

<strong>模型更新</strong>
- 實作無縫的模型更新機制
- 設計應用程式以適應改良後的模型功能
- 為現有模型的向後相容性作好規劃
- 實作 A/B 測試以評估模型效能

<strong>功能演進</strong>
- 設計可配合新 AI 功能的模組化架構
- 規劃整合新興 Windows AI API
- 實作功能旗標，逐步推出新功能
- 設計可配合增強 AI 功能的使用者介面

## 結語

Windows Edge AI 開發結合了強大的 AI 功能，以及穩健、安全且可擴展的 Windows 平台。透過精通 Windows AI Foundry 生態系統，開發人員可以建立智能應用程式，提供出色的使用者體驗，同時維持最高標準的私隱、安全性和效能。

Windows AI API、Foundry Local 和 Windows ML 三者結合，為建立新一代智能 Windows 應用程式提供無可比擬的基礎。隨着 AI 持續演進，Windows 平台可確保你的應用程式與新興技術同步擴展，同時在多元的 Windows 硬件生態系統中維持相容性和效能。

無論你是開發消費者應用程式、企業方案，還是專門行業工具，Windows Edge AI 開發都能助你建立智能、靈敏且深度整合的體驗，充分發揮現代 Windows 裝置的潛力。

## 更多資源

### 文件和學習資源
- [Windows AI Foundry 文件](https://learn.microsoft.com/windows/ai/)
- [Windows AI API 參考](https://learn.microsoft.com/windows/ai/apis/)
- [開始使用 Windows AI API 建立應用程式](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Foundry Local 入門](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Windows ML 概覽](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Windows App SDK 系統需求](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [設定 Windows App SDK 開發環境](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### 範例儲存庫和程式碼
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [ONNX Runtime 推論範例](https://github.com/microsoft/onnxruntime-inference-examples)
- [Windows App SDK Samples 儲存庫](https://github.com/microsoft/WindowsAppSDK-Samples)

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

### 社群和支援
- [Windows 開發人員社群](https://developer.microsoft.com/en-us/windows/)
- [Windows AI Foundry 網誌](https://blogs.windows.com/windowsdeveloper/)
- [Microsoft Learn AI 培訓](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*本指南會隨着 Windows AI 生態系統迅速發展而持續更新，確保內容與最新的平台功能和開發最佳做法保持一致。.*

[08. Microsoft Foundry Local 實戰：完整開發人員工具套件](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->