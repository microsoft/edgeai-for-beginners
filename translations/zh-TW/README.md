# EdgeAI 初學者指南 


![課程封面圖片](../../translated_images/zh-TW/cover.eb18d1b9605d754b.webp)

[![GitHub 貢獻者](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub 問題](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub 提取要求](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![歡迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub 分支](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

請依照以下步驟開始使用這些資源：

1. <strong>複製儲存庫</strong>: 按一下 [![GitHub 分支](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. <strong>複製儲存庫</strong>:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**加入 Azure AI Foundry Discord，與專家及其他開發人員交流**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 多語言支援

#### 翻譯由 [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](../zh-MO/README.md) | [中文 (繁體，台灣)](./README.md) | [克羅埃西亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [義大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉提文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [奈及利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯文)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛維尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [史瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿文 (菲律賓文)](../tl/README.md) | [坦米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製?**
>
> 此儲存庫包含 50 多種語言的翻譯，因此下載大小會大幅增加。若要在不下載翻譯的情況下複製，請使用稀疏檢出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 如此一來，您就能以快得多的下載速度取得完成課程所需的一切。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**若您希望使用其他語言，支援的翻譯語言列於 [此處](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## 簡介

歡迎來到 **EdgeAI 初學者指南** ——帶您全面探索邊緣人工智慧的變革性領域。本課程連結強大的 AI 功能與邊緣裝置上實用的真實部署，讓您能直接在資料產生並需要做出決策的地方，發揮 AI 的潛力。

### 您將學會什麼

本課程將帶您從基礎概念一路進階至可投入正式環境的實作，內容包括：
- **小型語言模型 (SLM)** 針對邊緣部署最佳化
- <strong>硬體感知最佳化</strong> 適用於各種平台
- <strong>即時推論</strong> 兼具隱私保護功能
- <strong>正式環境部署</strong> 企業應用策略

### 邊緣 AI 為何重要

邊緣 AI 帶來典範轉移，可因應現代世界的重大挑戰：
- <strong>隱私與安全性</strong>: 在本機處理敏感資料，避免暴露於雲端
- <strong>即時效能</strong>: 消除網路延遲，滿足時間敏感型應用的需求
- <strong>成本效益</strong>: 降低頻寬與雲端運算支出
- <strong>營運韌性</strong>: 在網路中斷期間維持功能運作
- <strong>法規遵循</strong>: 符合資料主權要求

### 邊緣 AI

邊緣 AI 是指在靠近資料產生處的硬體上本機執行 AI 演算法與語言模型，無須依賴雲端資源進行推論。它能降低延遲、強化隱私保護，並支援即時決策。

### 核心原則：
- <strong>裝置端推論</strong>: AI 模型在邊緣裝置上執行 (手機、路由器、微控制器、工業電腦)
- <strong>離線運作能力</strong>: 無須持續連線至網際網路即可運作
- <strong>低延遲</strong>: 快速回應，適用於即時系統
- <strong>資料主權</strong>: 將敏感資料保留在本機，提升安全性並符合規範

### 小型語言模型 (SLM)

Phi-4、Mistral-7B 和 Gemma 等 SLM，是經過最佳化的大型 LLM 版本，透過訓練或蒸餾以達到以下目標：
- <strong>降低記憶體占用</strong>: 有效運用邊緣裝置有限的記憶體
- <strong>降低運算需求</strong>: 針對 CPU 與邊緣 GPU 效能最佳化
- <strong>縮短啟動時間</strong>: 快速初始化，讓應用程式迅速回應

這些模型在滿足下列裝置限制的同時，也能提供強大的 NLP 功能：
- <strong>嵌入式系統</strong>: IoT 裝置與工業控制器
- <strong>行動裝置</strong>: 具備離線功能的智慧型手機與平板電腦
- **IoT 裝置**: 資源有限的感測器與智慧型裝置
- <strong>邊緣伺服器</strong>: GPU 資源有限的本機處理單元
- <strong>個人電腦</strong>: 桌上型電腦與筆記型電腦部署情境

## 課程模組與導覽

| 模組 | 主題 | 重點領域 | 主要內容 | 程度 | 所需時間 |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [EdgeAI 簡介](./introduction.md) | 基礎與背景 | EdgeAI 概覽 • 產業應用 • SLM 簡介 • 學習目標 | 初級 | 1–2 小時 |
| [📚 01](../../Module01) | [EdgeAI 基礎知識](./Module01/README.md) | 雲端 AI 與邊緣 AI 比較 | EdgeAI 基礎知識 • 真實案例研究 • 實作指南 • 邊緣部署 | 初級 | 3–4 小時 |
| [🧠 02](../../Module02) | [SLM 模型基礎](./Module02/README.md) | 模型系列與架構 | Phi 系列 • Qwen 系列 • Gemma 系列 • BitNET • μModel • Phi-Silica | 初級 | 4–5 小時 |
| [🚀 03](../../Module03) | [SLM 部署實作](./Module03/README.md) | 本機與雲端部署 | 進階學習 • 本機環境 • 雲端部署 | 中級 | 4–5 小時 |
| [⚙️ 04](../../Module04) | [模型最佳化工具組](./Module04/README.md) | 跨平台最佳化 | 簡介 • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • 工作流程統整 | 中級 | 5–6 小時 |
| [🔧 05](../../Module05) | [SLMOps 正式環境實務](./Module05/README.md) | 正式環境作業 | SLMOps 簡介 • 模型蒸餾 • 微調 • 正式環境部署 | 進階 | 5–6 小時 |
| [🤖 06](../../Module06) | [AI 代理程式與函式呼叫](./Module06/README.md) | 代理程式架構與 MCP | 代理程式簡介 • 函式呼叫 • Model Context Protocol | 進階 | 4–5 小時 |
| [💻 07](../../Module07) | [平台實作](./Module07/README.md) | 跨平台範例 | AI Toolkit • Foundry Local • Windows 開發 | 進階 | 3–4 小時 |
| [🏭 08](../../Module08) | [Foundry Local 工具組](./Module08/README.md) | 可投入正式環境的範例 | 範例應用程式 (詳情請見下方) | 專家 | 時間不定；請參閱各章節的預估時間 |

### 🏭 **模組 08：範例應用程式**

- [01：REST 聊天快速入門](./Module08/samples/01/README.md)
- [02：OpenAI SDK 整合](./Module08/samples/02/README.md)
- [03：模型探索與效能評測](./Module08/samples/03/README.md)
- [04：Chainlit RAG 應用程式](./Module08/samples/04/README.md)
- [05：多代理程式協調](./Module08/samples/05/README.md)
- [06：Models-as-Tools 路由器](./Module08/samples/06/README.md)
- [07：直接 API 用戶端](./Module08/samples/07/README.md)
- [08：Windows 11 聊天應用程式](./Module08/samples/08/README.md)
- [09：進階多代理程式系統](./Module08/samples/09/README.md)
- [10：Foundry Tools 架構](./Module08/samples/10/README.md)

### 🎓 **工作坊：實作學習路徑**

完整的實作工作坊教材，搭配可投入正式環境的實作內容：

- **[工作坊指南](./Workshop/Readme.md)** - 完整的學習目標、成果與資源導覽
- **Python 範例** (6 個單元) - 依最佳實務更新，並包含錯誤處理與完整文件
- **Jupyter Notebook** (8 個互動式筆記本) - 逐步教學，包含基準測試與效能監控
- <strong>單元指南</strong> - 各工作坊單元的詳細 Markdown 指南
- <strong>驗證工具</strong> - 用於檢查程式碼品質及執行冒煙測試的指令碼

**您將打造什麼:**
- 支援串流的本機 AI 聊天應用程式
- 具備品質評估功能的 RAG 管線 (RAGAS)
- 多模型效能評測與比較工具
- 多代理程式協調系統
- 依據任務選擇模型的智慧型模型路由

### 🎙️ **代理程式實作工作坊：AI Podcast Studio**

從零開始打造 AI 驅動的 Podcast 製作管線! 這場沉浸式工作坊將教您建立完整的多代理程式系統，把想法轉化為專業的 Podcast 節目。

**[🎬 開始 AI Podcast Studio 工作坊](./WorkshopForAgentic/README.md)**

<strong>您的任務</strong>: 推出「Future Bytes」——完全由您親手打造的 AI 代理程式驅動的科技 Podcast。不依賴雲端，不需支付 API 費用——一切都在您的電腦本機執行。

**獨特之處:**
- **🤖 真正的多代理程式協調** - 建立專門的 AI 代理程式，負責研究、撰稿與音訊製作
- **🎯 完整的製作流程** - 從選擇主題到輸出最終 Podcast 音訊
- **💻 100% 本機部署** - 使用 Ollama 與本機模型 (Qwen-3-8B) 確保完整的隱私與控制權
- **🎤 文字轉語音整合** - 將腳本轉換為自然流暢的多說話者對話
- **✋ 人在迴圈中的工作流程** - 核准關卡可確保品質，同時維持自動化

**三幕式學習旅程:**

| 幕 | 重點 | 關鍵技能 | 所需時間 |
|-----|-------|------------|----------|
| **[第一幕：認識你的 AI 助理](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | 建立你的第一個 AI 代理程式 | 工具整合 • 網頁搜尋 • 問題解決 • 代理式推理 | 2–3 小時 |
| **[第二幕：組建你的製作團隊](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | 協調多個代理程式 | 團隊協作 • 核准工作流程 • DevUI 介面 • 人工監督 | 3–4 小時 |
| **[第三幕：讓你的 Podcast 活起來](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | 產生 Podcast 音訊 | 文字轉語音 • 多說話者合成 • 長篇音訊 • 全面自動化 | 2–3 小時 |

**使用的技術:**
- **Microsoft Agent Framework** - 多代理程式協調與協作
- **Ollama** - 本機 AI 模型執行環境 (不需要雲端)
- **Qwen-3-8B** - 專為代理式任務最佳化的開放原始碼語言模型
- **文字轉語音 API** - 用於產生 Podcast 的自然語音合成

**硬體支援:**
- ✅ **CPU 模式** - 可在任何新型電腦上執行 (建議使用 8GB 以上記憶體)
- 🚀 **GPU 加速** - 使用 NVIDIA/AMD GPU 可大幅加快推論速度
- ⚡ **NPU 支援** - 次世代神經處理器加速

**適合對象:**
- 正在學習多代理程式 AI 系統的開發人員
- 對 AI 自動化和工作流程有興趣的任何人
- 探索 AI 輔助製作的內容創作者
- 研究實用 AI 協調模式的學生

<strong>開始打造</strong>: [🎙️ AI Podcast Studio 工作坊 →](./WorkshopForAgentic/README.md)

### 📊 <strong>學習路徑摘要</strong>
- <strong>初學者路徑</strong>: 模組 01–02，涵蓋 Edge AI 基礎知識和 SLM 模型系列
- <strong>中級路徑</strong>: 模組 03–04，涵蓋本機與雲端部署及模型最佳化
- <strong>進階路徑</strong>: 模組 05–07，涵蓋 SLMOps、AI 代理程式和平台實作
- <strong>專家路徑</strong>: 模組 08，包含十個 Foundry Local 範例

## 你將打造的內容

### 🎯 核心能力
- **Edge AI 架構**: 設計以本機優先並整合雲端的 AI 系統
- <strong>模型最佳化</strong>: 量化並壓縮模型以部署至邊緣裝置，然後在目標裝置上測量品質與效能
- <strong>多平台部署</strong>: Windows、行動裝置、嵌入式裝置和雲端邊緣混合系統
- <strong>正式環境作業</strong>: 在正式環境中監控、擴充及維護 Edge AI

### 🏗️ 實作專案
- **Foundry Local 聊天應用程式**: 具備模型切換功能的 Windows 11 原生應用程式
- <strong>多代理程式系統</strong>: 由協調器搭配專業代理程式處理複雜工作流程  
- **RAG 應用程式**: 搭配向量搜尋的本機文件處理
- <strong>模型路由器</strong>: 根據任務分析，在模型之間智慧選擇
- **API 架構**: 具備串流和健康狀態監控功能的正式環境就緒用戶端
- <strong>跨平台工具</strong>: LangChain/Semantic Kernel 整合模式

### 🏢 產業應用
<strong>製造業</strong> • <strong>醫療保健</strong> • <strong>自駕車</strong> • <strong>智慧城市</strong> • <strong>行動應用程式</strong>

## 快速入門

<strong>建議的學習路徑</strong> (所需時間取決於你選擇的模組、範例和練習):

0. **📖 簡介** ([Introduction.md](./introduction.md))：EdgeAI 基礎 + 產業脈絡 + 學習架構
1. **📚 基礎知識** (模組 01–02)：EdgeAI 概念 + SLM 模型系列
2. **⚙️ 最佳化** (模組 03–04)：部署 + 量化架構  
3. **🚀 正式環境** (模組 05–06)：SLMOps + AI 代理程式 + 函式呼叫
4. **💻 實作** (模組 07–08)：平台範例 + Foundry Local 工具組

每個模組都包含理論、實作練習和可用於正式環境的程式碼範例。

## 職涯發展

<strong>技術職務</strong>: EdgeAI 解決方案架構師 • 機器學習工程師 (Edge) • IoT AI 開發人員 • 行動 AI 開發人員

<strong>產業領域</strong>: 工業 4.0 • 醫療科技 • 自主系統 • 金融科技 • 消費性電子產品

<strong>作品集專案</strong>: 多代理程式系統 • 正式環境 RAG 應用程式 • 跨平台部署 • 效能最佳化

## 存放庫結構

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## 課程特色

✅ <strong>循序漸進的學習</strong>: 理論 → 實作 → 正式環境部署  
✅ <strong>真實案例研究</strong>: Microsoft、日本航空、企業實作  
✅ <strong>實作範例</strong>: 10 個 Foundry Local 範例、6 堂 Workshop Python 課程和 8 個筆記本
✅ <strong>著重效能</strong>: 在目標裝置上測量模型品質、延遲和資源使用量
✅ <strong>多平台支援</strong>: Windows、行動裝置、嵌入式裝置、雲端邊緣混合環境  
✅ <strong>正式環境就緒</strong>: 監控、擴充、安全性、法規遵循架構

📖 **[提供學習指南](STUDY_GUIDE.md)**: 結構化學習路徑和自我評量工具；可依照可用時間選擇活動。

---

**EdgeAI 代表 AI 部署的未來**: 以本機優先、保護隱私且有效率。精通這些技能，打造新一代智慧型應用程式。

## 其他課程

我們的團隊也製作其他課程! 歡迎參閱：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者課程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者課程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者課程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理程式
[![AZD 初學者課程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者課程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者課程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理程式初學者課程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者課程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![機器學習初學者課程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![資料科學初學者課程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初學者課程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網路安全初學者課程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![網頁開發初學者課程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT 初學者課程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者課程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 結對程式設計](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 冒險之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 取得協助

如果你遇到困難，或對建置 AI 應用程式有任何疑問，請加入：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

如果你對產品有任何意見回饋，或在建置時遇到錯誤，請前往：

[![Microsoft Foundry 開發人員論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->