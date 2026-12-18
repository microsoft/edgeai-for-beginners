# 工作坊筆記本

> **透過互動式 Jupyter Notebook 動手學習 Edge AI**
>
> 循序漸進、自定步調的教學，使用 Microsoft Foundry Local 和小型語言模型，從基本聊天完成逐步學習進階多代理系統。

---

## 📖 簡介

歡迎使用 **EdgeAI for Beginners 工作坊筆記本** 系列。這些互動式 Jupyter Notebook 提供實作學習體驗，讓你即時編寫、執行和試驗 Edge AI 程式碼。

### 為甚麼選用 Jupyter Notebook？

有別於傳統教學，這些筆記本提供：

- <strong>互動式學習</strong>: 執行程式碼儲存格並即時查看結果
- <strong>試驗</strong>: 修改參數並即時觀察變化
- <strong>文件說明</strong>: 行內解說和 Markdown 儲存格會引導你理解各個概念
- <strong>可重現性</strong>: 可供參考和重用的完整運作範例
- <strong>視覺化</strong>: 直接查看效能指標、嵌入向量和結果

### 這些筆記本有何特別之處？

每本筆記本均按照 <strong>適用於正式環境的最佳實務</strong>:

✅ <strong>全面的錯誤處理</strong> - 妥善處理降級情況，並提供清晰的錯誤訊息  
✅ <strong>類型提示和文件說明</strong> - 清晰的函式簽署和文件字串  
✅ <strong>效能監察</strong> - 追蹤 Token 用量和量度延遲  
✅ <strong>模組化設計</strong> - 可重用的模式，方便你按專案需要調整  
✅ <strong>循序漸進的複雜程度</strong> - 有系統地建基於之前的課堂內容

---

## 🎯 學習目標

### 你將培養的核心技能

完成這些筆記本後，你將掌握：

1. **本機 AI 服務管理**
   - 設定和管理 Microsoft Foundry Local 服務
   - 為你的硬件選擇並載入合適的模型
   - 監察資源用量並最佳化效能
   - 處理服務探索和健康檢查

2. **AI 應用程式開發**
   - 在本機實作與 OpenAI 相容的聊天完成
   - 建構串流介面，提升使用者體驗
   - 為小型語言模型設計有效提示
   - 將本機模型整合至應用程式

3. **檢索增強生成 (RAG)**
   - 使用向量嵌入建立語意搜尋
   - 以特定領域文件作為 LLM 回應的依據
   - 使用 RAGAS 指標評估 RAG 質素
   - 由原型擴展至正式環境

4. <strong>效能最佳化</strong>
   - 有系統地為多個模型進行基準測試
   - 量度延遲、吞吐量和首個 Token 所需時間
   - 比較小型語言模型與大型語言模型
   - 根據效能選擇最佳模型/質素方面的取捨

5. <strong>多代理協調</strong>
   - 為不同任務設計專門代理
   - 實作代理記憶和上下文管理
   - 在複雜工作流程中協調多個代理
   - 建立協調器模式，促進代理協作

6. <strong>智能模型路由</strong>
   - 實作意圖偵測和模式比對
   - 自動將查詢路由至合適模型
   - 建構多步驟管線 (規劃 → 執行 → 改進)
   - 設計可擴展的模型即工具架構

---

## 🎓 學習成果

### 你將建構的項目

| 筆記本 | 成果 | 展示技能 | 難度 |
|----------|-------------|---------------------|------------|
| **第 01 節** | 支援串流的聊天應用程式 | 服務設定、基本完成、串流使用者體驗 | ⭐ 初級 |
| **第 02 節 (RAG)** | 附有評估功能的 RAG 管線 | 嵌入向量、語意搜尋、質素指標 | ⭐⭐ 中級 |
| **第 02 節 (評估)** | RAG 質素評估器 | RAGAS 指標、有系統的評估 | ⭐⭐ 中級 |
| **第 03 節** | 多模型基準測試 | 效能量度、模型比較 | ⭐⭐ 中級 |
| **第 04 節** | 小型語言模型與大型語言模型比較器 | 取捨分析、最佳化策略 | ⭐⭐⭐ 高級 |
| **第 05 節** | 多代理協調器 | 代理設計、記憶、協調 | ⭐⭐⭐ 高級 |
| **第 06 節 (路由器)** | 智能路由系統 | 意圖偵測、模型選擇 | ⭐⭐⭐ 高級 |
| **第 06 節 (管線)** | 多步驟管線 | 規劃/執行/改進工作流程 | ⭐⭐⭐ 高級 |

