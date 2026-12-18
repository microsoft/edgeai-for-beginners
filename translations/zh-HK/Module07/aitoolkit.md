# Visual Studio Code AI Toolkit — Edge AI 開發指南

## 簡介

歡迎閱讀這份全面指南，了解如何在 Edge AI 開發中使用 Visual Studio Code AI Toolkit。隨着人工智能由集中式雲端運算轉向分散式邊緣裝置，開發人員需要功能強大且整合完善的工具，以應對邊緣部署的獨特挑戰——從資源限制到離線操作需求。

Visual Studio Code AI Toolkit 填補了這個缺口，提供專為建構、測試及最佳化可在邊緣裝置上高效運行的 AI 應用程式而設的完整開發環境。無論你是為 IoT 感應器、流動裝置、嵌入式系統還是邊緣伺服器進行開發，這個工具組都能讓你在熟悉的 VS Code 環境中簡化整個開發工作流程。

本指南會介紹在 Edge AI 專案中運用 AI Toolkit 的基本概念、工具和最佳做法，涵蓋由初步選擇模型到正式環境部署的各個階段。

## 概覽

Visual Studio Code AI Toolkit 是一個功能強大的擴充功能，可簡化代理程式開發和 AI 應用程式建立流程。這個工具組提供全面的功能，讓你探索、評估及部署 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等供應商的 AI 模型，同時支援使用 ONNX 和 Ollama 在本機執行模型。

AI Toolkit 的特色在於全面涵蓋整個 AI 開發生命週期。傳統 AI 開發工具通常只專注於個別環節；AI Toolkit 則提供整合式環境，涵蓋模型探索、實驗、代理程式開發、評估和部署，全部都在熟悉的 VS Code 環境內完成。

此平台專為快速原型製作和正式環境部署而設，提供提示生成、快速入門範例、無縫的 MCP (模型內容協定) 工具整合，以及全面的評估功能。對於 Edge AI 開發，這表示你可以在 VS Code 內完成整個開發工作流程，高效開發、測試和最佳化適用於邊緣部署情境的 AI 應用程式。

## 學習目標

完成本指南後，你將能夠：

### 核心能力
- <strong>安裝及設定</strong> Visual Studio Code AI Toolkit，以配合 Edge AI 開發工作流程
- <strong>瀏覽及運用</strong> AI Toolkit 介面，包括 Model Catalog、Playground 和 Agent Builder
- <strong>選擇及評估</strong> 適合邊緣部署的 AI 模型，並考慮效能和資源限制
- <strong>轉換及最佳化</strong> 模型，使用 ONNX 格式和量化技術，供邊緣裝置使用

### Edge AI 開發技能
- <strong>設計及實作</strong> 運用整合式開發環境開發 Edge AI 應用程式
- <strong>執行模型測試</strong> 在類似邊緣環境的條件下，使用本機推論和資源監察
- <strong>建立及自訂</strong> 針對邊緣部署情境最佳化的 AI 代理程式
- <strong>評估模型效能</strong> 使用與邊緣運算相關的指標 (延遲、記憶體用量、準確度)

### 最佳化和部署
- <strong>應用量化和剪枝</strong> 技術，在維持可接受效能的同時縮小模型大小
- <strong>最佳化模型</strong> 以配合特定邊緣硬件平台，包括 CPU、GPU 和 NPU 加速
- <strong>實踐最佳做法</strong> 用於 Edge AI 開發，包括資源管理和後備策略
- <strong>準備模型和應用程式</strong> 以便在邊緣裝置上正式部署

### 進階 Edge AI 概念
- **整合邊緣 AI 架構** 包括 ONNX Runtime、Windows ML 和 TensorFlow Lite
- <strong>實作多模型架構</strong> 以及適用於邊緣環境的聯邦學習情境
- **排解常見的 Edge AI 問題** 包括記憶體限制、推論速度和硬件相容性
- <strong>設計監察和記錄</strong> 正式環境中 Edge AI 應用程式的策略

