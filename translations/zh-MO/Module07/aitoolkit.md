# Visual Studio Code 的 AI Toolkit－Edge AI 開發指南

## 簡介

歡迎閱讀本指南，了解如何在 Edge AI 開發中使用 Visual Studio Code 的 AI Toolkit。隨着人工智能由集中式雲端運算轉向分散式邊緣裝置，開發人員需要功能強大且整合式的工具，以應對邊緣部署的獨特挑戰，包括資源限制及離線操作要求。

Visual Studio Code 的 AI Toolkit 填補了這方面的不足，提供專為建置、測試及最佳化可在邊緣裝置上高效執行的 AI 應用程式而設的完整開發環境。無論你是為 IoT 感測器、流動裝置、嵌入式系統或邊緣伺服器進行開發，此工具組都能在熟悉的 VS Code 環境中簡化整個開發工作流程。

本指南將介紹在 Edge AI 專案中運用 AI Toolkit 所需的重要概念、工具及最佳做法，涵蓋從初步選擇模型到正式環境部署的各個階段。

## 概覽

Visual Studio Code 的 AI Toolkit 是一個功能強大的擴充功能，可簡化代理程式開發及 AI 應用程式建立流程。此工具組提供全面功能，讓你探索、評估及部署來自 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等供應商的 AI 模型，並支援使用 ONNX 和 Ollama 在本機執行模型。

AI Toolkit 的特色在於全面涵蓋整個 AI 開發生命週期。傳統 AI 開發工具通常只專注於某個環節，而 AI Toolkit 則提供整合式環境，涵蓋模型探索、實驗、代理程式開發、評估及部署，全部都可在熟悉的 VS Code 環境中完成。

此平台專為快速原型製作及正式環境部署而設，提供提示詞生成、快速入門範本、無縫 MCP (模型上下文協定) 工具整合及全面的評估功能。對於 Edge AI 開發，這表示你可以高效地開發、測試及最佳化適用於邊緣部署情境的 AI 應用程式，同時在 VS Code 中完成整個開發工作流程。

## 學習目標

完成本指南後，你將能夠：

### 核心能力
- <strong>安裝及設定</strong> Visual Studio Code 的 AI Toolkit，以配合 Edge AI 開發工作流程
- <strong>瀏覽及使用</strong> AI Toolkit 介面，包括 Model Catalog、Playground 和 Agent Builder
- <strong>選擇及評估</strong> 根據效能及資源限制，挑選適合邊緣部署的 AI 模型
- <strong>轉換及最佳化</strong> 使用 ONNX 格式及量化技術，為邊緣裝置最佳化模型

### Edge AI 開發技能
- <strong>設計及實作</strong> 使用整合式開發環境開發 Edge AI 應用程式
- <strong>進行模型測試</strong> 使用本機推論及資源監察，在模擬邊緣的環境中進行測試
- <strong>建立及自訂</strong> 為邊緣部署情境最佳化的 AI 代理程式
- <strong>評估模型效能</strong> 使用與邊緣運算相關的指標 (延遲、記憶體用量、準確度)

### 最佳化及部署
- <strong>運用量化及剪枝</strong> 技術，在維持可接受效能的同時縮小模型大小
- <strong>最佳化模型</strong> 以配合特定邊緣硬件平台，包括 CPU、GPU 和 NPU 加速
- <strong>實施最佳做法</strong> 以支援 Edge AI 開發，包括資源管理及後備策略
- <strong>準備模型及應用程式</strong> 以便在邊緣裝置上正式部署

### 進階 Edge AI 概念
- **整合邊緣 AI 架構** 包括 ONNX Runtime、Windows ML 和 TensorFlow Lite
- <strong>實作多模型架構</strong> 以及適用於邊緣環境的聯邦學習情境
- **排解常見的邊緣 AI 問題** 包括記憶體限制、推論速度及硬件相容性
- <strong>設計監察及記錄</strong> 策略，以供正式環境中的邊緣 AI 應用程式使用

