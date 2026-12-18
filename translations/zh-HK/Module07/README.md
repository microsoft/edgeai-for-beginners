# 第 07 章：EdgeAI 範例

邊緣 AI 是人工智能與邊緣運算的融合，讓裝置無需依賴雲端連線，便可直接進行智能處理。本章會探討五種在不同平台和框架上實現的 EdgeAI，展示在邊緣執行 AI 模型的靈活性和強大功能。

## 1. NVIDIA Jetson Orin Nano 上的 EdgeAI

NVIDIA Jetson Orin Nano 是普及化邊緣 AI 運算的一項突破，以信用卡大小的精巧外形，提供高達 67 TOPS 的 AI 效能。這個強大的邊緣 AI 平台，讓業餘愛好者、學生和專業開發人員都能開發生成式 AI。

### 主要功能
- 提供高達 67 TOPS 的 AI 效能，較上一代提升 1.7 倍
- 配備 1024 個 CUDA 核心和多達 32 個 Tensor 核心，用於 AI 處理
- 配備 6 核心 Arm Cortex-A78AE v8.2 64 位元 CPU，最高頻率為 1.5 GHz
- 售價僅為 $249，為開發人員、學生和創客提供最經濟實惠、最易入手的平台

### 應用
Jetson Orin Nano 擅長執行新一代生成式 AI 模型，包括視覺 Transformer、大型語言模型和視覺語言模型。它專為 GenAI 用例而設，現在更可在掌上裝置執行多個 LLM。常見用途包括 AI 機械人、智能無人機、智能相機和自主邊緣裝置。