### 實際應用
- **建構端對端 Edge AI 解決方案** 涵蓋由模型選擇到部署的整個流程
- <strong>展現熟練程度</strong> 掌握邊緣專用開發工作流程和最佳化技術
- <strong>應用所學概念</strong> 於實際 Edge AI 用例，包括 IoT、流動裝置和嵌入式應用程式
- <strong>評估及比較</strong> 不同的 Edge AI 部署策略及其取捨

## Edge AI 開發的重要功能

### 1. 模型目錄和探索
- <strong>支援多個供應商</strong>: 瀏覽及存取 Microsoft Foundry Models、Anthropic、OpenAI、Google 和其他供應商的 AI 模型
- <strong>本機模型整合</strong>: 簡化探索 ONNX 和 Ollama 模型的流程，以供邊緣部署
- **Microsoft Foundry Models**: 使用 Foundry 專案端點和 API 金鑰或 Microsoft Entra 驗證，連線至已部署的模型
- <strong>模型比較</strong>: 並排比較模型，找出最符合邊緣裝置限制的方案

### 2. 互動式 Playground
- <strong>互動式測試環境</strong>: 在受控環境中快速試驗模型功能
- <strong>多模態支援</strong>: 使用邊緣情境常見的圖片、文字和其他輸入進行測試
- <strong>即時試驗</strong>: 即時取得模型回應和效能的回饋
- <strong>參數最佳化</strong>: 微調模型參數，以符合邊緣部署需求

### 3. 提示 (代理程式) 建置器
- <strong>自然語言生成</strong>: 使用自然語言描述生成入門提示
- <strong>反覆改良</strong>: 根據模型回應和效能改良提示
- <strong>任務分解</strong>: 使用提示串連和結構化輸出，拆解複雜任務
- <strong>變數支援</strong>: 在提示中使用變數，讓代理程式動態運作
- <strong>正式環境程式碼生成</strong>: 生成可供正式環境使用的程式碼，以快速開發應用程式

### 4. 批次執行和評估
- <strong>多模型測試</strong>: 同時在選取的模型上執行多個提示
- <strong>大規模高效測試</strong>: 高效測試各種輸入和設定
- <strong>自訂測試案例</strong>: 使用測試案例執行代理程式，以驗證功能
- <strong>效能比較</strong>: 比較不同模型和設定的結果

### 5. 使用資料集評估模型
- <strong>標準指標</strong>: 使用內置評估器測試 AI 模型 (F1 分數、相關性、相似度、一致性)
- <strong>自訂評估器</strong>: 為特定用例建立自己的評估指標
- <strong>資料集整合</strong>: 使用全面的資料集測試模型
- <strong>效能量度</strong>: 量化模型效能，以支援邊緣部署決策

### 6. 微調功能
- <strong>模型自訂</strong>: 為特定用例和領域自訂模型
- <strong>專門調整</strong>: 調整模型，以配合專門領域和需求
- <strong>邊緣最佳化</strong>: 專門針對邊緣部署限制微調模型
- <strong>領域專用訓練</strong>: 建立切合特定邊緣用例的模型

### 7. MCP 工具整合
- <strong>外部工具連線</strong>: 透過 Model Context Protocol 伺服器將代理程式連接至外部工具
- <strong>執行實際操作</strong>: 讓代理程式查詢資料庫、存取 API 或執行自訂邏輯
- **現有 MCP 伺服器**: 使用以下通訊協定的工具： (stdio) 或 HTTP (伺服器傳送事件) 通訊協定
- **自訂 MCP 開發**: 在 Agent Builder 中建立及搭建新的 MCP 伺服器，並進行測試

### 8. 代理程式開發和測試
- <strong>支援函式呼叫</strong>: 讓代理程式動態呼叫外部函式
- <strong>即時整合測試</strong>: 透過即時執行和工具使用測試整合
- <strong>代理程式版本控制</strong>: 為代理程式進行版本控制，並可比較評估結果
- <strong>偵錯和追蹤</strong>: 代理程式開發的本機追蹤和偵錯功能

