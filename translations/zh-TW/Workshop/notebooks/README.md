# 工作坊筆記本

> **適合實作 Edge AI 學習的互動式 Jupyter 筆記本**
>
> 循序漸進、自定步調的教學內容，使用 Microsoft Foundry Local 和小型語言模型，從基本聊天補全逐步學習進階多代理程式系統。

---

## 📖 簡介

歡迎使用 **EdgeAI for Beginners 工作坊筆記本** 系列。這些互動式 Jupyter 筆記本提供實作學習體驗，讓您即時撰寫、執行及試驗 Edge AI 程式碼。

### 為什麼選擇 Jupyter 筆記本？

有別於傳統教學課程，這些筆記本提供：

- <strong>互動式學習</strong>: 執行程式碼儲存格並立即查看結果
- <strong>實驗</strong>: 修改參數並即時觀察變化
- <strong>文件說明</strong>: 行內說明和 Markdown 儲存格會引導您了解各項概念
- <strong>可重現性</strong>: 可供參考和重複使用的完整運作範例
- <strong>視覺化</strong>: 直接查看效能指標、嵌入向量和結果

### 這些筆記本有什麼特別之處？

每本筆記本皆依循 <strong>可投入正式環境的最佳實務</strong>:

✅ <strong>完善的錯誤處理</strong> - 妥善降級處理並提供清楚的錯誤訊息  
✅ <strong>型別提示與文件說明</strong> - 清楚的函式簽章和文件字串  
✅ <strong>效能監控</strong> - 追蹤 Token 用量並測量延遲  
✅ <strong>模組化設計</strong> - 可套用至您專案的可重複使用模式  
✅ <strong>循序漸進的複雜度</strong> - 有系統地逐步延伸先前課程的內容

---

## 🎯 學習目標

### 您將培養的核心技能

完成這些筆記本的學習後，您將精通：

1. **本機 AI 服務管理**
   - 設定及管理 Microsoft Foundry Local 服務
   - 為您的硬體選擇並載入適合的模型
   - 監控資源使用情形並最佳化效能
   - 處理服務探索和健康狀態檢查

2. **AI 應用程式開發**
   - 在本機實作與 OpenAI 相容的聊天補全
   - 建置串流介面，提供更好的使用者體驗
   - 為小型語言模型設計有效的提示
   - 將本機模型整合至應用程式

3. **檢索增強生成 (RAG)**
   - 使用向量嵌入建立語意搜尋
   - 以特定領域的文件為 LLM 回應提供依據
   - 使用 RAGAS 指標評估 RAG 品質
   - 從原型擴展至正式環境

4. <strong>效能最佳化</strong>
   - 有系統地對多個模型進行基準測試
   - 測量延遲、輸送量和首個 Token 時間
   - 比較小型語言模型與大型語言模型
   - 根據效能選擇最佳模型/品質取捨

5. <strong>多代理程式協調</strong>
   - 為不同工作設計專用代理程式
   - 實作代理程式記憶體和內容管理
   - 在複雜工作流程中協調多個代理程式
   - 建置協調器模式，促進代理程式合作

6. <strong>智慧型模型路由</strong>
   - 實作意圖偵測和模式比對
   - 自動將查詢路由至適當的模型
   - 建置多步驟管線 (規劃 → 執行 → 精進)
   - 設計可擴展的模型即工具架構

---

## 🎓 學習成果

### 您將建置的內容

| 筆記本 | 成果 | 展示的技能 | 難度 |
|----------|-------------|---------------------|------------|
| **第 01 場** | 具串流功能的聊天應用程式 | 服務設定、基本補全、串流使用者體驗 | ⭐ 初學者 |
| **第 02 場 (RAG)** | 含評估功能的 RAG 管線 | 嵌入向量、語意搜尋、品質指標 | ⭐⭐ 中級 |
| **第 02 場 (評估)** | RAG 品質評估器 | RAGAS 指標、有系統的評估 | ⭐⭐ 中級 |
| **第 03 場** | 多模型基準測試 | 效能測量、模型比較 | ⭐⭐ 中級 |
| **第 04 場** | 小型語言模型與大型語言模型比較器 | 取捨分析、最佳化策略 | ⭐⭐⭐ 進階 |
| **第 05 場** | 多代理程式協調器 | 代理程式設計、記憶體、協調 | ⭐⭐⭐ 進階 |
| **第 06 場 (路由器)** | 智慧型路由系統 | 意圖偵測、模型選擇 | ⭐⭐⭐ 進階 |
| **第 06 場 (管線)** | 多步驟管線 | 規劃/執行/精進工作流程 | ⭐⭐⭐ 進階 |

