# Visual Studio Code 的 AI Toolkit：Edge AI 開發指南

## 簡介

歡迎閱讀這份完整指南，了解如何在 Edge AI 開發中使用 Visual Studio Code 的 AI Toolkit。隨著人工智慧從集中式雲端運算轉向分散式邊緣裝置，開發人員需要功能強大且整合完善的工具，以因應邊緣部署的獨特挑戰，從資源限制到離線作業需求皆是如此。

Visual Studio Code 的 AI Toolkit 透過提供專為建置、測試及最佳化可在邊緣裝置上高效執行的 AI 應用程式而設計的完整開發環境，填補了這項差距。無論您是為 IoT 感測器、行動裝置、嵌入式系統或邊緣伺服器進行開發，這個工具組都能在熟悉的 VS Code 環境中簡化整個開發工作流程。

本指南將帶您認識在 Edge AI 專案中運用 AI Toolkit 的重要概念、工具及最佳做法，涵蓋從初步模型選擇到正式環境部署的各個階段。

## 概觀

Visual Studio Code 的 AI Toolkit 是一款功能強大的擴充功能，可簡化代理程式開發與 AI 應用程式建立流程。此工具組提供完整功能，讓您探索、評估及部署來自 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等提供者的 AI 模型，同時支援使用 ONNX 和 Ollama 在本機執行模型。

AI Toolkit 的特色在於全面涵蓋整個 AI 開發生命週期。傳統 AI 開發工具通常只著重於單一面向，而 AI Toolkit 則提供整合式環境，涵蓋模型探索、實驗、代理程式開發、評估及部署，全部都能在熟悉的 VS Code 環境中完成。

此平台專為快速原型開發及正式環境部署而設計，具備提示詞產生、快速入門範本、無縫 MCP (Model Context Protocol) 工具整合及豐富的評估功能。對 Edge AI 開發而言，這表示您可以有效率地開發、測試及最佳化適用於邊緣部署情境的 AI 應用程式，同時在 VS Code 中完成完整的開發工作流程。

## 學習目標

完成本指南後，您將能夠：

### 核心能力
- <strong>安裝及設定</strong> Visual Studio Code 的 AI Toolkit，以支援 Edge AI 開發工作流程
- <strong>瀏覽並運用</strong> AI Toolkit 介面，包括模型目錄、遊樂場及代理程式建立器
- <strong>選擇並評估</strong> 適合邊緣部署的 AI 模型，並考量效能與資源限制
- <strong>轉換及最佳化</strong> 使用 ONNX 格式及量化技術，為邊緣裝置最佳化模型

### Edge AI 開發技能
- <strong>設計及實作</strong> 運用整合式開發環境開發 Edge AI 應用程式
- <strong>執行模型測試</strong> 使用本機推論及資源監控，在類似邊緣環境的條件下進行測試
- <strong>建立及自訂</strong> 針對邊緣部署情境最佳化的 AI 代理程式
- <strong>評估模型效能</strong> 使用與邊緣運算相關的指標 (延遲、記憶體用量、準確度)

### 最佳化與部署
- <strong>套用量化與剪枝</strong> 技術，以縮小模型大小，同時維持可接受的效能
- <strong>最佳化模型</strong> 以適用於特定邊緣硬體平台，包括 CPU、GPU 和 NPU 加速
- <strong>實作最佳做法</strong> 以進行 Edge AI 開發，包括資源管理及備援策略
- <strong>準備模型與應用程式</strong> 以部署至正式環境中的邊緣裝置

### 進階 Edge AI 概念
- **整合邊緣 AI 架構** 包括 ONNX Runtime、Windows ML 和 TensorFlow Lite
- <strong>實作多模型架構</strong> 以及適用於邊緣環境的聯邦式學習情境
- **疑難排解常見的 Edge AI 問題** 包括記憶體限制、推論速度及硬體相容性
- <strong>設計監控與記錄</strong> 策略，適用於正式環境中的 Edge AI 應用程式