<strong>了解更多</strong>: [NVIDIA Jetson Orin Nano 超級電腦：EdgeAI 的下一件大事](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. 使用 .NET MAUI 和 ONNX Runtime GenAI 開發流動應用程式中的 EdgeAI

此方案展示如何將生成式 AI 和大型語言模型 (LLM) 整合至跨平台流動應用程式，使用 .NET MAUI (多平台應用程式介面) 和 ONNX Runtime GenAI。此方法讓 .NET 開發人員能夠建構精密的 AI 流動應用程式，並在 Android 和 iOS 裝置上以原生方式執行。

### 主要功能
- 以 .NET MAUI 框架構建，使用單一程式碼庫開發 Android 和 iOS 應用程式
- 整合 ONNX Runtime GenAI，讓生成式 AI 模型可直接在流動裝置上執行
- 支援針對流動裝置設計的各種硬件加速器，包括 CPU、GPU 和專用流動 AI 處理器
- 透過 ONNX Runtime 提供平台專屬最佳化，例如 iOS 的 CoreML 和 Android 的 NNAPI
- 實作完整的生成式 AI 流程，包括前處理和後處理、推論、logits 處理、搜尋與抽樣，以及 KV 快取管理

### 開發優勢
.NET MAUI 方法讓開發人員可運用現有的 C# 和 .NET 技能，建構跨平台 AI 應用程式。ONNX Runtime GenAI 框架支援多種模型架構，包括 Llama、Mistral、Phi、Gemma 等。經最佳化的 ARM64 核心可加速 INT4 量化矩陣乘法，確保在流動硬件上高效運作，同時保留熟悉的 .NET 開發體驗。

### 使用情境
此方案適合想運用 .NET 技術建構 AI 流動應用程式的開發人員，包括智能聊天機械人、圖像識別應用程式、語言翻譯工具和個人化推薦系統。這些應用程式完全在裝置上執行，能提升私隱保障並支援離線使用。

<strong>了解更多</strong>: [.NET MAUI ONNX Runtime GenAI 範例](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. Azure 上使用小型語言模型引擎的 EdgeAI

Microsoft 的 Azure EdgeAI 方案著重於在雲端與邊緣混合環境中高效部署小型語言模型 (SLM) 。此方法連接雲端級 AI 服務與邊緣部署需求。

### 架構優勢
- 與 Azure AI 服務無縫整合
- 執行 SLM/透過 ONNX Runtime，在裝置和雲端執行 LLM 及多模態模型
- 針對企業級部署進行最佳化
- 支援持續更新和管理模型

### 使用情境
Azure EdgeAI 實作擅長需要企業級 AI 部署及雲端管理能力的情境，包括智能文件處理、即時分析，以及同時運用雲端和邊緣運算資源的混合式 AI 工作流程。

<strong>了解更多</strong>: [Azure EdgeAI SLM 引擎](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. 使用 Windows ML 的 EdgeAI](./windowdeveloper.md)

Windows ML 是 Microsoft 最新推出的執行階段，經最佳化以提升裝置端模型推論效能並簡化部署，是 Windows AI Foundry 的基礎。此平台讓開發人員能建立 AI Windows 應用程式，充分運用各類 PC 硬件。

### 平台功能
- 適用於所有執行 24H2 版本的 Windows 11 電腦 (組建 26100) 或更新版本
- 適用於所有 x64 和 ARM64 PC 硬件，即使電腦沒有 NPU 或 GPU 亦可使用
- 讓開發人員使用自選模型，並在涵蓋 AMD、Intel、NVIDIA 和 Qualcomm 的晶片合作夥伴生態系統中高效部署，支援 CPU、GPU 和 NPU
- 透過運用基礎架構 API，開發人員不再需要為不同晶片平台建立多個應用程式版本

### 開發人員優勢
Windows ML 將硬件和執行提供者抽象化，讓你專注編寫程式碼。此外，Windows ML 會自動更新，以支援最新推出的 NPU、GPU 和 CPU。此平台為多元化的 Windows 硬件生態系統提供統一的 AI 開發框架。

<strong>了解更多</strong>: 
- [Windows ML 概覽](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI 開發指南](./windowdeveloper.md) - Windows Edge AI 開發完整指南

## [5. 使用 Foundry Local 應用程式的 EdgeAI](./foundrylocal.md)

Foundry Local 讓 Windows 和 Mac 開發人員使用本機資源，以 .NET 建構檢索增強生成 (RAG) 應用程式，結合本機語言模型和語義搜尋功能。此方法提供以私隱為本的 AI 方案，完全在本機基礎架構上運作。

### 技術架構
- 結合 Phi 語言模型、本機嵌入和 Semantic Kernel，建立 RAG 情境
- 使用嵌入作為向量 (陣列) 以浮點值表示內容及其語義
- Semantic Kernel 作為主要協調器，整合 Phi 和 Smart Components，建立流暢的 RAG 管道
- 支援 SQLite 和 Qdrant 等本機向量資料庫

### 實作優勢
RAG，即檢索增強生成，簡單來說就是「查找一些資料，然後放進提示詞」。此本機實作在提供以自訂知識庫為基礎的智能回應之餘，亦確保資料私隱。對於要求資料自主權和離線運作能力的企業情境，此方法尤其有用。

<strong>了解更多</strong>: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG 範例](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local 提供由 ONNX Runtime 驅動、與 OpenAI 相容的 REST 伺服器，可在 Windows 本機執行模型。以下是經驗證的快速摘要；完整詳情請參閱官方文件。

- 開始使用： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 架構： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 參考： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 本 repo 的完整 Windows 指南： [foundrylocal.md](./foundrylocal.md)

在 Windows 上安裝或升級 (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

探索 CLI 類別：
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

執行模型並找出動態端點：
```cmd
foundry run qwen3-0.6b
foundry server status
```

在 Windows Foundry Local v2.5.0 範例中， `qwen3-0.6b` 是 CLI 別名。模型和變體是否可用，可能取決於目標裝置；請參閱 [Foundry Local 指南](./foundrylocal.md) 了解目錄詳情。

快速 REST 檢查以列出模型 (從狀態中替換 PORT):
```cmd
curl -s http://localhost:PORT/v1/models
```

提示：
- SDK 整合： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 自備模型 (編譯): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI 開發資源

我們為專門以 Windows 平台為目標的開發人員編寫了全面指南，涵蓋完整的 Windows EdgeAI 生態系統。此資源詳細介紹 Windows AI Foundry，包括 API、工具和 Windows EdgeAI 開發最佳實務。

### Windows AI Foundry 平台
Windows AI Foundry 平台提供一套全面的工具和 API，專為 Windows 裝置上的 Edge AI 開發而設。當中包括對 NPU 加速硬件的專門支援、Windows ML 整合，以及平台專屬的最佳化技術。

<strong>完整指南</strong>: [Windows EdgeAI 開發指南](./windowdeveloper.md)

本指南涵蓋：
- Windows AI Foundry 平台概覽及元件
- Phi Silica API，適用於在 NPU 硬件上高效推論
- 用於圖像處理和 OCR 的電腦視覺 API
- Windows ML 執行階段整合和最佳化
- 用於本機開發和測試的 Foundry Local CLI
- Windows 裝置的硬件最佳化策略
- 實際實作範例和最佳實務

### [用於 Edge AI 開發的 AI Toolkit](./aitoolkit.md)
對於使用 Visual Studio Code 的開發人員，AI Toolkit 擴充功能提供全面的開發環境，專為建構、測試和部署 Edge AI 應用程式而設。此工具組簡化了 VS Code 中完整的 Edge AI 開發工作流程。

<strong>開發指南</strong>: [用於 Edge AI 開發的 AI Toolkit](./aitoolkit.md)

AI Toolkit 指南涵蓋：
- 探索和選擇適用於邊緣部署的模型
- 本機測試和最佳化工作流程
- 邊緣模型的 ONNX 和 Ollama 整合
- 模型轉換和量化技術
- 邊緣情境的代理程式開發
- 效能評估和監察
- 部署準備和最佳實務

## 結語

這五種 EdgeAI 實作展示了現今邊緣 AI 方案的成熟度和多樣性。從 Jetson Orin Nano 等硬件加速邊緣裝置，到 ONNX Runtime GenAI 和 Windows ML 等軟件框架，開發人員如今有前所未有的選擇，可在邊緣部署智能應用程式。 

這些平台的共同之處，是讓 AI 能力普及化，令不同技能水平和使用情境的開發人員都能運用先進的機器學習技術。無論是建構流動應用程式、桌面軟件還是嵌入式系統，這些 EdgeAI 方案都為新一代智能應用程式奠定基礎，讓應用程式能在邊緣高效運作並保障私隱。

每個平台各有優勢：Jetson Orin Nano 適用於硬件加速邊緣運算；ONNX Runtime GenAI 適用於跨平台流動開發；Azure EdgeAI 適用於企業級雲端與邊緣整合；Windows ML 適用於原生 Windows 應用程式；Foundry Local 則適用於以私隱為本的 RAG 實作。它們共同構成全面的 EdgeAI 開發生態系統。

[下一步：AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->