### 能力進程

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 工作坊時間表

### 🚀 半日工作坊 (3.5 小時)

**適合：團隊培訓、編程馬拉松、大會工作坊**

| 時間 | 時長 | 課堂 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 30 分鐘 | 設定和簡介 | 環境設定、安裝 Foundry Local | 安裝相依套件、確認設定 |
| **0:30** | 30 分鐘 | 第 01 節 | 基本聊天完成、串流 | 執行筆記本、修改提示 |
| **1:00** | 45 分鐘 | 第 02 節 | RAG 管線、嵌入向量、評估 | 建構 RAG 系統、測試查詢 |
| **1:45** | 15 分鐘 | 休息 | ☕ 咖啡和問答 | — |
| **2:00** | 30 分鐘 | 第 03 節 | 多模型基準測試 | 比較 3 個或以上模型 |
| **2:30** | 30 分鐘 | 第 04 節 | 小型與大型語言模型的取捨 | 分析效能/質素 |
| **3:00** | 30 分鐘 | 第 05 至 06 節 | 多代理系統和路由 | 探索進階模式 |

<strong>成果</strong>: 參加者將帶走 6 個可運作的 Edge AI 應用程式，以及適用於正式環境的程式碼模式。

---

### 🎓 全日工作坊 (6 小時)

**適合：深入培訓、訓練營、大學課程**

| 時間 | 時長 | 課堂 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 45 分鐘 | 設定和理論 | 環境設定、Edge AI 基礎 | 安裝、確認、討論使用案例 |
| **0:45** | 45 分鐘 | 第 01 節 | 深入了解聊天完成 | 實作基本聊天和串流聊天 |
| **1:30** | 30 分鐘 | 休息 | ☕ 咖啡和交流 | — |
| **2:00** | 60 分鐘 | 第 02 節 (兩者) | RAG 管線 + RAGAS 評估 | 建構完整 RAG 系統 |
| **3:00** | 30 分鐘 | 實作實驗 1 | 為你的領域自訂 RAG | 應用於自己的文件 |
| **3:30** | 30 分鐘 | 午膳 | 🍽️ | — |
| **4:00** | 45 分鐘 | 第 03 節 | 基準測試方法 | 有系統地比較模型 |
| **4:45** | 45 分鐘 | 第 04 節 | 最佳化策略 | 小型與大型語言模型分析 |
| **5:30** | 60 分鐘 | 第 05 至 06 節 | 進階協調 | 多代理系統、路由 |
| **6:30** | 30 分鐘 | 實作實驗 2 | 建構自訂代理系統 | 設計自己的協調器 |

<strong>成果</strong>: 深入掌握 Edge AI 模式，並完成 2 個自訂專案。

---

### 📚 自定步調學習 (2 週)

**適合：個人學習者、網上課程、自學**

#### 第 1 週：基礎 (6 小時)

| 日子 | 重點 | 時長 | 筆記本 | 功課 |
|-----|-------|----------|-----------|----------|
| <strong>星期一</strong> | 設定和基礎 | 1.5 小時 | 第 01 節 | 修改提示、測試串流 |
| <strong>星期三</strong> | RAG 基礎 | 2 小時 | 第 02 節 (兩者) | 加入自己的文件 |
| <strong>星期五</strong> | 基準測試 | 1.5 小時 | 第 03 節 | 比較其他模型 |
| <strong>星期六</strong> | 複習和練習 | 1 小時 | 第 1 週全部內容 | 完成練習、除錯 |

#### 第 2 週：進階 (5 小時)

