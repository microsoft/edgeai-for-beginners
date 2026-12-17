# 工作坊筆記本

> **透過互動式 Jupyter 筆記本親身學習邊緣 AI**
>
> 循序漸進、自訂進度的教學課程，使用 Microsoft Foundry Local 和小型語言模型，從基本聊天完成逐步學習至進階多代理系統。

---

## 📖 簡介

歡迎來到 **EdgeAI for Beginners 工作坊筆記本** 系列。這些互動式 Jupyter 筆記本提供實作學習體驗，讓你即時編寫、執行及試驗邊緣 AI 程式碼。

### 為何使用 Jupyter 筆記本？

有別於傳統教學課程，這些筆記本提供：

- <strong>互動學習</strong>: 執行程式碼儲存格並即時查看結果
- <strong>試驗</strong>: 修改參數並即時觀察變化
- <strong>說明文件</strong>: 內嵌說明和 Markdown 儲存格引導你理解概念
- <strong>可重現性</strong>: 可供參考和重用的完整可運作範例
- <strong>視覺化</strong>: 直接查看效能指標、嵌入向量和結果

### 這些筆記本有何特別之處？

每本筆記本均按照 <strong>適用於正式環境的最佳實務</strong>:

✅ <strong>全面的錯誤處理</strong> - 優雅降級和清晰易懂的錯誤訊息  
✅ <strong>型別提示和說明文件</strong> - 清晰的函式簽章和文件字串  
✅ <strong>效能監察</strong> - Token 用量追蹤和延遲時間測量  
✅ <strong>模組化設計</strong> - 可靈活套用至你專案的可重用模式  
✅ <strong>循序漸進的複雜程度</strong> - 有系統地逐步建基於先前的學習環節

---

## 🎯 學習目標

### 你將培養的核心技能

完成這些筆記本的學習後，你將掌握：

1. **本機 AI 服務管理**
   - 設定和管理 Microsoft Foundry Local 服務
   - 為你的硬件選擇並載入合適的模型
   - 監察資源用量並優化效能
   - 處理服務探索和健康狀態檢查

2. **AI 應用程式開發**
   - 在本機實作與 OpenAI 相容的聊天完成
   - 建立串流介面，提升使用者體驗
   - 為小型語言模型設計有效的提示
   - 將本機模型整合至應用程式

3. **檢索增強生成 (RAG)**
   - 使用向量嵌入建立語義搜尋
   - 以特定領域文件作為 LLM 回應的依據
   - 使用 RAGAS 指標評估 RAG 品質
   - 由原型擴展至正式環境

4. <strong>效能優化</strong>
   - 有系統地對多個模型進行基準測試
   - 測量延遲、吞吐量和首個 Token 時間
   - 比較小型語言模型與大型語言模型
   - 根據效能選擇最佳模型/品質方面的取捨

5. <strong>多代理協調</strong>
   - 為不同工作設計專用代理
   - 實作代理記憶和上下文管理
   - 在複雜工作流程中協調多個代理
   - 建立供代理協作的協調器模式

6. <strong>智能模型路由</strong>
   - 實作意圖偵測和模式比對
   - 自動將查詢路由至合適的模型
   - 建立多步驟管道 (規劃 → 執行 → 精煉)
   - 設計可擴展的模型即工具架構

---

## 🎓 學習成果

### 你將建立的項目

| 筆記本 | 成果 | 展示的技能 | 難度 |
|----------|-------------|---------------------|------------|
| **第 01 節** | 支援串流的聊天應用程式 | 服務設定、基本完成、串流使用者體驗 | ⭐ 初級 |
| **第 02 節 (RAG)** | 具備評估功能的 RAG 管道 | 嵌入向量、語義搜尋、品質指標 | ⭐⭐ 中級 |
| **第 02 節 (評估)** | RAG 品質評估器 | RAGAS 指標、有系統的評估 | ⭐⭐ 中級 |
| **第 03 節** | 多模型基準測試 | 效能測量、模型比較 | ⭐⭐ 中級 |
| **第 04 節** | 小型語言模型與大型語言模型比較器 | 取捨分析、優化策略 | ⭐⭐⭐ 高級 |
| **第 05 節** | 多代理協調器 | 代理設計、記憶、協調 | ⭐⭐⭐ 高級 |
| **第 06 節 (路由器)** | 智能路由系統 | 意圖偵測、模型選擇 | ⭐⭐⭐ 高級 |
| **第 06 節 (管道)** | 多步驟管道 | 規劃/執行/精煉工作流程 | ⭐⭐⭐ 高級 |