## Edge AI 開發工作流程

### 階段 1：探索及選擇模型
1. <strong>探索模型目錄</strong>: 使用模型目錄尋找適合邊緣部署的模型
2. <strong>比較效能</strong>: 根據大小、準確度和推論速度評估模型
3. <strong>本機測試</strong>: 在邊緣部署前，使用 Ollama 或 ONNX 模型進行本機測試
4. <strong>評估資源需求</strong>: 確定目標邊緣裝置所需的記憶體和運算資源

### 階段 2：模型最佳化
1. **轉換為 ONNX**: 將所選模型轉換為 ONNX 格式，以相容邊緣環境
2. <strong>套用量化</strong>: 透過 INT8 或 INT4 量化縮小模型大小
3. <strong>硬件最佳化</strong>: 針對目標邊緣硬件進行最佳化 (ARM、x86、專用加速器)
4. <strong>效能驗證</strong>: 驗證最佳化後的模型仍維持可接受的準確度

### 階段 3：應用程式開發
1. <strong>代理程式設計</strong>: 使用 Agent Builder 建立針對邊緣最佳化的 AI 代理程式
2. <strong>提示工程</strong>: 開發能與較小型邊緣模型有效配合的提示
3. <strong>整合測試</strong>: 在模擬的邊緣環境中測試代理程式
4. <strong>程式碼生成</strong>: 生成針對邊緣部署最佳化的正式環境程式碼

### 階段 4：評估和測試
1. <strong>批次評估</strong>: 測試多種設定，找出最佳邊緣配置
2. <strong>效能剖析</strong>: 分析推論速度、記憶體用量和準確度
3. <strong>邊緣模擬</strong>: 在類似目標邊緣部署環境的條件下進行測試
4. <strong>壓力測試</strong>: 評估不同負載條件下的效能

### 階段 5：部署準備
1. <strong>最終最佳化</strong>: 根據測試結果套用最後的最佳化
2. <strong>部署封裝</strong>: 封裝模型和程式碼，以供邊緣部署
3. <strong>文件</strong>: 記錄部署需求和設定
4. <strong>監察設定</strong>: 為邊緣部署準備監察和記錄功能

## Edge AI 開發的目標對象

### Edge AI 開發人員
- 開發 AI 邊緣裝置和 IoT 解決方案的應用程式開發人員
- 將 AI 功能整合至資源受限裝置的嵌入式系統開發人員
- 為智能手機和平板電腦開發裝置端 AI 應用程式的流動應用程式開發人員

### Edge AI 工程師
- 為邊緣部署最佳化模型及管理推論流程的 AI 工程師
- 在分散式邊緣基建上部署及管理 AI 模型的 DevOps 工程師
- 為符合邊緣硬件限制而最佳化 AI 工作負載的效能工程師

### 研究人員和教育工作者
- 開發適用於邊緣運算的高效模型和演算法的 AI 研究人員
- 教授 Edge AI 概念及示範最佳化技術的教育工作者
- 學習 Edge AI 部署挑戰和解決方案的學生

## Edge AI 用例

### 智能 IoT 裝置
- <strong>即時影像識別</strong>: 在 IoT 相機和感應器上部署電腦視覺模型
- <strong>語音處理</strong>: 在智能喇叭上實作語音識別和自然語言處理
- <strong>預測性維護</strong>: 在工業邊緣裝置上執行異常偵測模型
- <strong>環境監察</strong>: 部署感應器數據分析模型，以應用於環境監察

### 流動和嵌入式應用程式
- <strong>裝置端翻譯</strong>: 實作可離線運作的語言翻譯模型
- <strong>擴增實境</strong>: 為 AR 應用程式部署即時物件識別和追蹤
- <strong>健康監察</strong>: 在穿戴式裝置和醫療設備上執行健康分析模型
- <strong>自主系統</strong>: 為無人機、機械人和車輛實作決策模型