### 實際應用
- **建置端對端 Edge AI 解決方案** 涵蓋從模型選擇到部署的整個流程
- <strong>展現熟練程度</strong> 掌握邊緣專用開發工作流程及最佳化技術
- <strong>應用所學概念</strong> 處理真實世界的邊緣 AI 用例，包括 IoT、流動裝置及嵌入式應用程式
- <strong>評估及比較</strong> 不同的邊緣 AI 部署策略及其取捨

## Edge AI 開發的主要功能

### 1. 模型目錄及探索
- <strong>多供應商支援</strong>: 瀏覽及存取 Microsoft Foundry Models、Anthropic、OpenAI、Google 和其他供應商的 AI 模型
- <strong>本機模型整合</strong>: 簡化探索適用於邊緣部署的 ONNX 和 Ollama 模型
- **Microsoft Foundry Models**: 使用 Foundry 專案端點及 API 金鑰或 Microsoft Entra 驗證，連接已部署的模型
- <strong>模型比較</strong>: 並排比較模型，為邊緣裝置的限制找出最佳平衡

### 2. 互動式 Playground
- <strong>互動式測試環境</strong>: 在受控環境中快速試驗模型功能
- <strong>多模態支援</strong>: 使用邊緣情境常見的圖像、文字及其他輸入進行測試
- <strong>即時試驗</strong>: 即時取得模型回應及效能的回饋
- <strong>參數最佳化</strong>: 微調模型參數，以符合邊緣部署要求

### 3. 提示詞 (代理程式) 建置工具
- <strong>自然語言生成</strong>: 使用自然語言描述生成入門提示詞
- <strong>反覆改進</strong>: 根據模型回應及效能改善提示詞
- <strong>任務分解</strong>: 透過提示詞鏈結及結構化輸出，拆解複雜任務
- <strong>變數支援</strong>: 在提示詞中使用變數，實現動態代理程式行為
- <strong>正式環境程式碼生成</strong>: 生成可供正式環境使用的程式碼，以便快速開發應用程式

### 4. 批次執行及評估
- <strong>多模型測試</strong>: 同時在選取的多個模型中執行多個提示詞
- <strong>大規模高效測試</strong>: 高效測試各種輸入及設定
- <strong>自訂測試案例</strong>: 使用測試案例執行代理程式，以驗證其功能
- <strong>效能比較</strong>: 比較不同模型及設定的結果

### 5. 使用資料集評估模型
- <strong>標準指標</strong>: 使用內置評估工具測試 AI 模型 (F1 分數、相關性、相似度、一致性)
- <strong>自訂評估工具</strong>: 為特定用例建立自己的評估指標
- <strong>資料集整合</strong>: 使用全面的資料集測試模型
- <strong>效能測量</strong>: 量化模型效能，協助作出邊緣部署決策

### 6. 微調功能
- <strong>模型自訂</strong>: 為特定用例及領域自訂模型
- <strong>專業化調整</strong>: 調整模型，以符合專業領域及要求
- <strong>邊緣最佳化</strong>: 專門針對邊緣部署限制微調模型
- <strong>領域專屬訓練</strong>: 建立針對特定邊緣用例量身打造的模型

### 7. MCP 工具整合
- <strong>外部工具連接</strong>: 透過 Model Context Protocol 伺服器將代理程式連接至外部工具
- <strong>實際操作</strong>: 讓代理程式查詢資料庫、存取 API 或執行自訂邏輯
- **現有 MCP 伺服器**: 使用透過以下方式提供的工具： (stdio) 或 HTTP (伺服器傳送事件) 協定
- **自訂 MCP 開發**: 在 Agent Builder 中建置及建立新的 MCP 伺服器樣板，並進行測試

### 8. 代理程式開發及測試
- <strong>函式呼叫支援</strong>: 讓代理程式能夠動態呼叫外部函式
- <strong>即時整合測試</strong>: 透過即時執行及工具使用來測試整合
- <strong>代理程式版本管理</strong>: 為代理程式進行版本控制，並提供評估結果比較功能
- <strong>偵錯及追蹤</strong>: 代理程式開發的本機追蹤及偵錯功能