### 能力提升進程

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

| 時間 | 時長 | 學習環節 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 30 分鐘 | 設定與簡介 | 環境設定、安裝 Foundry Local | 安裝相依套件、確認設定 |
| **0:30** | 30 分鐘 | 第 01 節 | 基本聊天完成、串流 | 執行筆記本、修改提示 |
| **1:00** | 45 分鐘 | 第 02 節 | RAG 管道、嵌入向量、評估 | 建立 RAG 系統、測試查詢 |
| **1:45** | 15 分鐘 | 休息 | ☕ 咖啡和提問 | — |
| **2:00** | 30 分鐘 | 第 03 節 | 多模型基準測試 | 比較 3 個或以上模型 |
| **2:30** | 30 分鐘 | 第 04 節 | 小型語言模型與大型語言模型的取捨 | 分析效能/品質 |
| **3:00** | 30 分鐘 | 第 05–06 節 | 多代理系統和路由 | 探索進階模式 |

<strong>成果</strong>: 參加者將完成 6 個可運作的邊緣 AI 應用程式，並掌握適用於正式環境的程式碼模式。

---

### 🎓 全日工作坊 (6 小時)

**適合：深入培訓、訓練營、大學課程**

| 時間 | 時長 | 學習環節 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 45 分鐘 | 設定與理論 | 環境設定、邊緣 AI 基礎 | 安裝、確認、討論應用情境 |
| **0:45** | 45 分鐘 | 第 01 節 | 深入了解聊天完成 | 實作基本聊天和串流聊天 |
| **1:30** | 30 分鐘 | 休息 | ☕ 咖啡和交流 | — |
| **2:00** | 60 分鐘 | 第 02 節 (兩者) | RAG 管道 + RAGAS 評估 | 建立完整的 RAG 系統 |
| **3:00** | 30 分鐘 | 實作實驗 1 | 為你的領域自訂 RAG | 套用至自己的文件 |
| **3:30** | 30 分鐘 | 午餐 | 🍽️ | — |
| **4:00** | 45 分鐘 | 第 03 節 | 基準測試方法 | 有系統地比較模型 |
| **4:45** | 45 分鐘 | 第 04 節 | 優化策略 | 小型語言模型與大型語言模型分析 |
| **5:30** | 60 分鐘 | 第 05–06 節 | 進階協調 | 多代理系統、路由 |
| **6:30** | 30 分鐘 | 實作實驗 2 | 建立自訂代理系統 | 設計自己的協調器 |

<strong>成果</strong>: 深入掌握邊緣 AI 模式，並完成 2 個自訂項目。

---

### 📚 自訂進度學習 (2 週)

**適合：個人學習者、網上課程、自學**

#### 第 1 週：基礎 (6 小時)

| 星期 | 重點 | 時長 | 筆記本 | 課後作業 |
|-----|-------|----------|-----------|----------|
| <strong>星期一</strong> | 設定與基礎 | 1.5 小時 | 第 01 節 | 修改提示、測試串流 |
| <strong>星期三</strong> | RAG 基礎 | 2 小時 | 第 02 節 (兩者) | 加入自己的文件 |
| <strong>星期五</strong> | 基準測試 | 1.5 小時 | 第 03 節 | 比較其他模型 |
| <strong>星期六</strong> | 複習與練習 | 1 小時 | 第 1 週所有內容 | 完成練習、偵錯 |

#### 第 2 週：進階 (5 小時)