| 日子 | 重點 | 時長 | 筆記本 | 功課 |
|-----|-------|----------|-----------|----------|
| <strong>星期一</strong> | 最佳化 | 1.5 小時 | 第 04 節 | 記錄取捨 |
| <strong>星期三</strong> | 多代理系統 | 2 小時 | 第 05 節 | 設計自訂代理 |
| <strong>星期五</strong> | 智能路由 | 1.5 小時 | 第 06 節 (兩者) | 建構路由邏輯 |
| <strong>星期六</strong> | 期末專案 | 2 小時 | 整合 | 結合多種模式 |

<strong>成果</strong>: 精通 Edge AI 模式，並完成作品集專案。

---

## 📔 筆記本介紹

### 📘 第 01 節：聊天入門
<strong>檔案</strong>: `session01_chat_bootstrap.ipynb`  
<strong>時長</strong>: 20 至 30 分鐘  
<strong>先備知識</strong>: 無  
<strong>難度</strong>: ⭐ 初級

<strong>你將學到</strong>:
- 安裝和設定 Foundry Local Python SDK
- 使用 `FoundryLocalManager` 進行自動服務探索
- 使用與 OpenAI 相容的 API 實作基本聊天完成
- 建構串流回應，提升使用者體驗
- 妥善處理錯誤和服務無法使用的情況

<strong>主要概念</strong>: 服務管理、聊天完成、串流、錯誤處理

<strong>你將建構</strong>: 支援串流功能的互動式聊天應用程式

---

### 📗 第 02 節：RAG 管線
<strong>檔案</strong>: `session02_rag_pipeline.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 01 節  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學到</strong>:
- 實作檢索增強生成 (RAG) 模式
- 使用 sentence-transformers 建立向量嵌入
- 使用餘弦相似度建構語意搜尋
- 以領域文件作為 LLM 回應的依據
- 使用匯入保護處理可選相依套件

<strong>主要概念</strong>: RAG 架構、嵌入向量、語意搜尋、向量相似度

<strong>你將建構</strong>: 以文件為依據的問答系統

---

### 📗 第 02 節：使用 RAGAS 評估 RAG
<strong>檔案</strong>: `session02_rag_eval_ragas.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 02 節 RAG 管線  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學到</strong>:
- 使用業界標準指標評估 RAG 質素
- 量度上下文相關性、答案相關性和忠實度
- 使用 RAGAS 架構進行有系統的評估
- 找出並修正 RAG 質素問題
- 為你的領域建構評估資料集

<strong>主要概念</strong>: RAG 評估、RAGAS 指標、質素量度、有系統的測試

<strong>你將建構</strong>: RAG 質素評估架構

---

### 📙 第 03 節：OSS 模型基準測試
<strong>檔案</strong>: `session03_benchmark_oss_models.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 01 節  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學到</strong>:
- 有系統地為多個模型進行基準測試
- 量度延遲、吞吐量和首個 Token 所需時間
- 在模型失效時實作妥善降級處理
- 比較不同模型系列的效能
- 將基準測試結果視覺化並加以分析

<strong>主要概念</strong>: 效能基準測試、延遲量度、模型比較、統計分析

<strong>你將建構</strong>: 多模型基準測試套件

---

### 📙 第 04 節：模型比較 (小型語言模型與大型語言模型)
<strong>檔案</strong>: `session04_model_compare.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 01、03 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學到</strong>:
- 比較小型語言模型與大型語言模型
- 分析效能與質素之間的取捨
- 量度適用於邊緣裝置的指標
- 根據部署限制選擇最佳模型
- 記錄模型選擇的決策準則

<strong>主要概念</strong>: 模型選擇、取捨分析、最佳化策略、部署規劃

<strong>你將建構</strong>: 小型與大型語言模型比較架構

---

### 📕 第 05 節：多代理協調器
<strong>檔案</strong>: `session05_agents_orchestrator.ipynb`  
<strong>時長</strong>: 45 至 60 分鐘  
<strong>先備知識</strong>: 第 01 至 02 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學到</strong>:
- 為不同任務設計專門代理
- 實作代理記憶和上下文管理
- 建立協調器模式，促進代理協作
- 處理代理之間的通訊和交接
- 監察多代理系統的效能