## Edge AI 開發工作流程

### 第 1 階段：探索及選擇模型
1. <strong>探索模型目錄</strong>: 使用模型目錄尋找適合邊緣部署的模型
2. <strong>比較效能</strong>: 根據大小、準確度及推論速度評估模型
3. <strong>本機測試</strong>: 在邊緣部署前，使用 Ollama 或 ONNX 模型進行本機測試
4. <strong>評估資源需求</strong>: 確定目標邊緣裝置的記憶體及運算需求

### 第 2 階段：模型最佳化
1. **轉換為 ONNX**: 將選取的模型轉換為 ONNX 格式，以確保邊緣相容性
2. <strong>套用量化</strong>: 透過 INT8 或 INT4 量化縮小模型大小
3. <strong>硬件最佳化</strong>: 針對目標邊緣硬件進行最佳化 (ARM、x86、專用加速器)
4. <strong>效能驗證</strong>: 驗證最佳化後的模型仍維持可接受的準確度

### 第 3 階段：應用程式開發
1. <strong>代理程式設計</strong>: 使用 Agent Builder 建立為邊緣最佳化的 AI 代理程式
2. <strong>提示詞工程</strong>: 為較小型的邊緣模型開發能有效運作的提示詞
3. <strong>整合測試</strong>: 在模擬邊緣的環境中測試代理程式
4. <strong>程式碼生成</strong>: 生成為邊緣部署最佳化的正式環境程式碼

### 第 4 階段：評估及測試
1. <strong>批次評估</strong>: 測試多種設定，找出最佳的邊緣設定
2. <strong>效能分析</strong>: 分析推論速度、記憶體用量及準確度
3. <strong>邊緣模擬</strong>: 在類似目標邊緣部署環境的條件下進行測試
4. <strong>壓力測試</strong>: 評估不同負載條件下的效能

### 第 5 階段：部署準備
1. <strong>最終最佳化</strong>: 根據測試結果進行最後最佳化
2. <strong>部署套件</strong>: 封裝模型及程式碼，以便在邊緣部署
3. <strong>文件</strong>: 記錄部署要求及設定
4. <strong>監察設定</strong>: 為邊緣部署準備監察及記錄功能

## Edge AI 開發的目標受眾

### Edge AI 開發人員
- 建置 AI 驅動邊緣裝置及 IoT 解決方案的應用程式開發人員
- 將 AI 功能整合至資源受限裝置的嵌入式系統開發人員
- 為智能電話及平板電腦開發裝置端 AI 應用程式的流動應用程式開發人員

### Edge AI 工程師
- 為邊緣部署最佳化模型及管理推論管道的 AI 工程師
- 在分散式邊緣基礎架構中部署及管理 AI 模型的 DevOps 工程師
- 為符合邊緣硬件限制而最佳化 AI 工作負載的效能工程師

### 研究人員及教育工作者
- 開發適用於邊緣運算的高效模型及演算法的 AI 研究人員
- 教授 Edge AI 概念及示範最佳化技術的教育工作者
- 學習 Edge AI 部署挑戰及解決方案的學生

## Edge AI 用例

### 智能 IoT 裝置
- <strong>即時圖像識別</strong>: 在 IoT 攝影機及感測器上部署電腦視覺模型
- <strong>語音處理</strong>: 在智能揚聲器上實作語音識別及自然語言處理
- <strong>預測性維護</strong>: 在工業邊緣裝置上執行異常偵測模型
- <strong>環境監察</strong>: 部署用於環境應用程式的感測器資料分析模型

### 流動及嵌入式應用程式
- <strong>裝置端翻譯</strong>: 實作可離線運作的語言翻譯模型
- <strong>擴增實境</strong>: 為 AR 應用程式部署即時物件識別及追蹤
- <strong>健康監察</strong>: 在穿戴式裝置及醫療設備上執行健康分析模型
- <strong>自主系統</strong>: 為無人機、機械人及車輛實作決策模型