| 星期 | 重點 | 時長 | 筆記本 | 課後作業 |
|-----|-------|----------|-----------|----------|
| <strong>星期一</strong> | 優化 | 1.5 小時 | 第 04 節 | 記錄取捨 |
| <strong>星期三</strong> | 多代理系統 | 2 小時 | 第 05 節 | 設計自訂代理 |
| <strong>星期五</strong> | 智能路由 | 1.5 小時 | 第 06 節 (兩者) | 建立路由邏輯 |
| <strong>星期六</strong> | 期末項目 | 2 小時 | 整合 | 結合多種模式 |

<strong>成果</strong>: 精通邊緣 AI 模式，並完成作品集項目。

---

## 📔 筆記本介紹

### 📘 第 01 節：聊天入門
<strong>檔案</strong>: `session01_chat_bootstrap.ipynb`  
<strong>時長</strong>: 20–30 分鐘  
<strong>先決條件</strong>: 無  
<strong>難度</strong>: ⭐ 初級

<strong>你將學會</strong>:
- 安裝和設定 Foundry Local Python SDK
- 使用 `FoundryLocalManager` 以自動探索服務
- 使用與 OpenAI 相容的 API 實作基本聊天完成
- 建立串流回應，提升使用者體驗
- 妥善處理錯誤和服務無法使用的情況

<strong>重要概念</strong>: 服務管理、聊天完成、串流、錯誤處理

<strong>你將建立</strong>: 支援串流功能的互動式聊天應用程式

---

### 📗 第 02 節：RAG 管道
<strong>檔案</strong>: `session02_rag_pipeline.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 01 節  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學會</strong>:
- 實作檢索增強生成 (RAG) 模式
- 使用 sentence-transformers 建立向量嵌入
- 使用餘弦相似度建立語義搜尋
- 以領域文件作為 LLM 回應的依據
- 使用匯入保護機制處理可選相依套件

<strong>重要概念</strong>: RAG 架構、嵌入向量、語義搜尋、向量相似度

<strong>你將建立</strong>: 以文件為依據的問答系統

---

### 📗 第 02 節：使用 RAGAS 評估 RAG
<strong>檔案</strong>: `session02_rag_eval_ragas.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 02 節 RAG 管道  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學會</strong>:
- 使用業界標準指標評估 RAG 品質
- 測量上下文相關性、答案相關性和忠實度
- 使用 RAGAS 架構進行有系統的評估
- 找出並修正 RAG 品質問題
- 為你的領域建立評估資料集

<strong>重要概念</strong>: RAG 評估、RAGAS 指標、品質測量、有系統的測試

<strong>你將建立</strong>: RAG 品質評估架構

---

### 📙 第 03 節：開源模型基準測試
<strong>檔案</strong>: `session03_benchmark_oss_models.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 01 節  
<strong>難度</strong>: ⭐⭐ 中級

<strong>你將學會</strong>:
- 有系統地對多個模型進行基準測試
- 測量延遲、吞吐量和首個 Token 時間
- 為模型故障實作優雅降級
- 比較不同模型系列的效能
- 將基準測試結果視覺化並進行分析

<strong>重要概念</strong>: 效能基準測試、延遲測量、模型比較、統計分析

<strong>你將建立</strong>: 多模型基準測試套件

---

### 📙 第 04 節：模型比較 (小型語言模型與大型語言模型)
<strong>檔案</strong>: `session04_model_compare.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 01、03 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學會</strong>:
- 比較小型語言模型與大型語言模型
- 分析效能與品質之間的取捨
- 測量邊緣裝置適用性指標
- 根據部署限制選擇最佳模型
- 記錄模型選擇的判斷準則

<strong>重要概念</strong>: 模型選擇、取捨分析、優化策略、部署規劃

<strong>你將建立</strong>: 小型語言模型與大型語言模型比較架構

---