### 能力進展

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 工作坊時程

### 🚀 半日工作坊 (3.5 小時)

**適合：團隊訓練課程、黑客松、研討會工作坊**

| 時間 | 時長 | 課程 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 30 分鐘 | 設定與簡介 | 環境設定、安裝 Foundry Local | 安裝相依套件並確認設定 |
| **0:30** | 30 分鐘 | 第 01 場 | 基本聊天補全、串流 | 執行筆記本、修改提示 |
| **1:00** | 45 分鐘 | 第 02 場 | RAG 管線、嵌入向量、評估 | 建置 RAG 系統、測試查詢 |
| **1:45** | 15 分鐘 | 休息 | ☕ 咖啡與提問 | — |
| **2:00** | 30 分鐘 | 第 03 場 | 多模型基準測試 | 比較 3 個以上的模型 |
| **2:30** | 30 分鐘 | 第 04 場 | 小型語言模型與大型語言模型的取捨 | 分析效能/品質 |
| **3:00** | 30 分鐘 | 第 05–06 場 | 多代理程式系統與路由 | 探索進階模式 |

<strong>成果</strong>: 參與者將帶走 6 個可運作的 Edge AI 應用程式，以及可投入正式環境的程式碼模式。

---

### 🎓 全日工作坊 (6 小時)

**適合：深入訓練、密集訓練營、大學課程**

| 時間 | 時長 | 課程 | 主題 | 活動 |
|------|----------|---------|--------|------------|
| **0:00** | 45 分鐘 | 設定與理論 | 環境設定、Edge AI 基礎 | 安裝、確認並討論使用案例 |
| **0:45** | 45 分鐘 | 第 01 場 | 深入探討聊天補全 | 實作基本與串流聊天 |
| **1:30** | 30 分鐘 | 休息 | ☕ 咖啡與交流 | — |
| **2:00** | 60 分鐘 | 第 02 場 (兩者) | RAG 管線 + RAGAS 評估 | 建置完整的 RAG 系統 |
| **3:00** | 30 分鐘 | 實作實驗 1 | 為您的領域打造自訂 RAG | 套用至自己的文件 |
| **3:30** | 30 分鐘 | 午餐 | 🍽️ | — |
| **4:00** | 45 分鐘 | 第 03 場 | 基準測試方法 | 有系統地比較模型 |
| **4:45** | 45 分鐘 | 第 04 場 | 最佳化策略 | 小型語言模型與大型語言模型分析 |
| **5:30** | 60 分鐘 | 第 05–06 場 | 進階協調 | 多代理程式系統、路由 |
| **6:30** | 30 分鐘 | 實作實驗 2 | 建置自訂代理程式系統 | 設計自己的協調器 |

<strong>成果</strong>: 深入了解 Edge AI 模式，並完成 2 個自訂專案。

---

### 📚 自主學習 (2 週)

**適合：個人學習者、線上課程、自學**

#### 第 1 週：基礎 (6 小時)

| 日期 | 重點 | 時長 | 筆記本 | 作業 |
|-----|-------|----------|-----------|----------|
| <strong>週一</strong> | 設定與基礎 | 1.5 小時 | 第 01 場 | 修改提示、測試串流 |
| <strong>週三</strong> | RAG 基礎 | 2 小時 | 第 02 場 (兩者) | 新增自己的文件 |
| <strong>週五</strong> | 基準測試 | 1.5 小時 | 第 03 場 | 比較其他模型 |
| <strong>週六</strong> | 複習與練習 | 1 小時 | 第 1 週全部內容 | 完成練習、偵錯 |

#### 第 2 週：進階 (5 小時)