### 邊緣運算基礎架構
- <strong>邊緣資料中心</strong>: 在邊緣資料中心部署 AI 模型，以支援低延遲應用程式
- **CDN 整合**: 將 AI 處理功能整合至內容傳遞網絡
- **5G 邊緣運算**: 運用 5G 邊緣運算支援 AI 驅動的應用程式
- <strong>霧端運算</strong>: 在霧端運算環境中實作 AI 處理

## 安裝及設定

### 安裝擴充功能
直接從 Visual Studio Code Marketplace 安裝 AI Toolkit 擴充功能：

**擴充功能 ID**: `ms-windows-ai-studio.windows-ai-studio`

<strong>安裝方法</strong>:
1. **VS Code Marketplace**: 在「擴充功能」檢視中搜尋「AI Toolkit」
2. <strong>命令列</strong>: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. <strong>直接安裝</strong>: 從以下位置下載： [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Edge AI 開發的先決條件
- **Visual Studio Code**: 建議使用最新版本
- **Python 環境**: Python 3.8+ 及所需的 AI 程式庫
- **ONNX Runtime** (可選)：用於 ONNX 模型推論
- **Ollama** (可選)：用於本機模型服務
- <strong>硬件加速工具</strong>: CUDA、OpenVINO 或平台專用加速器

### 初始設定
1. <strong>啟用擴充功能</strong>: 開啟 VS Code，並確認 AI Toolkit 顯示於活動列中
2. <strong>模型供應商設定</strong>: 設定 Microsoft Foundry Models、OpenAI、Anthropic 或其他模型供應商的存取權
3. <strong>本機環境</strong>: 設定 Python 環境並安裝所需套件
4. <strong>硬件加速</strong>: 設定 GPU/如有提供，亦可設定 NPU 加速
5. **MCP 整合**: 如有需要，設定 Model Context Protocol 伺服器

### 首次設定檢查清單
- [ ] 已安裝並啟用 AI Toolkit 擴充功能
- [ ] 可存取模型目錄並探索模型
- [ ] Playground 可正常運作，能夠測試模型
- [ ] 可使用 Agent Builder 開發提示詞
- [ ] 已設定本機開發環境
- [ ] 硬件加速 (如有提供) 已正確設定

## 開始使用 AI Toolkit

### 快速入門指南

本指南建議使用 Microsoft Foundry Models 作為雲端模型方案。GitHub Models 已於 2026 年 7 月 30 日停止服務，因此其 Playground、目錄及推論 API 均已無法使用。請改用 Foundry 專案端點，以及 API 金鑰或 Microsoft Entra 驗證。

1. <strong>安裝</strong>: 請按照 [安裝指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) 為你的裝置設定 AI Toolkit
2. <strong>探索模型</strong>: 在擴充功能樹狀檢視中，選取 **目錄 > 模型** 以探索可用模型
3. **連接至 Foundry**: 在 Chat 檢視中，選取 <strong>管理語言模型</strong>, 選擇 <strong>新增模型</strong> > **Azure**, 並按照遷移指南中的說明輸入 Foundry 專案端點及 API 金鑰。
4. **在 Playground 中測試**: 在任何模型卡片上，選取 **在 Playground 中試用** 開始試驗模型功能

Foundry 專案端點與 OpenAI 相容資源端點是兩個不同的 URL。專案端點的格式如下： `https://<resource>.services.ai.azure.com/api/projects/<project>` ，並用於 Foundry 專案 SDK。OpenAI SDK 則會連接至 `https://<resource>.openai.azure.com/openai/v1/`.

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

對於直接使用 OpenAI SDK 的應用程式，請將 `model` 設定為部署名稱。將 `AZURE_INFERENCE_CREDENTIAL` 設定為 Foundry API 金鑰，或改用 Microsoft Entra 權杖提供者。

**部署審核政策:** 此審核要求自 2026 年 12 月 12 日起至少有八個月的剩餘支援期。只有在官方生命週期資料顯示不會於 2027 年 8 月 12 日之前棄用時，才部署完全相符的 GA Microsoft Foundry 模型/版本/供應項目/區域。請查看即時的 [Microsoft Foundry 模型退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 及 [區域供應情況](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)。退役日期晚於截止日期，並不能證明棄用日期會更晚。如果資料來源未能證明符合所需的支援期，請將部署保留為佔位項目，亦不要聲稱符合要求。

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

這樣即可保留熟悉的 OpenAI SDK 工作流程：資源端點識別 Foundry 資源，環境變數提供金鑰，而 `model` 則指定部署。遷移詳情請參閱 [從 GitHub Models 遷移至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)以及 [遷移至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### 逐步開發 Edge AI

#### 步驟 1：探索及選擇模型
1. 在 VS Code 活動列中開啟 AI Toolkit 檢視
2. 瀏覽模型目錄，尋找適合部署至邊緣裝置的模型
3. 按提供者篩選 (Microsoft Foundry Models、ONNX、Ollama) 並根據邊緣裝置的需求選擇
4. 使用 **在 Playground 中試用** 即時測試模型功能

#### 步驟 2：開發代理程式
1. 使用 **Prompt (Agent) Builder** 建立針對邊緣裝置最佳化的 AI 代理程式
2. 使用自然語言描述產生入門提示
3. 根據模型回應反覆調整及完善提示
4. 整合 MCP 工具以增強代理程式功能

#### 步驟 3：測試及評估
1. 使用 <strong>批次執行</strong> 在所選模型上測試多個提示
2. 使用測試案例執行代理程式以驗證功能
3. 使用內置或自訂指標評估準確度及效能
4. 比較不同模型及設定

#### 步驟 4：微調及最佳化
1. 自訂模型以配合特定的邊緣應用場景
2. 套用特定領域的微調
3. 針對邊緣部署限制進行最佳化
4. 為不同的代理程式設定建立版本並加以比較

#### 步驟 5：準備部署
1. 使用 Agent Builder 產生可供投入生產環境的程式碼
2. 設定供生產環境使用的 MCP 伺服器連線
3. 為邊緣裝置準備部署套件
4. 設定監察及評估指標

## AI Toolkit 範例 

試用我們的範例
這些 [AI Toolkit 範例](https://github.com/Azure-Samples/AI_Toolkit_Samples) 旨在協助開發人員及研究人員有效探索及實作 AI 解決方案。 

我們的範例包括：

範例程式碼：預先建立的範例，展示 AI 功能，例如訓練、部署模型，或將模型整合至應用程式。
說明文件：指南及教學課程，協助使用者了解 AI Toolkit 功能及其使用方法。
先決條件

- Visual Studio Code
- 適用於 Visual Studio Code 的 AI Toolkit
- Microsoft Foundry 專案端點
- Foundry API 金鑰或 Microsoft Entra 驗證
- Foundry Local

## Edge AI 開發最佳實務

### 模型選擇
- <strong>大小限制</strong>: 選擇符合目標裝置記憶體限制的模型
- <strong>推論速度</strong>: 即時應用程式應優先選用推論速度快的模型
- <strong>準確度取捨</strong>: 在模型準確度與資源限制之間取得平衡
- <strong>格式相容性</strong>: 邊緣部署宜優先選用 ONNX 或經硬件最佳化的格式

### 最佳化技術
- <strong>量化</strong>: 使用 INT8 或 INT4 量化以縮小模型並提升速度
- <strong>剪枝</strong>: 移除不必要的模型參數，以降低運算需求
- <strong>知識蒸餾</strong>: 建立效能媲美大型模型的小型模型
- <strong>硬件加速</strong>: 在可用時運用 NPU、GPU 或專用加速器

### 開發工作流程
- <strong>反覆測試</strong>: 在開發期間，經常於類似邊緣裝置的環境中測試
- <strong>效能監察</strong>: 持續監察資源使用量及推論速度
- <strong>版本控制</strong>: 追蹤模型版本及最佳化設定
- <strong>說明文件</strong>: 記錄所有最佳化決策及效能取捨

### 部署注意事項
- <strong>資源監察</strong>: 在生產環境中監察記憶體、CPU 及電源使用量
- <strong>後備策略</strong>: 為模型故障實作後備機制
- <strong>更新機制</strong>: 規劃模型更新及版本管理
- <strong>安全性</strong>: 為 Edge AI 應用程式實作適當的安全措施

## 與 Edge AI 架構整合

### ONNX Runtime
- <strong>跨平台部署</strong>: 在不同的邊緣平台部署 ONNX 模型
- <strong>硬件最佳化</strong>: 運用 ONNX Runtime 的硬件專屬最佳化功能
- <strong>流動裝置支援</strong>: 在智能手機及平板電腦應用程式中使用 ONNX Runtime Mobile
- **IoT 整合**: 使用 ONNX Runtime 輕量型發行版本在 IoT 裝置上部署

### Windows ML
- **Windows 裝置**: 針對 Windows 邊緣裝置及電腦進行最佳化
- **NPU 加速**: 運用 Windows 裝置上的神經處理器
- **DirectML**: 在 Windows 平台上使用 DirectML 進行 GPU 加速
- **UWP 整合**: 與通用 Windows 平台應用程式整合

### TensorFlow Lite
- <strong>流動裝置最佳化</strong>: 在流動及嵌入式裝置上部署 TensorFlow Lite 模型
- <strong>硬件委派程式</strong>: 使用專用硬件委派程式進行加速
- <strong>微控制器</strong>: 使用 TensorFlow Lite Micro 在微控制器上部署
- <strong>跨平台支援</strong>: 在 Android、iOS 及嵌入式 Linux 系統上部署

### Azure IoT Edge
- <strong>雲端與邊緣混合運作</strong>: 結合雲端訓練與邊緣推論
- <strong>模組部署</strong>: 將 AI 模型部署為 IoT Edge 模組
- <strong>裝置管理</strong>: 遠端管理邊緣裝置及模型更新
- <strong>遙測</strong>: 從邊緣部署收集效能資料及模型指標

## 進階 Edge AI 應用場景

### 多模型部署
- <strong>模型集成</strong>: 部署多個模型以提升準確度或提供備援
- **A/／B 測試**: 在邊緣裝置上同時測試不同模型
- <strong>動態選擇</strong>: 根據裝置目前的狀況選擇模型
- <strong>資源共用</strong>: 最佳化多個已部署模型的資源使用量

### 聯邦式學習
- <strong>分散式訓練</strong>: 在多部邊緣裝置上訓練模型
- <strong>保護私隱</strong>: 將訓練資料保留在本機，同時分享模型改進成果
- <strong>協作式學習</strong>: 讓裝置從集體經驗中學習
- <strong>邊緣與雲端協調</strong>: 協調邊緣裝置與雲端基礎架構之間的學習

### 即時處理
- <strong>串流處理</strong>: 在邊緣裝置上處理連續資料串流
- <strong>低延遲推論</strong>: 將推論延遲降至最低
- <strong>批次處理</strong>: 在邊緣裝置上有效處理資料批次
- <strong>自適應處理</strong>: 根據裝置目前的能力調整處理方式

## Edge AI 開發疑難排解

### 常見問題
- <strong>記憶體限制</strong>: 模型對目標裝置的記憶體而言過大
- <strong>推論速度</strong>: 模型推論速度未能滿足即時需求
- <strong>準確度下降</strong>: 最佳化令模型準確度降低至無法接受的程度
- <strong>硬件相容性</strong>: 模型與目標硬件不相容

### 偵錯策略
- <strong>效能剖析</strong>: 使用 AI Toolkit 的追蹤功能找出效能瓶頸
- <strong>資源監察</strong>: 在開發期間監察記憶體及 CPU 使用量
- <strong>逐步測試</strong>: 逐步測試最佳化措施，以找出問題所在
- <strong>硬件模擬</strong>: 使用開發工具模擬目標硬件

### 最佳化方案
- <strong>進一步量化</strong>: 套用更進取的量化技術
- <strong>模型架構</strong>: 考慮採用其他針對邊緣裝置最佳化的模型架構
- <strong>前處理最佳化</strong>: 針對邊緣裝置限制最佳化資料前處理
- <strong>推論最佳化</strong>: 使用硬件專屬的推論最佳化功能

## 資源及後續步驟

### 官方說明文件
- [AI Toolkit 開發人員說明文件](https://aka.ms/AIToolkit/doc)
- [安裝及設定指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code Intelligent Apps 說明文件](https://code.visualstudio.com/docs/intelligentapps)
- [從 GitHub Models 遷移至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models 端點](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry 模型退役時間表](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [從 Azure AI Inference SDK 遷移至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) 說明文件](https://modelcontextprotocol.io/)

### 社群及支援
- [AI Toolkit GitHub 儲存庫](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub 問題回報及功能建議](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry Discord 社群](https://aka.ms/azureaifoundry/discord)
- [VS Code 擴充功能市集](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### 技術資源
- [ONNX Runtime 說明文件](https://onnxruntime.ai/)
- [Ollama 說明文件](https://ollama.ai/)
- [Windows ML 說明文件](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry 說明文件](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### 學習途徑
- [Edge AI 基礎課程](../Module01/README.md)
- [小型語言模型指南](../Module02/README.md)
- [邊緣部署策略](../Module03/README.md)
- [Windows Edge AI 開發](./windowdeveloper.md)

### 其他資源
- <strong>儲存庫統計資料</strong>: 超過 1.8k 個星號、150 多個分支、18 名以上貢獻者
- <strong>授權條款</strong>: MIT 授權條款
- <strong>安全性</strong>: 適用 Microsoft 安全性政策
- <strong>遙測</strong>: 遵從 VS Code 遙測設定

## 結論

適用於 Visual Studio Code 的 AI Toolkit 是一個全面的現代 AI 開發平台，提供精簡的代理程式開發功能，對 Edge AI 應用程式尤其有用。此工具套件的模型目錄支援 Microsoft Foundry Models、Anthropic、OpenAI 及 Google 等提供者，並可透過 ONNX 和 Ollama 在本機執行，為各種邊緣部署情境提供所需的靈活性。

此工具套件的優勢在於其整合式方法：從 Playground 中探索及試驗模型，到使用 Prompt Builder 進行進階代理程式開發、全面的評估功能，以及順暢整合 MCP 工具。對 Edge AI 開發人員而言，這代表可在部署至邊緣裝置前，快速建立原型並測試 AI 代理程式，並能迅速反覆改進及針對資源有限的環境進行最佳化。

Edge AI 開發的主要優勢包括：
- <strong>快速試驗</strong>: 在決定部署至邊緣裝置前，快速測試模型及代理程式
- <strong>多提供者靈活性</strong>: 存取不同來源的模型，找出最佳邊緣解決方案
- <strong>本機開發</strong>: 使用 ONNX 及 Ollama 進行離線且能保障私隱的開發測試
- <strong>可投入生產環境</strong>: 產生可供投入生產環境的程式碼，並透過 MCP 與外部工具整合
- <strong>全面評估</strong>: 使用內置及自訂指標驗證 Edge AI 效能

隨着 AI 持續朝向邊緣部署發展，適用於 VS Code 的 AI Toolkit 提供所需的開發環境及工作流程，協助開發人員為資源有限的環境建置、測試及最佳化智能應用程式。無論您正在開發 IoT 解決方案、流動 AI 應用程式，還是嵌入式智能系統，此工具套件全面的功能及整合式工作流程都能支援 Edge AI 開發的整個生命週期。

隨着持續開發及活躍社群的支持 (GitHub 星號超過 1.8k 個)，AI Toolkit 仍然處於 AI 開發工具的前沿，不斷演進以滿足現代 AI 開發人員為邊緣部署情境建置應用程式的需要。

[下一步：Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->