### 📕 第 05 節：多代理協調器
<strong>檔案</strong>: `session05_agents_orchestrator.ipynb`  
<strong>時長</strong>: 45–60 分鐘  
<strong>先決條件</strong>: 第 01–02 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學會</strong>:
- 為不同工作設計專用代理
- 實作代理記憶和上下文管理
- 建立供代理協作的協調器模式
- 處理代理之間的通訊和交接
- 監察多代理系統的效能

<strong>重要概念</strong>: 代理架構、協調器模式、記憶管理、代理協調

<strong>你將建立</strong>: 包含協調器和專用代理的多代理系統

---

### 📕 第 06 節：模型路由器
<strong>檔案</strong>: `session06_models_router.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 01、03 節  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學會</strong>:
- 實作意圖偵測和模式比對
- 建立以關鍵詞為基礎的模型路由
- 自動將查詢路由至合適的模型
- 設定多模型登錄表
- 監察路由決策和效能

<strong>重要概念</strong>: 意圖偵測、模型路由、模式比對、智能選擇

<strong>你將建立</strong>: 智能模型路由系統

---

### 📕 第 06 節：多步驟管道
<strong>檔案</strong>: `session06_models_pipeline.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先決條件</strong>: 第 01 節、第 06 節模型路由器  
<strong>難度</strong>: ⭐⭐⭐ 高級

<strong>你將學會</strong>:
- 建立多步驟 AI 管道 (規劃 → 執行 → 精煉)
- 整合路由器以智能選擇模型
- 實作管道錯誤處理和復原
- 監察管道效能和各個階段
- 設計可擴展的模型即工具架構

<strong>重要概念</strong>: 管道架構、多階段處理、錯誤復原、可擴展模式

<strong>你將建立</strong>: 具備路由功能的多步驟智能管道

---

## 🚀 開始使用

### 先決條件

<strong>系統要求</strong>:
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>記憶體</strong>: 最低 8GB，建議 16GB 或以上
- <strong>儲存空間</strong>: 模型需要至少 10GB 可用空間
- <strong>硬件</strong>: 支援 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 可選

<strong>軟件要求</strong>:
- **Python 3.11+** 及 pip
- **Jupyter Notebook** 或 **VS Code** 及 Jupyter 擴充功能
- **Microsoft Foundry Local** 已安裝並完成設定
- **Git** (用於複製儲存庫)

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

在 Python 儲存格中執行以下內容以驗證設定：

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

<strong>工作坊開始前</strong>:
- ✅ 提前 1 週發送安裝指引
- ✅ 在目標硬件上測試所有 Notebook
- ✅ 為常見問題準備疑難排解指南
- ✅ 準備備用模型 (如果 phi-4-mini 失效，則使用 phi-3.5-mini)
- ✅ 設立共用聊天頻道以供提問

<strong>工作坊進行期間</strong>:
- ✅ 先快速檢查環境 (5 分鐘)
- ✅ 立即分享疑難排解資源
- ✅ 鼓勵嘗試及修改
- ✅ 善用休息時間 (每 2 節課後)
- ✅ 安排助教提供一對一協助

<strong>工作坊結束後</strong>:
- ✅ 分享完整可運作的 Notebook 及解答
- ✅ 提供更多資源的連結
- ✅ 建立意見調查以作改進
- ✅ 提供答疑時段以解答後續問題

### 學員須知

<strong>充分學習</strong>:
- ✅ 在工作坊開始前完成設定
- ✅ 親自執行每個程式碼儲存格 (不要只閱讀)
- ✅ 嘗試不同參數及提示
- ✅ 記下心得及注意事項
- ✅ 遇到困難時提出問題 (其他人很可能也有相同問題)

<strong>應避免的常見陷阱</strong>:
- ❌ 跳過儲存格的執行順序 (請依序執行)
- ❌ 未有仔細閱讀錯誤訊息
- ❌ 未理解內容便匆忙完成
- ❌ 忽略 Markdown 說明
- ❌ 未有儲存已修改的 Notebook