<strong>主要概念</strong>: 代理架構、協調器模式、記憶管理、代理協調

<strong>你將建構</strong>: 包含協調器和專門代理的多代理系統

---

### 📕 第 06 節：模型路由器
<strong>檔案</strong>: `session06_models_router.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 01、03 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學到</strong>:
- 實作意圖偵測和模式比對
- 建構以關鍵字為基礎的模型路由
- 自動將查詢路由至合適模型
- 設定多模型登錄表
- 監察路由決策和效能

<strong>主要概念</strong>: 意圖偵測、模型路由、模式比對、智能選擇

<strong>你將建構</strong>: 智能模型路由系統

---

### 📕 第 06 節：多步驟管線
<strong>檔案</strong>: `session06_models_pipeline.ipynb`  
<strong>時長</strong>: 30 至 45 分鐘  
<strong>先備知識</strong>: 第 01 節、第 06 節路由器  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學到</strong>:
- 建構多步驟 AI 管線 (規劃 → 執行 → 改進)
- 整合路由器以智能選擇模型
- 實作管線錯誤處理和復原
- 監察管線效能和各個階段
- 設計可擴展的模型即工具架構

<strong>主要概念</strong>: 管線架構、多階段處理、錯誤復原、可擴展模式

<strong>你將建構</strong>: 具備路由功能的多步驟智能管線

---

## 🚀 開始使用

### 先備知識

<strong>系統需求</strong>:
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>記憶體</strong>: 最低 8GB，建議 16GB 或以上
- <strong>儲存空間</strong>: 模型需要 10GB 或以上可用空間
- <strong>硬件</strong>: 支援 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 可選

<strong>軟件需求</strong>:
- **Python 3.11+** 及 pip
- **Jupyter Notebook** 或 **VS Code** 及 Jupyter 擴充功能
- **Microsoft Foundry Local** 已安裝及設定
- **Git** (用來複製儲存庫)

### 安裝步驟

#### 1. 安裝 Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

<strong>驗證安裝</strong>:
```bash
foundry --version
```

#### 2. 設定 Python 環境

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 啟動 Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. 啟動 Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### 快速驗證

在 Python 儲存格中執行以下程式碼，以驗證設定：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

<strong>預期輸出</strong>: 本機模型傳回的問候回應。

---

## 📝 工作坊最佳做法

### 導師須知

<strong>工作坊前</strong>:
- ✅ 提前 1 星期發送安裝指引
- ✅ 在目標硬件上測試所有 Notebook
- ✅ 為常見問題準備疑難排解指南
- ✅ 準備後備模型 (如果 phi-4-mini 無法使用，便改用 phi-3.5-mini)
- ✅ 設定共用聊天頻道以解答問題

<strong>工作坊期間</strong>:
- ✅ 先快速檢查環境 (5 分鐘)
- ✅ 立即分享疑難排解資源
- ✅ 鼓勵嘗試及修改
- ✅ 善用休息時間 (每 2 節課後)
- ✅ 安排助教提供一對一協助

<strong>工作坊後</strong>:
- ✅ 分享完整可用的 Notebook 及解答
- ✅ 提供更多資源的連結
- ✅ 建立意見調查以作改進
- ✅ 開放答疑時間以解答後續問題

### 學員須知

<strong>盡量提升學習成效</strong>:
- ✅ 在工作坊開始前完成設定
- ✅ 親自執行每個程式碼儲存格 (不要只看)
- ✅ 嘗試不同參數及提示
- ✅ 記下心得及注意事項
- ✅ 遇到困難時提出問題 (其他人可能也有相同疑問)

<strong>應避免的常見陷阱</strong>:
- ❌ 跳過儲存格的執行順序 (請按順序執行)
- ❌ 沒有仔細閱讀錯誤訊息
- ❌ 未理解內容便匆忙完成
- ❌ 忽略 Markdown 說明
- ❌ 沒有儲存修改過的 Notebook

<strong>除錯提示</strong>:
1. <strong>服務未執行</strong>: 檢查 `foundry server status`
2. <strong>匯入錯誤</strong>: 確認已啟用虛擬環境
3. <strong>找不到模型</strong>: 執行 `foundry model list` 以列出已載入的模型
4. <strong>效能緩慢</strong>: 檢查記憶體用量，並關閉其他應用程式
5. <strong>結果不如預期</strong>: 重新啟動核心，並從頭執行所有儲存格

---

## 🔗 其他資源

### 工作坊教材

- **[工作坊主要指南](../Readme.md)** - 概覽、學習目標、職涯成果
- **[Python 範例](../../../../Workshop/samples)** - 各節課對應的 Python 指令碼
- **[各節課指南](../../../../Workshop)** - 詳細的 Markdown 指南 (Session01-06)
- **[指令碼](../../../../Workshop/scripts)** - 驗證及測試工具
- **[疑難排解](./TROUBLESHOOTING.md)** - 常見問題及解決方法
- **[快速入門](./quickstart.md)** - 快速上手指南

### 文件

- **[Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft 官方文件
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK 參考文件
- **[Sentence Transformers](https://www.sbert.net/)** - 嵌入模型文件
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG 評估指標

### 社群

- **[GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 提出問題、分享專案
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - 即時社群支援
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 技術問答

---

## 🎯 學習路徑建議

### 初學者路線 (由此開始)

1. **Session 01** - 聊天啟動
2. **Session 02** - RAG 管線
3. **Session 03** - 模型基準測試

<strong>所需時間</strong>: ~2 小時 | <strong>重點</strong>: 基礎模式

---

### 中級路線

1. 完成初學者路線
2. **Session 02** - RAG 評估
3. **Session 04** - 模型比較

<strong>所需時間</strong>: ~4 小時 | <strong>重點</strong>: 品質及最佳化

---

### 進階路線 (完整工作坊)

1. 完成中級路線
2. **Session 05** - 多代理程式協調器
3. **Session 06** - 模型路由器
4. **Session 06** - 多步驟管線

<strong>所需時間</strong>: ~6 小時 | <strong>重點</strong>: 正式環境模式

---

### 自訂專案路線

1. 完成初學者路線 (Sessions 01-03)
2. 按你的目標選擇一節進階課程：
   - **構建 RAG 應用程式?** → Session 02 評估
   - **最佳化效能?** → Session 04 比較
   - **複雜工作流程?** → Session 05 協調器
   - **可擴展架構?** → Session 06 路由器 + 管線

<strong>所需時間</strong>: ~3 小時 | <strong>重點</strong>: 專案相關技能

---

## 📊 成功指標

透過以下里程碑追蹤進度：

- [ ] <strong>完成設定</strong> - Foundry Local 正在執行，所有相依項目均已安裝
- [ ] <strong>首次聊天</strong> - 已完成 Session 01，串流聊天運作正常
- [ ] **完成 RAG 建置** - 已完成 Session 02，文件問答系統運作正常
- [ ] <strong>完成模型基準測試</strong> - 已完成 Session 03，已收集效能數據
- [ ] <strong>完成權衡分析</strong> - 已完成 Session 04，已記錄模型選擇準則
- [ ] <strong>完成代理程式協調</strong> - 已完成 Session 05，多代理程式系統運作正常
- [ ] <strong>完成路由實作</strong> - 已完成 Session 06，智能模型選擇功能運作正常
- [ ] <strong>自訂專案</strong> - 將工作坊模式應用於你自己的使用情境

---

## 🤝 參與貢獻

發現問題或有建議？歡迎參與貢獻!

- <strong>回報問題</strong>: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- <strong>提出改進建議</strong>: [GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **提交 PR**: 請參閱 [貢獻指南](../../AGENTS.md)

---

## 📄 授權條款

本工作坊屬於 [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) 儲存庫的一部分，並採用 [MIT License](../../../../LICENSE).

---

**準備好構建適用於正式環境的 Edge AI 應用程式？?**  
**由此開始 [Session 01：聊天啟動](./session01_chat_bootstrap.ipynb) →**

---

*最後更新：2025 年 10 月 8 日 | 工作坊版本：2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->