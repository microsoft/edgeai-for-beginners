# 第 07 章：EdgeAI 範例

邊緣 AI 代表人工智慧與邊緣運算的融合，讓裝置無需依賴雲端連線，就能直接進行智慧處理。本章將介紹五種在不同平台與架構上實作的 EdgeAI，展現於邊緣端執行 AI 模型的多樣性與強大能力。

## 1. NVIDIA Jetson Orin Nano 上的 EdgeAI

NVIDIA Jetson Orin Nano 是平易近人的邊緣 AI 運算領域的一項重大突破，在信用卡大小的精巧外型中，提供最高 67 TOPS 的 AI 效能。這款強大的邊緣 AI 平台，讓業餘愛好者、學生和專業開發人員都能輕鬆投入生成式 AI 開發。

### 主要特色
- 提供最高 67 TOPS 的 AI 效能，較前代提升 1.7 倍
- 配備 1024 個 CUDA 核心和最多 32 個 Tensor 核心，用於 AI 處理
- 6 核心 Arm Cortex-A78AE v8.2 64 位元 CPU，最高頻率為 1.5 GHz
- 售價僅 $249 美元，為開發人員、學生和創客提供最經濟實惠且容易取得的平台

### 應用情境
Jetson Orin Nano 非常適合執行現代生成式 AI 模型，包括視覺 Transformer、大型語言模型和視覺語言模型。它專為 GenAI 使用情境打造，如今也能在掌上型裝置上執行多種 LLM。常見應用包括 AI 機器人、智慧無人機、智慧攝影機和自主邊緣裝置。