<strong>除錯提示</strong>:
1. <strong>服務未有執行</strong>: 檢查 `foundry server status`
2. <strong>匯入錯誤</strong>: 確認虛擬環境已啟用
3. <strong>找不到模型</strong>: 執行 `foundry model list` 以列出已載入的模型
4. <strong>效能緩慢</strong>: 檢查 RAM 使用量，並關閉其他應用程式
5. <strong>結果不如預期</strong>: 重新啟動核心，並由上至下執行所有儲存格

---

## 🔗 更多資源

### 工作坊教材

- **[工作坊主要指南](../Readme.md)** - 概覽、學習目標、職涯成果
- **[Python 範例](../../../../Workshop/samples)** - 各節課對應的 Python 指令碼
- **[課程指南](../../../../Workshop)** - 詳細的 Markdown 指南 (Session01-06)
- **[指令碼](../../../../Workshop/scripts)** - 驗證及測試工具
- **[疑難排解](./TROUBLESHOOTING.md)** - 常見問題及解決方案
- **[快速入門](./quickstart.md)** - 快速入門指南

### 文件

- **[Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft 官方文件
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK 參考文件
- **[Sentence Transformers](https://www.sbert.net/)** - 嵌入模型文件
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG 評估指標

### 社群

- **[GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 提問及分享專案
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - 即時社群支援
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 技術問答

---

## 🎯 學習路徑建議

### 初學者路徑 (由此開始)

1. **Session 01** - 聊天入門
2. **Session 02** - RAG 流程
3. **Session 03** - 模型基準測試

<strong>時長</strong>: ~2 小時 | <strong>重點</strong>: 基礎模式

---

### 中級路徑

1. 完成初學者路徑
2. **Session 02** - RAG 評估
3. **Session 04** - 模型比較

<strong>時長</strong>: ~4 小時 | <strong>重點</strong>: 品質及最佳化

---

### 進階路徑 (完整工作坊)

1. 完成中級路徑
2. **Session 05** - 多代理協調器
3. **Session 06** - 模型路由器
4. **Session 06** - 多步驟流程

<strong>時長</strong>: ~6 小時 | <strong>重點</strong>: 生產環境模式

---

### 自訂專案路徑

1. 完成初學者路徑 (Sessions 01-03)
2. 根據你的目標選擇一個進階課程：
   - **建置 RAG 應用程式?** → Session 02 評估
   - **提升效能?** → Session 04 比較
   - **複雜工作流程?** → Session 05 協調器
   - **可擴展架構?** → Session 06 路由器 + 流程

<strong>時長</strong>: ~3 小時 | <strong>重點</strong>: 專案相關技能

---

## 📊 成效指標

透過以下里程碑追蹤你的進度：

- [ ] <strong>完成設定</strong> - Foundry Local 正在執行，所有相依項目均已安裝
- [ ] <strong>首次聊天</strong> - 已完成 Session 01，串流聊天正常運作
- [ ] **完成 RAG 建置** - 已完成 Session 02，文件問答系統正常運作
- [ ] <strong>完成模型基準測試</strong> - 已完成 Session 03，已收集效能數據
- [ ] <strong>完成權衡分析</strong> - 已完成 Session 04，已記錄模型選擇準則
- [ ] <strong>完成代理協調</strong> - 已完成 Session 05，多代理系統正常運作
- [ ] <strong>完成路由實作</strong> - 已完成 Session 06，智能模型選擇正常運作
- [ ] <strong>自訂專案</strong> - 將工作坊模式應用於你自己的使用案例

---

## 🤝 參與貢獻

發現問題或有任何建議？歡迎你參與貢獻!

- <strong>回報問題</strong>: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- <strong>提出改進建議</strong>: [GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **提交 PR**: 請參閱 [貢獻指南](../../AGENTS.md)

---

## 📄 授權條款

本工作坊屬於 [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) 儲存庫的一部分，並根據 [MIT License](../../../../LICENSE).

---

**準備好建置可用於生產環境的 Edge AI 應用程式了嗎?**  
**由此開始 [Session 01：聊天入門](./session01_chat_bootstrap.ipynb) →**

---

*最後更新：2025 年 10 月 8 日 | 工作坊版本：2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->