| 日期 | 重點 | 時長 | 筆記本 | 作業 |
|-----|-------|----------|-----------|----------|
| <strong>週一</strong> | 最佳化 | 1.5 小時 | 第 04 場 | 記錄取捨 |
| <strong>週三</strong> | 多代理程式系統 | 2 小時 | 第 05 場 | 設計自訂代理程式 |
| <strong>週五</strong> | 智慧型路由 | 1.5 小時 | 第 06 場 (兩者) | 建置路由邏輯 |
| <strong>週六</strong> | 期末專案 | 2 小時 | 整合 | 結合多種模式 |

<strong>成果</strong>: 精通 Edge AI 模式，並完成作品集專案。

---

## 📔 筆記本介紹

### 📘 第 01 場：聊天入門
<strong>檔案</strong>: `session01_chat_bootstrap.ipynb`  
<strong>時長</strong>: 20–30 分鐘  
<strong>先備條件</strong>: 無  
<strong>難度</strong>: ⭐ 初學者

<strong>您將學到</strong>:
- 安裝並設定 Foundry Local Python SDK
- 使用 `FoundryLocalManager` 進行自動服務探索
- 使用與 OpenAI 相容的 API 實作基本聊天補全
- 建置串流回應，提供更好的使用者體驗
- 妥善處理錯誤和服務無法使用的情況

<strong>重要概念</strong>: 服務管理、聊天補全、串流、錯誤處理

<strong>您將建置</strong>: 支援串流功能的互動式聊天應用程式

---

### 📗 第 02 場：RAG 管線
<strong>檔案</strong>: `session02_rag_pipeline.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 01 場  
<strong>難度</strong>: ⭐⭐ 中級

<strong>您將學到</strong>:
- 實作檢索增強生成 (RAG) 模式
- 使用 sentence-transformers 建立向量嵌入
- 使用餘弦相似度建置語意搜尋
- 以領域文件為 LLM 回應提供依據
- 透過匯入保護機制處理選用相依套件

<strong>重要概念</strong>: RAG 架構、嵌入向量、語意搜尋、向量相似度

<strong>您將建置</strong>: 以文件內容為依據的問答系統

---

### 📗 第 02 場：使用 RAGAS 評估 RAG
<strong>檔案</strong>: `session02_rag_eval_ragas.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 02 場 RAG 管線  
<strong>難度</strong>: ⭐⭐ 中級

<strong>您將學到</strong>:
- 使用業界標準指標評估 RAG 品質
- 測量情境關聯性、答案關聯性和忠實度
- 使用 RAGAS 架構進行有系統的評估
- 找出並修正 RAG 品質問題
- 為您的領域建置評估資料集

<strong>重要概念</strong>: RAG 評估、RAGAS 指標、品質測量、有系統的測試

<strong>您將建置</strong>: RAG 品質評估架構

---

### 📙 第 03 場：OSS 模型基準測試
<strong>檔案</strong>: `session03_benchmark_oss_models.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 01 場  
<strong>難度</strong>: ⭐⭐ 中級

<strong>您將學到</strong>:
- 有系統地對多個模型進行基準測試
- 測量延遲、輸送量和首個 Token 時間
- 為模型故障實作妥善的降級處理
- 比較不同模型系列的效能
- 將基準測試結果視覺化並加以分析

<strong>重要概念</strong>: 效能基準測試、延遲測量、模型比較、統計分析

<strong>您將建置</strong>: 多模型基準測試套件

---

### 📙 第 04 場：模型比較 (小型語言模型與大型語言模型)
<strong>檔案</strong>: `session04_model_compare.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 01、03 場  
<strong>難度</strong>: ⭐⭐⭐ 進階

<strong>您將學到</strong>:
- 比較小型語言模型與大型語言模型
- 分析效能與品質之間的取捨
- 測量 Edge 適用性指標
- 根據部署限制選擇最佳模型
- 記錄模型選擇的決策標準

<strong>重要概念</strong>: 模型選擇、取捨分析、最佳化策略、部署規劃

<strong>您將建置</strong>: 小型語言模型與大型語言模型比較架構

---

### 📕 第 05 場：多代理程式協調器
<strong>檔案</strong>: `session05_agents_orchestrator.ipynb`  
<strong>時長</strong>: 45–60 分鐘  
<strong>先備條件</strong>: 第 01–02 場  
<strong>難度</strong>: ⭐⭐⭐ 進階