### 邊緣運算基建
- <strong>邊緣數據中心</strong>: 在邊緣數據中心部署 AI 模型，以支援低延遲應用程式
- **CDN 整合**: 將 AI 處理功能整合至內容傳遞網絡
- **5G 邊緣運算**: 利用 5G 邊緣運算支援 AI 應用程式
- <strong>霧運算</strong>: 在霧運算環境中實作 AI 處理

## 安裝和設定

### 安裝擴充功能
直接從 Visual Studio Code Marketplace 安裝 AI Toolkit 擴充功能：

**擴充功能 ID**: `ms-windows-ai-studio.windows-ai-studio`

<strong>安裝方法</strong>:
1. **VS Code Marketplace**: 在 Extensions 檢視中搜尋「AI Toolkit」
2. <strong>命令列</strong>: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. <strong>直接安裝</strong>: 從以下位置下載： [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Edge AI 開發的先決條件
- **Visual Studio Code**: 建議使用最新版本
- **Python 環境**: Python 3.8+，並安裝所需的 AI 程式庫
- **ONNX Runtime** (選用)：用於 ONNX 模型推論
- **Ollama** (選用)：用於本機模型服務
- <strong>硬件加速工具</strong>: CUDA、OpenVINO 或平台專用加速器

### 初始設定
1. <strong>啟用擴充功能</strong>: 開啟 VS Code，並確認 AI Toolkit 顯示在 Activity Bar 中
2. <strong>模型供應商設定</strong>: 設定對 Microsoft Foundry Models、OpenAI、Anthropic 或其他模型供應商的存取權
3. <strong>本機環境</strong>: 設定 Python 環境並安裝所需套件
4. <strong>硬件加速</strong>: 設定 GPU/如有提供，亦可設定 NPU 加速
5. **MCP 整合**: 如有需要，設定 Model Context Protocol 伺服器

### 首次設定檢查清單
- [ ] 已安裝並啟用 AI Toolkit 擴充功能
- [ ] 可存取模型目錄並探索模型
- [ ] Playground 可正常運作，供模型測試
- [ ] 可使用 Agent Builder 開發提示
- [ ] 已設定本機開發環境
- [ ] 硬件加速 (如有提供) 已正確設定

## 開始使用 AI Toolkit

### 快速入門指南

本指南建議使用 Microsoft Foundry Models 作為雲端模型方案。GitHub Models 已於 2026 年 7 月 30 日停止服務，因此其 Playground、目錄和推論 API 均已無法使用。請改用 Foundry 專案端點，以及 API 金鑰或 Microsoft Entra 驗證。

1. <strong>安裝</strong>: 請按照 [安裝指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) 為你的裝置設定 AI Toolkit
2. <strong>探索模型</strong>: 在擴充功能樹狀檢視中，選取 **CATALOG > Models** 以探索可用模型
3. **連線至 Foundry**: 在 Chat 檢視中，選取 **Manage Language Models**, 選擇 **Add Models** > **Azure**, 然後按照遷移指南的說明輸入 Foundry 專案端點和 API 金鑰。
4. **在 Playground 測試**: 在任何模型卡片中，選取 **Try in Playground** 開始試用模型功能

Foundry 專案端點和 OpenAI 相容的資源端點是不同的 URL。專案端點的格式如下 `https://<resource>.services.ai.azure.com/api/projects/<project>` 並用於 Foundry 專案 SDK。OpenAI SDK 則會連接至 `https://<resource>.openai.azure.com/openai/v1/`.

例如，Foundry 專案 SDK 可使用 Microsoft Entra 驗證：

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

對於直接使用 OpenAI SDK 的應用程式，請將 `model` 設定為部署名稱。請將 `AZURE_INFERENCE_CREDENTIAL` 設定為 Foundry API 金鑰，或改用 Microsoft Entra 權杖提供者。

**部署審核政策:** 此審核要求由 2026 年 12 月 12 日起至少有八個月的可用期限。只有當官方生命週期資料顯示某個確切的 GA Microsoft Foundry 模型/版本/供應項目/區域在 2027 年 8 月 12 日前不會被棄用時，才部署該模型。請查看即時的 [Microsoft Foundry 模型淘汰時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 及 [區域供應情況](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)。淘汰日期遲於截止日期，並不能證明棄用日期會更遲。如果資料來源未能證明符合所需的可用期限，請將部署保留為佔位項目，並且不要聲稱符合要求。

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

這樣可保留熟悉的 OpenAI SDK 工作流程：資源端點用來識別 Foundry 資源，環境變數提供金鑰，而 `model` 則指定部署。遷移詳情請參閱 [由 GitHub Models 遷移至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)，以及 [遷移至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### 逐步開發 Edge AI

#### 步驟 1：探索及選擇模型
1. 在 VS Code 活動列開啟 AI Toolkit 檢視
2. 瀏覽模型目錄，尋找適合部署至邊緣裝置的模型
3. 按提供者篩選 (Microsoft Foundry Models、ONNX、Ollama) 並根據你的邊緣運算需求選擇
4. 使用 **在 Playground 中試用** 即時測試模型功能

#### 步驟 2：開發代理程式
1. 使用 **提示詞 (代理程式) 建置器** 建立針對邊緣運算最佳化的 AI 代理程式
2. 以自然語言描述產生入門提示詞
3. 根據模型回應反覆調整及完善提示詞
4. 整合 MCP 工具以提升代理程式功能

#### 步驟 3：測試及評估
1. 使用 <strong>批次執行</strong> 跨所選模型測試多個提示詞
2. 使用測試案例執行代理程式，以驗證功能
3. 使用內置或自訂指標評估準確度及效能
4. 比較不同模型及設定

#### 步驟 4：微調及最佳化
1. 為特定邊緣運算用途自訂模型
2. 套用特定領域的微調
3. 針對邊緣部署限制進行最佳化
4. 為不同代理程式設定建立版本並進行比較

#### 步驟 5：準備部署
1. 使用 Agent Builder 產生可供正式環境使用的程式碼
2. 設定供正式環境使用的 MCP 伺服器連線
3. 為邊緣裝置準備部署套件
4. 設定監察及評估指標

## AI Toolkit 範例 

試用我們的範例
這些 [AI Toolkit 範例](https://github.com/Azure-Samples/AI_Toolkit_Samples) 旨在協助開發人員及研究人員有效探索和實作 AI 解決方案。 

我們的範例包括：

範例程式碼：預先建置的範例，用以示範 AI 功能，例如訓練、部署模型，或將模型整合至應用程式。
文件：指南及教學課程，協助使用者了解 AI Toolkit 功能及其使用方法。
先決條件

- Visual Studio Code
- Visual Studio Code 的 AI Toolkit
- Microsoft Foundry 專案端點
- Foundry API 金鑰或 Microsoft Entra 驗證
- Foundry Local

## Edge AI 開發最佳做法

### 模型選擇
- <strong>大小限制</strong>: 選擇符合目標裝置記憶體限制的模型
- <strong>推論速度</strong>: 即時應用程式應優先選用推論速度快的模型
- <strong>準確度取捨</strong>: 在模型準確度與資源限制之間取得平衡
- <strong>格式相容性</strong>: 邊緣部署應優先選用 ONNX 或經硬件最佳化的格式

### 最佳化技巧
- <strong>量化</strong>: 使用 INT8 或 INT4 量化以縮小模型並提升速度
- <strong>剪枝</strong>: 移除不必要的模型參數，以降低運算需求
- <strong>知識蒸餾</strong>: 建立效能媲美大型模型的小型模型
- <strong>硬件加速</strong>: 在可行情況下運用 NPU、GPU 或專用加速器

### 開發工作流程
- <strong>反覆測試</strong>: 開發期間經常在模擬邊緣環境的條件下測試
- <strong>效能監察</strong>: 持續監察資源用量及推論速度
- <strong>版本控制</strong>: 追蹤模型版本及最佳化設定
- <strong>文件</strong>: 記錄所有最佳化決策及效能取捨

### 部署注意事項
- <strong>資源監察</strong>: 在正式環境監察記憶體、CPU 及電力用量
- <strong>後備方案</strong>: 為模型故障實作後備機制
- <strong>更新機制</strong>: 規劃模型更新及版本管理
- <strong>安全性</strong>: 為 Edge AI 應用程式實作適當的安全措施

## 與 Edge AI 架構整合

### ONNX Runtime
- <strong>跨平台部署</strong>: 將 ONNX 模型部署至不同的邊緣平台
- <strong>硬件最佳化</strong>: 運用 ONNX Runtime 的硬件專屬最佳化功能
- <strong>流動裝置支援</strong>: 在智能電話和平板電腦應用程式中使用 ONNX Runtime Mobile
- **IoT 整合**: 使用 ONNX Runtime 的輕量發行版本部署至 IoT 裝置

### Windows ML
- **Windows 裝置**: 為 Windows 邊緣裝置及 PC 進行最佳化
- **NPU 加速**: 運用 Windows 裝置上的神經網絡處理器
- **DirectML**: 在 Windows 平台使用 DirectML 進行 GPU 加速
- **UWP 整合**: 與通用 Windows 平台應用程式整合

### TensorFlow Lite
- <strong>流動裝置最佳化</strong>: 將 TensorFlow Lite 模型部署至流動及嵌入式裝置
- <strong>硬件委派程式</strong>: 使用專用硬件委派程式進行加速
- <strong>微控制器</strong>: 使用 TensorFlow Lite Micro 部署至微控制器
- <strong>跨平台支援</strong>: 部署至 Android、iOS 及嵌入式 Linux 系統

### Azure IoT Edge
- <strong>雲端與邊緣混合運算</strong>: 結合雲端訓練與邊緣推論
- <strong>模組部署</strong>: 將 AI 模型部署為 IoT Edge 模組
- <strong>裝置管理</strong>: 遙距管理邊緣裝置及模型更新
- <strong>遙測</strong>: 收集邊緣部署的效能資料及模型指標

## 進階 Edge AI 情境

### 多模型部署
- <strong>模型集成</strong>: 部署多個模型以提升準確度或提供備援
- **A/B 測試**: 在邊緣裝置上同時測試不同模型
- <strong>動態選擇</strong>: 根據裝置目前狀況選擇模型
- <strong>資源共享</strong>: 最佳化多個已部署模型的資源用量

### 聯邦學習
- <strong>分散式訓練</strong>: 跨多部邊緣裝置訓練模型
- <strong>保障私隱</strong>: 將訓練資料保留在本機，同時分享模型改進成果
- <strong>協作學習</strong>: 讓裝置從集體經驗中學習
- <strong>邊緣與雲端協調</strong>: 協調邊緣裝置與雲端基礎結構之間的學習

### 即時處理
- <strong>串流處理</strong>: 在邊緣裝置上處理連續資料串流
- <strong>低延遲推論</strong>: 以最低推論延遲為目標進行最佳化
- <strong>批次處理</strong>: 在邊緣裝置上有效率地處理資料批次
- <strong>自適應處理</strong>: 根據裝置目前的能力調整處理方式

## Edge AI 開發疑難排解

### 常見問題
- <strong>記憶體限制</strong>: 模型過大，超出目標裝置的記憶體容量
- <strong>推論速度</strong>: 模型推論速度未能滿足即時需求
- <strong>準確度下降</strong>: 最佳化導致模型準確度下降至不可接受的程度
- <strong>硬件相容性</strong>: 模型與目標硬件不相容

### 偵錯策略
- <strong>效能剖析</strong>: 使用 AI Toolkit 的追蹤功能找出效能瓶頸
- <strong>資源監察</strong>: 在開發期間監察記憶體及 CPU 用量
- <strong>逐步測試</strong>: 逐步測試各項最佳化，以找出問題所在
- <strong>硬件模擬</strong>: 使用開發工具模擬目標硬件

### 最佳化方案
- <strong>進一步量化</strong>: 採用更進取的量化技術
- <strong>模型架構</strong>: 考慮採用其他針對邊緣運算最佳化的模型架構
- <strong>前處理最佳化</strong>: 針對邊緣運算限制最佳化資料前處理
- <strong>推論最佳化</strong>: 使用硬件專屬的推論最佳化功能

## 資源及後續步驟

### 官方文件
- [AI Toolkit 開發人員文件](https://aka.ms/AIToolkit/doc)
- [安裝及設定指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code 智能應用程式文件](https://code.visualstudio.com/docs/intelligentapps)
- [由 GitHub Models 遷移至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models 端點](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry 模型淘汰時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [由 Azure AI Inference SDK 遷移至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [模型上下文協定 (MCP) 文件](https://modelcontextprotocol.io/)

### 社群及支援
- [AI Toolkit GitHub 存放庫](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub 問題及功能要求](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord 社群](https://aka.ms/azureaifoundry/discord)
- [VS Code 擴充功能市集](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### 技術資源
- [ONNX Runtime 文件](https://onnxruntime.ai/)
- [Ollama 文件](https://ollama.ai/)
- [Windows ML 文件](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry 文件](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### 學習路徑
- [Edge AI 基礎課程](../Module01/README.md)
- [小型語言模型指南](../Module02/README.md)
- [邊緣部署策略](../Module03/README.md)
- [Windows Edge AI 開發](./windowdeveloper.md)

### 其他資源
- <strong>存放庫統計資料</strong>: 1.8k+ 個星號、150+ 個分支、18+ 位貢獻者
- <strong>授權條款</strong>: MIT 授權條款
- <strong>安全性</strong>: 適用 Microsoft 安全性政策
- <strong>遙測</strong>: 遵從 VS Code 遙測設定

## 結語

Visual Studio Code 的 AI Toolkit 是一個全面的現代 AI 開發平台，提供精簡的代理程式開發功能，對 Edge AI 應用程式尤其有用。其模型目錄支援 Microsoft Foundry Models、Anthropic、OpenAI 及 Google 等提供者，並可透過 ONNX 和 Ollama 在本機執行，為各種邊緣部署情境提供所需的靈活性。

此工具組的優勢在於整合式的開發方式：從在 Playground 尋找及試驗模型，到使用 Prompt Builder 開發複雜的代理程式、運用全面的評估功能，以及無縫整合 MCP 工具。對 Edge AI 開發人員而言，這代表可在部署至邊緣裝置前快速製作 AI 代理程式原型並進行測試，並能迅速反覆改進，以配合資源有限的環境進行最佳化。

Edge AI 開發的主要優勢包括：
- <strong>快速試驗</strong>: 在決定部署至邊緣裝置前，迅速測試模型及代理程式
- <strong>多提供者靈活性</strong>: 存取來自不同來源的模型，以尋找最合適的邊緣解決方案
- <strong>本機開發</strong>: 使用 ONNX 和 Ollama 進行離線及保障私隱的開發測試
- <strong>適用於正式環境</strong>: 產生可供正式環境使用的程式碼，並透過 MCP 與外部工具整合
- <strong>全面評估</strong>: 使用內置及自訂指標驗證 Edge AI 效能

隨着 AI 持續轉向邊緣部署情境，AI Toolkit for VS Code 提供所需的開發環境及工作流程，讓你為資源有限的環境建置、測試及最佳化智能應用程式。無論你正在開發 IoT 解決方案、流動 AI 應用程式，還是嵌入式智能系統，此工具組的全面功能及整合式工作流程都能支援 Edge AI 開發的整個生命週期。

隨着持續開發及活躍的社群 (GitHub 上有 1.8k+ 個星號)，AI Toolkit 始終位處 AI 開發工具的前沿，並不斷演進，以滿足現代 AI 開發人員為邊緣部署情境建置方案的需求。

[下一步：Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->