### 實際應用
- **建置端對端 Edge AI 解決方案** 涵蓋從模型選擇到部署的流程
- <strong>展現熟練度</strong> 掌握邊緣專屬的開發工作流程及最佳化技術
- <strong>應用所學概念</strong> 於真實世界的 Edge AI 使用案例，包括 IoT、行動裝置及嵌入式應用程式
- <strong>評估並比較</strong> 不同的 Edge AI 部署策略及其取捨

## Edge AI 開發的重要功能

### 1. 模型目錄與探索
- <strong>多提供者支援</strong>: 瀏覽並存取 Microsoft Foundry Models、Anthropic、OpenAI、Google 及其他提供者的 AI 模型
- <strong>本機模型整合</strong>: 簡化探索適用於邊緣部署的 ONNX 和 Ollama 模型
- **Microsoft Foundry Models**: 使用 Foundry 專案端點及 API 金鑰或 Microsoft Entra 驗證，連線至已部署的模型
- <strong>模型比較</strong>: 並列比較模型，找出最符合邊緣裝置限制的選擇

### 2. 互動式遊樂場
- <strong>互動式測試環境</strong>: 在受控環境中快速試用模型功能
- <strong>多模態支援</strong>: 使用邊緣情境常見的影像、文字及其他輸入進行測試
- <strong>即時實驗</strong>: 立即取得模型回應及效能的回饋
- <strong>參數最佳化</strong>: 微調模型參數，以符合邊緣部署需求

### 3. 提示詞 (代理程式) 建立器
- <strong>自然語言產生</strong>: 使用自然語言描述產生起始提示詞
- <strong>反覆改進</strong>: 根據模型回應及效能改善提示詞
- <strong>任務分解</strong>: 使用提示詞串接及結構化輸出，拆解複雜任務
- <strong>變數支援</strong>: 在提示詞中使用變數，讓代理程式能動態調整行為
- <strong>正式環境程式碼產生</strong>: 產生可供正式環境使用的程式碼，以加速應用程式開發

### 4. 批次執行與評估
- <strong>多模型測試</strong>: 同時在選取的多個模型上執行多個提示詞
- <strong>有效率地大規模測試</strong>: 有效率地測試各種輸入與設定
- <strong>自訂測試案例</strong>: 使用測試案例執行代理程式，以驗證功能
- <strong>效能比較</strong>: 比較不同模型與設定的結果

### 5. 使用資料集進行模型評估
- <strong>標準指標</strong>: 使用內建評估器測試 AI 模型 (F1 分數、相關性、相似度、一致性)
- <strong>自訂評估器</strong>: 為特定使用案例建立自己的評估指標
- <strong>資料集整合</strong>: 使用完整資料集測試模型
- <strong>效能測量</strong>: 量化模型效能，作為邊緣部署決策的依據

### 6. 微調功能
- <strong>模型自訂</strong>: 針對特定使用案例及領域自訂模型
- <strong>專業領域調適</strong>: 讓模型適應專業領域及需求
- <strong>邊緣最佳化</strong>: 專門針對邊緣部署限制微調模型
- <strong>領域專屬訓練</strong>: 建立專為特定邊緣使用案例量身打造的模型

### 7. MCP 工具整合
- <strong>外部工具連線</strong>: 透過 Model Context Protocol 伺服器將代理程式連線至外部工具
- <strong>實際操作</strong>: 讓代理程式能查詢資料庫、存取 API 或執行自訂邏輯
- **現有 MCP 伺服器**: 使用透過命令 (stdio) 或 HTTP (server-sent event) 通訊協定提供的工具
- **自訂 MCP 開發**: 在代理程式建立器中建置及建立新的 MCP 伺服器基礎架構，並進行測試