<strong>您將學到</strong>:
- 為不同工作設計專用代理程式
- 實作代理程式記憶體和內容管理
- 建置協調器模式，促進代理程式合作
- 處理代理程式通訊和交接
- 監控多代理程式系統效能

<strong>重要概念</strong>: 代理程式架構、協調器模式、記憶體管理、代理程式協調

<strong>您將建置</strong>: 包含協調器和專用代理程式的多代理程式系統

---

### 📕 第 06 場：模型路由器
<strong>檔案</strong>: `session06_models_router.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 01、03 場  
<strong>難度</strong>: ⭐⭐⭐ 進階

<strong>您將學到</strong>:
- 實作意圖偵測和模式比對
- 建置以關鍵字為基礎的模型路由
- 自動將查詢路由至適當的模型
- 設定多模型登錄表
- 監控路由決策和效能

<strong>重要概念</strong>: 意圖偵測、模型路由、模式比對、智慧型選擇

<strong>您將建置</strong>: 智慧型模型路由系統

---

### 📕 第 06 場：多步驟管線
<strong>檔案</strong>: `session06_models_pipeline.ipynb`  
<strong>時長</strong>: 30–45 分鐘  
<strong>先備條件</strong>: 第 01 場、第 06 場路由器  
<strong>難度</strong>: ⭐⭐⭐ 進階

<strong>您將學到</strong>:
- 建置多步驟 AI 管線 (規劃 → 執行 → 精進)
- 整合路由器，智慧型選擇模型
- 實作管線錯誤處理和復原
- 監控管線效能和各個階段
- 設計可擴展的模型即工具架構

<strong>重要概念</strong>: 管線架構、多階段處理、錯誤復原、可擴展性模式

<strong>您將建置</strong>: 具備路由功能的多步驟智慧型管線

---

## 🚀 開始使用

### 先備條件

<strong>系統需求</strong>:
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- **RAM**: 最低 8GB，建議 16GB 以上
- <strong>儲存空間</strong>: 需有 10GB 以上可用空間存放模型
- <strong>硬體</strong>: 支援 AVX2 的 CPU；GPU (CUDA、Qualcomm NPU) 選用

<strong>軟體需求</strong>:
- **Python 3.11+** 搭配 pip
- **Jupyter Notebook** 或 **VS Code** 搭配 Jupyter 擴充功能
- **Microsoft Foundry Local** 已安裝並完成設定
- **Git** (用於複製存放庫)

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

在 Python 儲存格中執行以下程式碼以驗證設定：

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

<strong>預期輸出</strong>: 本機模型會傳回問候語。

---

## 📝 工作坊最佳實務

### 講師須知

<strong>工作坊開始前</strong>:
- ✅ 提前 1 週傳送安裝說明
- ✅ 在目標硬體上測試所有筆記本
- ✅ 準備常見問題的疑難排解指南
- ✅ 準備備用模型 (若 phi-4-mini 無法運作，請使用 phi-3.5-mini)
- ✅ 設定共用聊天頻道以供提問

<strong>工作坊進行期間</strong>:
- ✅ 先快速檢查環境 (5 分鐘)
- ✅ 立即分享疑難排解資源
- ✅ 鼓勵學員嘗試並修改
- ✅ 善用休息時間 (每 2 個課程後)
- ✅ 安排助教提供一對一協助

<strong>工作坊結束後</strong>:
- ✅ 分享完整可執行的筆記本與解答
- ✅ 提供更多資源的連結
- ✅ 建立回饋問卷以供改進
- ✅ 提供答疑時段以處理後續問題

### 學員須知

<strong>充分利用學習機會</strong>:
- ✅ 在工作坊開始前完成設定
- ✅ 親自執行每個程式碼儲存格 (不要只閱讀)
- ✅ 嘗試不同的參數與提示
- ✅ 記下心得與注意事項
- ✅ 遇到困難時提出問題 (其他人很可能也有相同疑問)

<strong>應避免的常見陷阱</strong>:
- ❌ 跳過儲存格的執行順序 (請依序執行)
- ❌ 沒有仔細閱讀錯誤訊息
- ❌ 未理解內容就匆忙完成
- ❌ 忽略 Markdown 說明
- ❌ 沒有儲存修改過的筆記本

<strong>除錯提示</strong>:
1. <strong>服務未執行</strong>: 請檢查 `foundry server status`
2. <strong>匯入錯誤</strong>: 確認虛擬環境已啟用
3. <strong>找不到模型</strong>: 執行 `foundry model list` 以列出已載入的模型
4. <strong>效能緩慢</strong>: 檢查 RAM 使用量，並關閉其他應用程式
5. <strong>結果不如預期</strong>: 重新啟動核心，並從頭執行所有儲存格

---

## 🔗 更多資源

### 工作坊教材

- **[工作坊主要指南](../Readme.md)** - 概覽、學習目標、職涯成果
- **[Python 範例](../../../../Workshop/samples)** - 各課程對應的 Python 指令碼
- **[課程指南](../../../../Workshop)** - 詳細的 Markdown 指南 (Session01-06)
- **[指令碼](../../../../Workshop/scripts)** - 驗證與測試工具
- **[疑難排解](./TROUBLESHOOTING.md)** - 常見問題與解決方法
- **[快速入門](./quickstart.md)** - 快速入門指南

### 文件

- **[Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Microsoft 官方文件
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - OpenAI SDK 參考資料
- **[Sentence Transformers](https://www.sbert.net/)** - 嵌入模型文件
- **[RAGAS Framework](https://docs.ragas.io/)** - RAG 評估指標

### 社群

- **[GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)** - 提出問題、分享專案
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - 即時社群支援
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - 技術問答

---

## 🎯 學習路徑建議

### 初學者路徑 (從這裡開始)

1. **Session 01** - 聊天啟動流程
2. **Session 02** - RAG 管線
3. **Session 03** - 模型基準測試

<strong>時間</strong>: ~2 小時 | <strong>重點</strong>: 基礎模式

---

### 中階路徑

1. 完成初學者路徑
2. **Session 02** - RAG 評估
3. **Session 04** - 模型比較

<strong>時間</strong>: ~4 小時 | <strong>重點</strong>: 品質與最佳化

---

### 進階路徑 (完整工作坊)

1. 完成中階路徑
2. **Session 05** - 多代理協調器
3. **Session 06** - 模型路由器
4. **Session 06** - 多步驟管線

<strong>時間</strong>: ~6 小時 | <strong>重點</strong>: 正式環境模式

---

### 自訂專案路徑

1. 完成初學者路徑 (Sessions 01-03)
2. 依照你的目標，選擇一個進階課程：
   - **打造 RAG 應用程式?** → Session 02 評估
   - **最佳化效能?** → Session 04 比較
   - **複雜工作流程?** → Session 05 協調器
   - **可擴充架構?** → Session 06 路由器 + 管線

<strong>時間</strong>: ~3 小時 | <strong>重點</strong>: 專案專屬技能

---

## 📊 成功指標

透過以下里程碑追蹤你的進度：

- [ ] <strong>完成設定</strong> - Foundry Local 正在執行，且已安裝所有相依項目
- [ ] <strong>首次聊天</strong> - 已完成 Session 01，串流聊天正常運作
- [ ] **建置 RAG** - 已完成 Session 02，文件問答系統正常運作
- [ ] <strong>完成模型基準測試</strong> - 已完成 Session 03，並收集效能資料
- [ ] <strong>完成權衡分析</strong> - 已完成 Session 04，並記錄模型選擇準則
- [ ] <strong>完成代理協調</strong> - 已完成 Session 05，多代理系統正常運作
- [ ] <strong>完成路由實作</strong> - 已完成 Session 06，智慧模型選擇功能正常運作
- [ ] <strong>自訂專案</strong> - 將工作坊中的模式應用於自己的使用情境

---

## 🤝 參與貢獻

發現問題或有任何建議嗎？歡迎參與貢獻!

- <strong>回報問題</strong>: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- <strong>提出改進建議</strong>: [GitHub 討論區](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **提交 PR**: 請參閱 [貢獻指南](../../AGENTS.md)

---

## 📄 授權條款

本工作坊是以下項目的一部分： [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) 存放庫，並採用 [MIT License](../../../../LICENSE).

---

**準備好打造可用於正式環境的 Edge AI 應用程式了嗎?**  
**從 [Session 01：聊天啟動流程](./session01_chat_bootstrap.ipynb) →**

---

*最後更新：2025 年 10 月 8 日 | 工作坊版本：2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->