<strong>深入了解</strong>: [NVIDIA 的 Jetson Orin Nano SuperComputer：EdgeAI 的下一個重大突破](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. 使用 .NET MAUI 和 ONNX Runtime GenAI 開發行動應用程式中的 EdgeAI

此解決方案示範如何將生成式 AI 和大型語言模型 (（LLM）) 整合至跨平台行動應用程式，並使用 .NET MAUI (（Multi-platform App UI）) 和 ONNX Runtime GenAI。此方法讓 .NET 開發人員能建置精密的 AI 行動應用程式，並以原生方式在 Android 和 iOS 裝置上執行。

### 主要特色
- 以 .NET MAUI 架構為基礎，使用單一程式碼基底即可開發 Android 和 iOS 應用程式
- 整合 ONNX Runtime GenAI，可直接在行動裝置上執行生成式 AI 模型
- 支援各種針對行動裝置設計的硬體加速器，包括 CPU、GPU 和專用行動 AI 處理器
- 透過 ONNX Runtime 支援平台專屬最佳化，例如 iOS 的 CoreML 和 Android 的 NNAPI
- 實作完整的生成式 AI 流程，包括前置與後置處理、推論、logits 處理、搜尋與取樣，以及 KV 快取管理

### 開發優勢
使用 .NET MAUI，開發人員可以運用現有的 C# 和 .NET 技能來建置跨平台 AI 應用程式。ONNX Runtime GenAI 架構支援多種模型架構，包括 Llama、Mistral、Phi、Gemma 等。經過最佳化的 ARM64 核心可加速 INT4 量化矩陣乘法，在維持熟悉的 .NET 開發體驗之餘，也能確保行動硬體上的高效能。

### 使用情境
此解決方案適合想使用 .NET 技術建置 AI 行動應用程式的開發人員，例如完全在裝置端執行、能提升隱私與離線使用能力的智慧聊天機器人、影像辨識應用程式、語言翻譯工具和個人化推薦系統。

<strong>深入了解</strong>: [.NET MAUI ONNX Runtime GenAI 範例](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. 使用 Small Language Models Engine 在 Azure 上實現 EdgeAI

Microsoft 以 Azure 為基礎的 EdgeAI 解決方案，著重於有效率地部署小型語言模型 (（SLM）) ，適用於雲端與邊緣混合環境。此方法縮短了雲端規模 AI 服務與邊緣部署需求之間的差距。

### 架構優勢
- 與 Azure AI 服務無縫整合
- 使用 ONNX Runtime 在裝置端和雲端執行 SLM、/LLM 與多模態模型
- 針對企業規模部署進行最佳化
- 支援持續更新與管理模型

### 使用情境
Azure EdgeAI 實作適用於需要企業級 AI 部署和雲端管理能力的情境，包括智慧文件處理、即時分析，以及同時運用雲端與邊緣運算資源的混合式 AI 工作流程。

<strong>深入了解</strong>: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. 使用 Windows ML 的 EdgeAI](./windowdeveloper.md)

Windows ML 是 Microsoft 最新推出的執行階段，經過最佳化，可在裝置端高效推論模型並簡化部署，是 Windows AI Foundry 的基礎。此平台讓開發人員能建立 AI Windows 應用程式，充分運用各類 PC 硬體。

### 平台功能
- 適用於所有執行 24H2 版本的 Windows 11 PC (組建 26100) 或更新版本
- 適用於所有 x64 和 ARM64 PC 硬體，即使 PC 沒有 NPU 或 GPU 也能使用
- 讓開發人員能使用自己的模型，並在涵蓋 AMD、Intel、NVIDIA 和 Qualcomm 的晶片合作夥伴生態系中，將模型有效率地部署至 CPU、GPU 和 NPU
- 運用基礎架構 API，開發人員不再需要為不同晶片建立多個應用程式組建

### 開發人員優勢
Windows ML 將硬體和執行提供者抽象化，讓您專注於撰寫程式碼。此外，Windows ML 會自動更新，以支援最新推出的 NPU、GPU 和 CPU。此平台為多樣化的 Windows 硬體生態系提供統一的 AI 開發架構。

<strong>深入了解</strong>: 
- [Windows ML 概觀](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI 開發指南](./windowdeveloper.md) - Windows Edge AI 開發的完整指南

## [5. 使用 Foundry Local 應用程式實現 EdgeAI](./foundrylocal.md)

Foundry Local 讓 Windows 和 Mac 開發人員能使用 .NET 和本機資源，建置檢索增強生成 (（RAG）) 應用程式，將本機語言模型與語意搜尋功能結合。此方法提供以隱私為優先的 AI 解決方案，完全在本機基礎架構上運作。

### 技術架構
- 結合 Phi 語言模型、本機嵌入和 Semantic Kernel，打造 RAG 情境
- 使用嵌入作為向量 (陣列) 其中的浮點值可表示內容及其語意
- Semantic Kernel 作為主要協調器，整合 Phi 和 Smart Components，打造流暢的 RAG 管線
- 支援 SQLite 和 Qdrant 等本機向量資料庫

### 實作優勢
RAG（檢索增強生成）說白了就是「找出一些資料並放進提示詞」。這種本機實作在提供以自訂知識庫為基礎的智慧回應之餘，也能確保資料隱私。對於需要資料自主權和離線運作能力的企業情境，這種方法尤其實用。

<strong>深入了解</strong>: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG 範例](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local 提供由 ONNX Runtime 驅動、與 OpenAI 相容的 REST 伺服器，可在 Windows 上於本機執行模型。以下是經過驗證的快速摘要；完整資訊請參閱官方文件。

- 開始使用： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 架構： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI 參考： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 此存放庫中的完整 Windows 指南： [foundrylocal.md](./foundrylocal.md)

在 Windows 上安裝或升級 (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

瀏覽 CLI 類別：
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

執行模型並探索動態端點：
```cmd
foundry run qwen3-0.6b
foundry server status
```

以 Windows Foundry Local v2.5.0 為例， `qwen3-0.6b` 是 CLI 別名。模型和變體是否可用，可能取決於目標裝置；請參閱 [Foundry Local 指南](./foundrylocal.md) 以取得目錄詳細資訊。

快速檢查 REST 以列出模型 (將 PORT 替換為 status 中的值):
```cmd
curl -s http://localhost:PORT/v1/models
```

提示：
- SDK 整合： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 使用自己的模型 (編譯): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI 開發資源

我們為專門以 Windows 平台為目標的開發人員準備了完整指南，涵蓋 Windows EdgeAI 生態系的各個面向。此資源詳細介紹 Windows AI Foundry，包括 API、工具和 Windows EdgeAI 開發最佳做法。

### Windows AI Foundry 平台
Windows AI Foundry 平台提供一套完整的工具和 API，專為 Windows 裝置上的邊緣 AI 開發所設計。內容包括 NPU 加速硬體的專屬支援、Windows ML 整合，以及平台專屬的最佳化技術。

<strong>完整指南</strong>: [Windows EdgeAI 開發指南](./windowdeveloper.md)

本指南涵蓋：
- Windows AI Foundry 平台概觀與元件
- 適用於 NPU 硬體高效推論的 Phi Silica API
- 用於影像處理和 OCR 的電腦視覺 API
- Windows ML 執行階段整合與最佳化
- 用於本機開發與測試的 Foundry Local CLI
- Windows 裝置的硬體最佳化策略
- 實用的實作範例與最佳做法

### [用於邊緣 AI 開發的 AI Toolkit](./aitoolkit.md)
對於使用 Visual Studio Code 的開發人員，AI Toolkit 擴充功能提供完整的開發環境，專為建置、測試和部署邊緣 AI 應用程式而設計。此工具組可在 VS Code 中簡化整個邊緣 AI 開發工作流程。

<strong>開發指南</strong>: [用於邊緣 AI 開發的 AI Toolkit](./aitoolkit.md)

AI Toolkit 指南涵蓋：
- 探索並選擇適合部署至邊緣的模型
- 本機測試與最佳化工作流程
- 用於邊緣模型的 ONNX 和 Ollama 整合
- 模型轉換與量化技術
- 邊緣情境的代理程式開發
- 效能評估與監控
- 部署準備與最佳做法

## 結論

這五種 EdgeAI 實作展現了當今邊緣 AI 解決方案的成熟度與多樣性。從 Jetson Orin Nano 等硬體加速邊緣裝置，到 ONNX Runtime GenAI 和 Windows ML 等軟體架構，開發人員如今有了前所未有的選擇，可在邊緣部署智慧應用程式。 

這些平台的共同點是普及 AI 能力，讓不同技能程度、面對不同使用情境的開發人員，都能運用精密的機器學習技術。無論是建置行動應用程式、桌面軟體或嵌入式系統，這些 EdgeAI 解決方案都為新一代智慧應用程式奠定基礎，使其能在邊緣端高效且安全地運作。

各平台各具優勢：Jetson Orin Nano 適合硬體加速的邊緣運算；ONNX Runtime GenAI 適合跨平台行動開發；Azure EdgeAI 適合企業雲端與邊緣整合；Windows ML 適合 Windows 原生應用程式；Foundry Local 則適合重視隱私的 RAG 實作。這些平台共同構成了完整的 EdgeAI 開發生態系。

[下一步：AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->