### 8. 代理程式開發與測試
- <strong>函式呼叫支援</strong>: 讓代理程式能動態呼叫外部函式
- <strong>即時整合測試</strong>: 透過即時執行及工具使用測試整合功能
- <strong>代理程式版本管理</strong>: 為代理程式進行版本控制，並支援比較評估結果
- <strong>偵錯與追蹤</strong>: 提供本機追蹤及偵錯功能，協助開發代理程式

## Edge AI 開發工作流程

### 階段 1：模型探索與選擇
1. <strong>探索模型目錄</strong>: 使用模型目錄尋找適合邊緣部署的模型
2. <strong>比較效能</strong>: 根據大小、準確度及推論速度評估模型
3. <strong>在本機測試</strong>: 使用 Ollama 或 ONNX 模型，在邊緣部署前於本機進行測試
4. <strong>評估資源需求</strong>: 判定目標邊緣裝置所需的記憶體及運算資源

### 階段 2：模型最佳化
1. **轉換為 ONNX**: 將選取的模型轉換為 ONNX 格式，以相容於邊緣環境
2. <strong>套用量化</strong>: 透過 INT8 或 INT4 量化縮小模型大小
3. <strong>硬體最佳化</strong>: 針對目標邊緣硬體進行最佳化 (ARM、x86、專用加速器)
4. <strong>效能驗證</strong>: 驗證最佳化後的模型仍維持可接受的準確度

### 階段 3：應用程式開發
1. <strong>代理程式設計</strong>: 使用代理程式建立器建立針對邊緣最佳化的 AI 代理程式
2. <strong>提示詞工程</strong>: 開發能與較小型邊緣模型有效搭配運作的提示詞
3. <strong>整合測試</strong>: 在模擬的邊緣環境條件下測試代理程式
4. <strong>程式碼產生</strong>: 產生針對邊緣部署最佳化的正式環境程式碼

### 階段 4：評估與測試
1. <strong>批次評估</strong>: 測試多種設定，找出最佳邊緣設定
2. <strong>效能剖析</strong>: 分析推論速度、記憶體用量及準確度
3. <strong>邊緣模擬</strong>: 在類似目標邊緣部署環境的條件下進行測試
4. <strong>壓力測試</strong>: 評估各種負載條件下的效能

### 階段 5：部署準備
1. <strong>最終最佳化</strong>: 根據測試結果套用最終最佳化
2. <strong>部署封裝</strong>: 封裝模型與程式碼，以部署至邊緣環境
3. <strong>文件</strong>: 記錄部署需求及設定
4. <strong>監控設定</strong>: 準備邊緣部署所需的監控與記錄功能

## Edge AI 開發的目標對象

### Edge AI 開發人員
- 建置 AI 驅動的邊緣裝置及 IoT 解決方案的應用程式開發人員
- 將 AI 功能整合至資源受限裝置的嵌入式系統開發人員
- 為智慧型手機和平板電腦開發裝置端 AI 應用程式的行動裝置開發人員

### Edge AI 工程師
- 針對邊緣部署最佳化模型並管理推論管線的 AI 工程師
- 在分散式邊緣基礎架構中部署及管理 AI 模型的 DevOps 工程師
- 針對邊緣硬體限制最佳化 AI 工作負載的效能工程師

### 研究人員與教育工作者
- 開發適用於邊緣運算的高效率模型與演算法的 AI 研究人員
- 教授 Edge AI 概念並展示最佳化技術的教育工作者
- 學習 Edge AI 部署挑戰與解決方案的學生

## Edge AI 使用案例

### 智慧 IoT 裝置
- <strong>即時影像辨識</strong>: 在 IoT 攝影機及感測器上部署電腦視覺模型
- <strong>語音處理</strong>: 在智慧音箱上實作語音辨識及自然語言處理
- <strong>預測性維護</strong>: 在工業邊緣裝置上執行異常偵測模型
- <strong>環境監測</strong>: 部署用於環境應用的感測器資料分析模型

### 行動與嵌入式應用程式
- <strong>裝置端翻譯</strong>: 實作可離線運作的語言翻譯模型
- <strong>擴增實境</strong>: 為 AR 應用程式部署即時物件辨識及追蹤功能
- <strong>健康監測</strong>: 在穿戴式裝置及醫療設備上執行健康分析模型
- <strong>自主系統</strong>: 為無人機、機器人及車輛實作決策模型

### 邊緣運算基礎架構
- <strong>邊緣資料中心</strong>: 在邊緣資料中心部署 AI 模型，以支援低延遲應用程式
- **CDN 整合**: 將 AI 處理功能整合至內容傳遞網路
- **5G 邊緣運算**: 運用 5G 邊緣運算支援 AI 驅動的應用程式
- <strong>霧運算</strong>: 在霧運算環境中實作 AI 處理

## 安裝與設定

### 安裝擴充功能
直接從 Visual Studio Code Marketplace 安裝 AI Toolkit 擴充功能：

**擴充功能 ID**: `ms-windows-ai-studio.windows-ai-studio`

<strong>安裝方式</strong>:
1. **VS Code Marketplace**: 在擴充功能檢視中搜尋「AI Toolkit」
2. <strong>命令列</strong>: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. <strong>直接安裝</strong>: 從以下位置下載： [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Edge AI 開發的必要條件
- **Visual Studio Code**: 建議使用最新版本
- **Python 環境**: Python 3.8 以上版本及必要的 AI 程式庫
- **ONNX Runtime** (選用)：用於 ONNX 模型推論
- **Ollama** (選用)：用於提供本機模型服務
- <strong>硬體加速工具</strong>: CUDA、OpenVINO 或平台專屬加速器

### 初始設定
1. <strong>啟用擴充功能</strong>: 開啟 VS Code，並確認 AI Toolkit 顯示於活動列中
2. <strong>模型提供者設定</strong>: 設定 Microsoft Foundry Models、OpenAI、Anthropic 或其他模型提供者的存取權
3. <strong>本機環境</strong>: 設定 Python 環境並安裝必要套件
4. <strong>硬體加速</strong>: 設定 GPU/以及可用時的 NPU 加速
5. **MCP 整合**: 視需要設定 Model Context Protocol 伺服器

### 首次設定檢查清單
- [ ] 已安裝並啟用 AI Toolkit 擴充功能
- [ ] 可存取模型目錄並探索模型
- [ ] 遊樂場可正常運作並供模型測試使用
- [ ] 可存取代理程式建立器以開發提示詞
- [ ] 已設定本機開發環境
- [ ] 硬體加速 (若有提供) 已正確設定

## 開始使用 AI Toolkit

### 快速入門指南

本指南建議使用 Microsoft Foundry Models 作為雲端模型方案。GitHub Models 已於 2026 年 7 月 30 日停止服務，因此其遊樂場、目錄及推論 API 均已無法使用。請改用 Foundry 專案端點，以及 API 金鑰或 Microsoft Entra 驗證。

1. <strong>安裝</strong>: 請依照 [安裝指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) 為您的裝置設定 AI Toolkit
2. <strong>探索模型</strong>: 在擴充功能樹狀檢視中，選取 **目錄 > 模型** 以探索可用模型
3. **連線至 Foundry**: 在聊天檢視中，選取 <strong>管理語言模型</strong>, 選擇 <strong>新增模型</strong> > **Azure**, 並依照移轉指南中的說明，輸入 Foundry 專案端點及 API 金鑰。
4. <strong>遊樂場測試</strong>: 在任何模型卡片中，選取 <strong>在遊樂場中試用</strong> 開始試用模型功能

Foundry 專案端點與 OpenAI 相容的資源端點是不同的 URL。專案端點的格式如下： `https://<resource>.services.ai.azure.com/api/projects/<project>` 並搭配 Foundry 專案 SDK 使用。OpenAI SDK 則會連線至 `https://<resource>.openai.azure.com/openai/v1/`.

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

若應用程式直接使用 OpenAI SDK，請將 `model` 設為部署名稱。請將 `AZURE_INFERENCE_CREDENTIAL` 設為 Foundry API 金鑰，或改用 Microsoft Entra 權杖提供者。

**部署審查政策:** 此審查要求自 2026 年 12 月 12 日起至少有八個月的可用期限。只有在官方生命週期資訊顯示該部署在 2027 年 8 月 12 日之前不會遭到棄用時，才部署完全相符的正式發行 (GA) Microsoft Foundry 模型/版本/供應項目/區域。請查看即時的 [Microsoft Foundry 模型退役時程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) 和 [區域可用性](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)。退役日期晚於截止日期，並不能證明棄用日期也會較晚。如果來源無法證明符合所需的可用期限，請將部署保留為預留位置，且不要宣稱符合規定。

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

這可維持熟悉的 OpenAI SDK 工作流程：資源端點用來識別 Foundry 資源，環境變數用來提供金鑰，而 `model` 則用來指定部署。若要了解移轉詳細資訊，請參閱 [從 GitHub Models 移轉至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)，以及 [移轉至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### 逐步開發 Edge AI

#### 步驟 1：探索並選取模型
1. 在 VS Code 活動列中開啟 AI Toolkit 檢視
2. 瀏覽模型目錄，尋找適合部署於邊緣裝置的模型
3. 依提供者篩選 (Microsoft Foundry Models、ONNX、Ollama) ，並根據您的邊緣需求進行選擇
4. 使用 **在 Playground 中試用** 立即測試模型功能

#### 步驟 2：開發代理程式
1. 使用 **提示 (代理程式) 產生器** 建立針對邊緣裝置最佳化的 AI 代理程式
2. 使用自然語言描述產生起始提示
3. 根據模型回應反覆調整及精進提示
4. 整合 MCP 工具以提升代理程式功能

#### 步驟 3：測試與評估
1. 使用 <strong>批次執行</strong> 在選取的多個模型上測試多個提示
2. 使用測試案例執行代理程式，以驗證其功能
3. 使用內建或自訂指標評估準確度與效能
4. 比較不同模型和設定

#### 步驟 4：微調與最佳化
1. 針對特定邊緣使用案例自訂模型
2. 套用特定領域的微調
3. 針對邊緣部署限制進行最佳化
4. 為不同的代理程式設定建立版本並進行比較

#### 步驟 5：準備部署
1. 使用 Agent Builder 產生可供正式環境使用的程式碼
2. 設定供正式環境使用的 MCP 伺服器連線
3. 為邊緣裝置準備部署套件
4. 設定監視與評估指標

## AI Toolkit 範例 

試用我們的範例
這些 [AI Toolkit 範例](https://github.com/Azure-Samples/AI_Toolkit_Samples) 旨在協助開發人員和研究人員有效探索及實作 AI 解決方案。 

我們的範例包括：

範例程式碼：預先建置的範例，展示 AI 功能，例如訓練、部署模型，或將模型整合至應用程式。
文件：協助使用者了解 AI Toolkit 功能及其使用方式的指南和教學課程。
先決條件

- Visual Studio Code
- Visual Studio Code 適用的 AI Toolkit
- Microsoft Foundry 專案端點
- Foundry API 金鑰或 Microsoft Entra 驗證
- Foundry Local

## Edge AI 開發最佳做法

### 模型選擇
- <strong>大小限制</strong>: 選擇符合目標裝置記憶體限制的模型
- <strong>推論速度</strong>: 即時應用程式應優先選用推論速度快的模型
- <strong>準確度取捨</strong>: 在模型準確度與資源限制之間取得平衡
- <strong>格式相容性</strong>: 邊緣部署時優先選用 ONNX 或針對硬體最佳化的格式

### 最佳化技術
- <strong>量化</strong>: 使用 INT8 或 INT4 量化來縮小模型並提升速度
- <strong>修剪</strong>: 移除不必要的模型參數，以降低運算需求
- <strong>知識蒸餾</strong>: 建立效能可媲美大型模型的小型模型
- <strong>硬體加速</strong>: 在可用時利用 NPU、GPU 或專用加速器

### 開發工作流程
- <strong>反覆測試</strong>: 開發期間經常在類似邊緣裝置的條件下測試
- <strong>效能監視</strong>: 持續監視資源使用量和推論速度
- <strong>版本控制</strong>: 追蹤模型版本和最佳化設定
- <strong>文件</strong>: 記錄所有最佳化決策及效能取捨

### 部署考量
- <strong>資源監視</strong>: 在正式環境中監視記憶體、CPU 和電源使用量
- <strong>備援策略</strong>: 為模型故障實作備援機制
- <strong>更新機制</strong>: 規劃模型更新和版本管理
- <strong>安全性</strong>: 為 Edge AI 應用程式實作適當的安全措施

## 與 Edge AI 架構整合

### ONNX Runtime
- <strong>跨平台部署</strong>: 在不同的邊緣平台部署 ONNX 模型
- <strong>硬體最佳化</strong>: 運用 ONNX Runtime 的硬體專屬最佳化
- <strong>行動裝置支援</strong>: 使用 ONNX Runtime Mobile 開發智慧型手機和平板電腦應用程式
- **IoT 整合**: 使用 ONNX Runtime 的輕量型散發套件部署至 IoT 裝置

### Windows ML
- **Windows 裝置**: 針對 Windows 邊緣裝置和電腦進行最佳化
- **NPU 加速**: 利用 Windows 裝置上的神經處理器
- **DirectML**: 在 Windows 平台上使用 DirectML 進行 GPU 加速
- **UWP 整合**: 與通用 Windows 平台應用程式整合

### TensorFlow Lite
- <strong>行動裝置最佳化</strong>: 在行動裝置和嵌入式裝置上部署 TensorFlow Lite 模型
- <strong>硬體委派程式</strong>: 使用專用硬體委派程式進行加速
- <strong>微控制器</strong>: 使用 TensorFlow Lite Micro 部署至微控制器
- <strong>跨平台支援</strong>: 部署至 Android、iOS 和嵌入式 Linux 系統

### Azure IoT Edge
- <strong>雲端與邊緣混合式架構</strong>: 結合雲端訓練與邊緣推論
- <strong>模組部署</strong>: 將 AI 模型部署為 IoT Edge 模組
- <strong>裝置管理</strong>: 遠端管理邊緣裝置和模型更新
- <strong>遙測</strong>: 從邊緣部署收集效能資料和模型指標

## 進階 Edge AI 情境

### 多模型部署
- <strong>模型集成</strong>: 部署多個模型，以提高準確度或提供備援
- **A/B 測試**: 在邊緣裝置上同時測試不同模型
- <strong>動態選擇</strong>: 根據目前的裝置狀況選擇模型
- <strong>資源共用</strong>: 最佳化多個已部署模型的資源使用量

### 聯邦式學習
- <strong>分散式訓練</strong>: 跨多個邊緣裝置訓練模型
- <strong>隱私保護</strong>: 將訓練資料保留在本機，同時分享模型改進成果
- <strong>協同學習</strong>: 讓裝置從集體經驗中學習
- <strong>邊緣與雲端協調</strong>: 協調邊緣裝置與雲端基礎結構之間的學習

### 即時處理
- <strong>串流處理</strong>: 在邊緣裝置上處理連續資料串流
- <strong>低延遲推論</strong>: 將推論延遲降至最低
- <strong>批次處理</strong>: 在邊緣裝置上有效率地處理批次資料
- <strong>調適型處理</strong>: 根據目前的裝置能力調整處理方式

## Edge AI 開發疑難排解

### 常見問題
- <strong>記憶體限制</strong>: 模型對目標裝置的記憶體而言過大
- <strong>推論速度</strong>: 模型推論速度太慢，無法符合即時需求
- <strong>準確度下降</strong>: 最佳化導致模型準確度無法接受地降低
- <strong>硬體相容性</strong>: 模型與目標硬體不相容

### 偵錯策略
- <strong>效能分析</strong>: 使用 AI Toolkit 的追蹤功能找出效能瓶頸
- <strong>資源監視</strong>: 在開發期間監視記憶體和 CPU 使用量
- <strong>漸進式測試</strong>: 逐步測試最佳化項目，以找出問題所在
- <strong>硬體模擬</strong>: 使用開發工具模擬目標硬體

### 最佳化解決方案
- <strong>進一步量化</strong>: 套用更積極的量化技術
- <strong>模型架構</strong>: 考慮改用針對邊緣裝置最佳化的其他模型架構
- <strong>前處理最佳化</strong>: 針對邊緣裝置限制最佳化資料前處理
- <strong>推論最佳化</strong>: 使用硬體專屬的推論最佳化

## 資源與後續步驟

### 官方文件
- [AI Toolkit 開發人員文件](https://aka.ms/AIToolkit/doc)
- [安裝與設定指南](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [VS Code 智慧型應用程式文件](https://code.visualstudio.com/docs/intelligentapps)
- [從 GitHub Models 移轉至 Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Microsoft Foundry Models 端點](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Microsoft Foundry 模型退役時程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [從 Azure AI Inference SDK 移轉至 OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [開始使用 Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [模型內容通訊協定 (MCP) 文件](https://modelcontextprotocol.io/)

### 社群與支援
- [AI Toolkit GitHub 存放庫](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub 問題與功能要求](https://aka.ms/AIToolkit/feedback)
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
- <strong>存放庫統計資料</strong>: 1.8k+ 顆星、150+ 個分支、18+ 位貢獻者
- <strong>授權</strong>: MIT 授權
- <strong>安全性</strong>: 適用 Microsoft 安全性政策
- <strong>遙測</strong>: 遵循 VS Code 遙測設定

## 結論

Visual Studio Code 適用的 AI Toolkit 是一個完整的現代 AI 開發平台，提供簡化的代理程式開發功能，對 Edge AI 應用程式尤其有價值。工具組的模型目錄支援 Microsoft Foundry Models、Anthropic、OpenAI 和 Google 等提供者，並透過 ONNX 和 Ollama 支援本機執行，因此能靈活因應各種邊緣部署情境。

工具組的優勢在於整合式的方法——從在 Playground 中探索及試驗模型，到使用 Prompt Builder 進行進階代理程式開發、提供完整的評估功能，以及無縫整合 MCP 工具。對 Edge AI 開發人員而言，這代表可在邊緣部署前快速建立原型並測試 AI 代理程式，還能迅速反覆調整，並針對資源受限的環境進行最佳化。

Edge AI 開發的主要優勢包括：
- <strong>快速試驗</strong>: 在決定部署至邊緣裝置前，快速測試模型和代理程式
- <strong>多提供者彈性</strong>: 存取來自不同來源的模型，尋找最佳的邊緣解決方案
- <strong>本機開發</strong>: 使用 ONNX 和 Ollama 進行離線且保護隱私的開發測試
- <strong>正式環境就緒</strong>: 產生可供正式環境使用的程式碼，並透過 MCP 與外部工具整合
- <strong>完整評估</strong>: 使用內建和自訂指標驗證 Edge AI 效能

隨著 AI 持續朝邊緣部署情境發展，VS Code 適用的 AI Toolkit 提供了開發環境和工作流程，讓您能為資源受限的環境建置、測試及最佳化智慧型應用程式。無論您正在開發 IoT 解決方案、行動 AI 應用程式或嵌入式智慧系統，工具組完整的功能集和整合式工作流程都能支援 Edge AI 開發的整個生命週期。

隨著持續開發及活躍的社群 (GitHub 上有 1.8k+ 顆星)，AI Toolkit 仍是 AI 開發工具的先驅，不斷演進以滿足現代 AI 開發人員打造邊緣部署情境所需的各項需求。

[下一步：Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->