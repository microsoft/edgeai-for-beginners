# EdgeAI 初學者工作坊

> **打造可投入正式環境的 Edge AI 應用程式實作學習路徑**
>
> 透過 6 堂循序漸進的課程，精通使用 Microsoft Foundry Local 部署本機 AI，從首次聊天完成到多代理程式協調。

---

## 🎯 簡介

歡迎參加 **EdgeAI 初學者工作坊** ——這是一份實用的實作指南，帶你打造完全在本機硬體上執行的智慧應用程式。本工作坊透過難度逐步提升的練習，運用 Microsoft Foundry Local 和小型語言模型，將 Edge AI 理論概念轉化為實務技能 (SLM).

### 為什麼要參加本工作坊？

**Edge AI 革命已經到來**

全球各地的組織正從依賴雲端的 AI 轉向邊緣運算，主要有以下三個原因：

1. <strong>隱私與法規遵循</strong> ——在本機處理敏感資料，不必傳送至雲端 (HIPAA、GDPR、金融法規)
2. <strong>效能</strong> ——消除網路延遲 (本機往返延遲為 50–500 毫秒，雲端往返則為 500–2000 毫秒)
3. <strong>成本控管</strong> ——免除按 Token 計費的 API 費用，無須承擔雲端支出即可擴充

**但 Edge AI 並不一樣**

在地端執行 AI 需要新的技能：
- 依據資源限制選擇並最佳化模型
- 本機服務管理與硬體加速
- 為較小型模型設計提示詞
- 適用於邊緣裝置的正式環境部署模式

<strong>本工作坊將傳授這些技能</strong>

透過六堂聚焦課程，你將從基本的本機聊天範例，逐步進階到模型比較、檢索和多代理程式模式。請依據你的設定和可用時間，選擇選修練習。

---

## 📚 學習目標

完成本工作坊後，你將能夠：

### 核心能力
1. **部署及管理本機 AI 服務**
   - 安裝並設定 Microsoft Foundry Local
   - 為邊緣部署選擇合適的模型
   - 管理模型生命週期 (下載、載入、快取)
   - 監控資源使用情況並最佳化效能

2. **建構 AI 驅動的應用程式**
   - 在本機實作 OpenAI 相容的聊天完成 API
   - 為小型語言模型設計有效的提示詞
   - 處理串流回應，改善使用者體驗
   - 將本機模型整合至現有應用程式

3. **建立 RAG (檢索增強生成) 系統**
   - 使用嵌入向量建立語意搜尋
   - 以領域專屬知識為 LLM 回應提供依據
   - 使用業界標準指標評估 RAG 品質
   - 從原型擴展至正式環境

4. <strong>最佳化模型效能</strong>
   - 針對你的使用情境評測多個模型
   - 測量延遲、吞吐量及首個 Token 時間
   - 根據速度選擇最佳模型/品質取捨
   - 在實際情境中比較 SLM 與 LLM 的取捨

5. <strong>協調多代理程式系統</strong>
   - 為不同任務設計專用代理程式
   - 實作代理程式記憶體與情境管理
   - 在複雜工作流程中協調代理程式
   - 在多個模型間智慧地路由要求

6. <strong>部署可投入正式環境的解決方案</strong>
   - 實作錯誤處理與重試邏輯
   - 監控 Token 使用量與系統資源
   - 使用模型即工具模式建構可擴充架構
   - 規劃從邊緣轉移至混合式架構的路徑 (邊緣 + 雲端)

---

## 🎓 學習成果

### 你將打造的內容

完成本工作坊後，你將建立：

| 課程 | 成果 | 展示的技能 |
|---------|-------------|---------------------|
| **1** | 具備串流功能的聊天應用程式 | 服務設定、基本完成 API、串流使用者體驗 |
| **2** | 具備評估功能的 RAG 系統 | 嵌入向量、語意搜尋、品質指標 |
| **3** | 多模型評測套件 | 效能測量、模型比較 |
| **4** | SLM 與 LLM 比較器 | 取捨分析、最佳化策略 |
| **5** | 多代理程式協調器 | 代理程式設計、記憶體管理、協調 |
| **6** | 智慧路由系統 | 意圖偵測、模型選擇、可擴充性 |

### 能力矩陣

| 技能程度 | 第 1–2 堂課 | 第 3–4 堂課 | 第 5–6 堂課 |
|-------------|-------------|-------------|-------------|
| <strong>初學者</strong> | ✅ 設定與基礎 | ⚠️ 有挑戰性 | ❌ 難度過高 |
| <strong>中階</strong> | ✅ 快速複習 | ✅ 核心學習 | ⚠️ 延伸目標 |
| <strong>進階</strong> | ✅ 輕鬆完成 | ✅ 深入精進 | ✅ 正式環境模式 |

### 職涯實用技能

**完成本工作坊後，你將具備以下能力:**

✅ <strong>打造隱私優先的應用程式</strong>
- 處理 PHI 的醫療保健應用程式/在本機處理 PII
- 符合合規要求的金融服務
- 有資料主權需求的政府系統

✅ <strong>針對邊緣環境進行最佳化</strong>
- 資源有限的 IoT 裝置
- 離線優先的行動應用程式
- 低延遲即時系統

✅ <strong>設計智慧架構</strong>
- 適用於複雜工作流程的多代理程式系統
- 邊緣與雲端混合部署
- 經成本最佳化的 AI 基礎架構

✅ **領導 Edge AI 計畫**
- 評估專案採用 Edge AI 的可行性
- 選擇合適的模型與架構
- 設計可擴充的本機 AI 解決方案

---

## 🗺️ 工作坊架構

### 課程概覽 (6 堂課 × 30 分鐘 = 3 小時)

| 課程 | 主題 | 重點 | 時長 |
|---------|-------|-------|----------|
| **1** | 開始使用 Foundry Local | 安裝、驗證、首次完成 API | 30 分鐘 |
| **2** | 使用 RAG 建構 AI 解決方案 | 提示詞工程、嵌入向量、評估 | 30 分鐘 |
| **3** | 開放原始碼模型 | 探索、評測及選擇模型 | 30 分鐘 |
| **4** | 尖端模型 | SLM 與 LLM、最佳化、架構 | 30 分鐘 |
| **5** | AI 驅動的代理程式 | 代理程式設計、協調、記憶體 | 30 分鐘 |
| **6** | 將模型作為工具 | 路由、串接、擴展策略 | 30 分鐘 |

---

## 🚀 快速入門

### 先決條件

**系統需求:**
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- **RAM**: 最低 8GB，建議 16GB 以上
- <strong>儲存空間</strong>: 至少 10GB 可用空間以存放模型
- **CPU**: 支援 AVX2 的現代處理器
- **GPU** (選用)：相容 CUDA 的 GPU 或 Qualcomm NPU，可用於加速

**軟體需求:**
- **Python 3.11+** ([下載](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([安裝指南](#1-install-foundry-local))
- **Git** ([下載](https://git-scm.com/downloads))
- **Visual Studio Code** (建議使用) ([下載](https://code.visualstudio.com/))

### 3 個步驟完成設定

#### 1. 安裝 Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**驗證安裝:**
```bash
foundry --version
foundry server status
```

**在此範例中，使用明確指定的連接埠啟動 Foundry Local**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**確認運作正常:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
<strong>尋找可用模型</strong>
若要查看 Foundry Local 執行個體中有哪些可用模型，可以查詢 models 端點：

```bash
# cmd/bash/powershell
foundry model list
```

使用 Web 端點 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. 複製存放庫並安裝相依項目

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. 執行第一個範例

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ 成功!** 你應該會看到一段關於 Edge AI 的串流回應。

---

## 📦 工作坊資源

### Python 範例

循序漸進的實作範例，示範每個概念：

| 課程 | 範例 | 說明 | 執行時間 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 基本聊天與串流 | ~30 秒 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 使用嵌入向量的 RAG | ~45 秒 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG 品質評估 | ~60 秒 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | 多模型評測 | ~2–3 分鐘 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM 與 LLM 比較 | ~45 秒 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | 多代理程式系統 | ~60 秒 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 依據意圖進行路由 | ~45 秒 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | 多步驟管線 | ~60 秒 |

### Jupyter 筆記本

透過說明與視覺化進行互動式探索：

| 課程 | 筆記本 | 說明 | 難度 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | 聊天基礎與串流 | ⭐ 初學者 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | 建構 RAG 系統 | ⭐⭐ 中階 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | 評估 RAG 品質 | ⭐⭐ 中階 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | 模型評測 | ⭐⭐ 中階 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | 模型比較 | ⭐⭐ 中階 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | 代理程式協調 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 意圖路由 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | 管線協調 | ⭐⭐⭐ 進階 |

### 文件

完整指南與參考資料：

| 文件 | 說明 | 適用情境 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 快速設定指南 | 從頭開始時 |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | 命令與 API 速查表 | 需要快速解答時 |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK 模式與範例 | 撰寫程式碼時 |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 環境變數指南 | 設定範例時 |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | 常見問題與修正方式 | 偵錯問題時 |

---

## 🎓 學習路徑建議

### 初學者 (3–4 小時)
1. ✅ 第 1 堂：開始使用 (著重於設定和基本聊天)
2. ✅ 第 2 堂：RAG 基礎 (一開始可略過評估)
3. ✅ 第 3 堂：簡易評測 (僅使用 2 個模型)
4. ⏭️ 目前先略過第 4–6 堂
5. 🔄 建立第一個應用程式後，再回來學習第 4–6 堂

### 中階開發人員 (3 小時)
1. ⚡ 第 1 堂：快速驗證設定
2. ✅ 第 2 堂：完成具備評估功能的 RAG 管線
3. ✅ 第 3 堂：完整評測套件
4. ✅ 第 4 堂：模型最佳化
5. ✅ 第 5–6 堂：聚焦於架構模式

### 進階實務工作者 (2–3 小時)
1. ⚡ 第 1–3 堂：快速複習與驗證
2. ✅ 第 4 堂：深入探討最佳化
3. ✅ 第 5 堂：多代理程式架構
4. ✅ 第 6 堂：正式環境模式與擴充
5. 🚀 延伸：建構自訂路由邏輯與混合部署

---

## 工作坊課程套件 (聚焦的 30 分鐘實驗課)

如果你採用精簡的 6 堂工作坊形式，請使用這些專屬指南 (每份指南都對應並補充上方較完整的模組文件):

| 工作坊課程 | 指南 | 核心重點 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | 安裝、驗證、執行 phi 與 GPT-OSS-20B、加速 |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | 提示詞工程、RAG 模式、CSV 與文件內容奠基、遷移 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face 整合、評測、模型選擇 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM 與 LLM、WebGPU、Chainlit RAG、ONNX 加速 |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | 代理程式角色、記憶體、工具、協調 |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | 路由、串接、擴展至 Azure 的途徑 |

每個工作階段檔案都包含：摘要、學習目標、30 分鐘示範流程、起始專案、驗證檢查清單、疑難排解，以及官方 Foundry Local Python SDK 的參考資料。

### 範例指令碼

安裝工作坊相依套件 (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux：

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

若要在另一台 (Windows) 電腦或虛擬機器上從 macOS 執行 Foundry Local 服務，請匯出端點：

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| 場次 | 指令碼(複數) | 說明 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | 啟動服務與串流聊天 |
| 2 | `samples/session02/rag_pipeline.py` | 精簡版 RAG (記憶體內嵌入) |
|   | `samples/session02/rag_eval_ragas.py` | 使用 ragas 指標評估 RAG |
| 3 | `samples/session03/benchmark_oss_models.py` | 多模型延遲與吞吐量基準測試 |
| 4 | `samples/session04/model_compare.py` | SLM 與 LLM 比較 (延遲與範例輸出) |
| 5 | `samples/session05/agents_orchestrator.py` | 雙代理研究 → 編輯流程 |
| 6 | `samples/session06/models_router.py` | 依意圖路由示範 |
|   | `samples/session06/models_pipeline.py` | 多步驟計畫/執行/精修鏈 |

### 環境變數 (所有範例通用)

| 變數 | 用途 | 範例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 基本範例使用的預設單一模型別名 | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 指定 SLM 與較大型模型以進行比較 | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | 以逗號分隔的基準測試模型別名清單 | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | 每個模型的基準測試重複次數 | `3` |
| `BENCH_PROMPT` | 基準測試中使用的提示 | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers 嵌入模型 | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | 覆寫 RAG 流程的測試查詢 | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | 覆寫代理流程的查詢 | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 研究代理的模型別名 | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 編輯代理的模型別名 (可以不同) | `gpt-oss-20b` |
| `SHOW_USAGE` | 當 `1`時，會列印每次完成的 Token 使用量 | `1` |
| `RETRY_ON_FAIL` | 當 `1`時，遇到暫時性聊天錯誤會重試一次 | `1` |
| `RETRY_BACKOFF` | 重試前的等待秒數 | `1.0` |

若未設定變數，指令碼會採用合理的預設值。單一模型示範通常只需要 `FOUNDRY_LOCAL_ALIAS`.

### 公用程式模組

所有範例現在共用一個輔助程式 `samples/workshop_utils.py` 提供以下功能：

* 快取 `FoundryLocalManager` 以及建立 OpenAI 用戶端
* `chat_once()` 可選擇重試並列印使用量的輔助程式
* 簡易 Token 使用量報告 (透過以下方式啟用 `SHOW_USAGE=1`)

這能減少重複程式碼，並彰顯有效率地協調本機模型的最佳實務。

## 選用增強功能 (跨工作階段)

| 主題 | 增強功能 | 工作階段 | 環境變數 / 切換設定 |
|-------|-------------|----------|--------------|
| 確定性 | 固定溫度與穩定的提示組合 | 1–6 | 設定 `temperature=0`, `top_p=1` |
| Token 使用量可視性 | 一致的成本/效率教學 | 1–6 | `SHOW_USAGE=1` |
| 優先串流首個 Token | 感知延遲指標 | 1,3,4,6 | `BENCH_STREAM=1` (基準測試) |
| 重試韌性 | 處理暫時性冷啟動 | 所有 | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 多模型代理 | 異質角色專業分工 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 自適應路由 | 意圖與成本啟發式規則 | 6 | 透過升級處理邏輯擴充路由器 |
| 向量記憶 | 長期語意回憶 | 2,5,6 | 整合 FAISS/Chroma 嵌入索引 |
| 追蹤匯出 | 稽核與評估 | 2,5,6 | 每個步驟都附加 JSON 行 |
| 品質評分規準 | 質化追蹤 | 3–6 | 次要評分提示 |
| 冒煙測試 | 工作坊前快速驗證 | 所有 | `python Workshop/tests/smoke.py` |

### 確定性快速入門

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

預期在重複輸入相同內容時，Token 數量保持穩定。

### RAG 評估 (工作階段 2)

使用 `rag_eval_ragas.py` 在小型合成資料集上計算答案相關性、忠實度與上下文精確度：

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

提供較大的問題、上下文與標準答案 JSONL 檔案，然後轉換為 Hugging Face `Dataset`.

## CLI 命令準確性附錄

本工作坊刻意只使用目前文件中記載的 / 穩定版 Foundry Local CLI 命令。

### 參照的穩定命令

| 類別 | 命令 | 用途 |
|----------|---------|---------|
| 核心 | `foundry --version` | 顯示已安裝的版本 |
| 服務 | `foundry server start` | 啟動本機服務 (若未自動啟動) |
| 服務 | `foundry server status` | 顯示服務狀態 |
| 模型 | `foundry model list` | 列出目錄中的 / 可用模型 |
| 模型 | `foundry model download <alias>` | 將模型權重下載至快取 |
| 模型 | `foundry run <alias>` | 執行模型；必要時 CLI 會下載模型 |
| 模型 | `foundry model unload <alias>` | 從記憶體卸載模型 |
| 模型 | `foundry complete <model> "<prompt>"` | 傳送一次性提示 |
| 服務 | `foundry server stop` | 停止 Foundry Local 伺服器 |
| 快取 | `foundry cache remove <alias>` | 移除已快取的模型 |
| 快取 | `foundry cache list` | 列出已快取的 (已下載) 模型 |

### 一次性提示模式

不使用已棄用的 `model chat` 子命令，請改用：

```powershell
foundry complete <alias> "Your question here"
```

這會執行一次提示/回應循環，然後結束。

### 已移除 / 應避免的模式

| 已棄用 / 未記載 | 替代方案 / 指引 |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | 使用一般的 `foundry model list` |
| `foundry model list --cached` | 使用 `foundry cache list` |
| `foundry model stats <model>` | 使用基準測試 Python 指令碼與作業系統工具 (工作管理員 / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### 基準測試與遙測

- 延遲、p95、每秒 Token 數：/延遲、p95、每秒 Token 數： `samples/session03/benchmark_oss_models.py`
- 首個 Token 延遲 (串流)：設定 `BENCH_STREAM=1`
- 資源使用量：作業系統監控工具 (工作管理員、活動監視器， `nvidia-smi`).

上游的 CLI 遙測命令穩定後，即可稍加修改工作階段的 Markdown 檔案並納入。

### 自動化 Lint 防護

自動化 Linter 會防止 Markdown 檔案的程式碼區塊中重新出現已棄用的 CLI 模式：

指令碼： `Workshop/scripts/lint_markdown_cli.py`

程式碼區塊中禁止使用已棄用的模式。

建議的替代方案：
| 已棄用 | 替代方案 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | 基準測試指令碼與系統工具 |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

在本機執行：
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action： `.github/workflows/markdown-cli-lint.yml` 每次推送與 PR 時都會執行。

選用的 pre-commit hook：
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK 快速遷移對照表

| 工作 | CLI 單行命令 | SDK (Python) 對應項目 | 備註 |
|------|---------------|-------------------------|-------|
| 執行一次模型 (提示) | `foundry complete qwen3-0.6b "Hello"` | 初始化 `FoundryLocalManager` 並搭配 `Configuration`，使用 `manager.catalog.get_model("qwen3-0.6b")`，下載/載入模型、呼叫 `manager.start_web_service()`，然後使用 `manager.urls[0] + "/v1"` | SDK 2.5.0 單例模式與選用的 Web 服務模式 |
| 下載 (快取) 模型 | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | 從 SDK 目錄解析模型 |
| 列出目錄 | `foundry model list` | `# use manager for each alias or maintain known list` | CLI 會彙整結果；SDK 目前需逐一實例化別名 |
| 列出已快取的模型 | `foundry cache list` | 使用 Foundry Local CLI 檢視已下載的模型 | SDK 2.5.0 透過目錄管理模型 |
| 取得端點 URL | (隱含) | `manager.urls[0] + "/v1"` | 需要設定選用的 Web 服務 |
| 預熱模型 | `foundry run <alias>` 接著是第一個提示 | `chat_once(alias, messages=[...])` (公用程式) | 公用程式會處理初始冷啟動延遲的預熱 |
| 測量延遲 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (或新的匯出指令碼) | 建議使用指令碼以確保指標一致 |
| 停止 / 卸載模型 | `foundry model unload <alias>` | (未提供此功能——請重新啟動服務 / 程序) | 工作坊流程通常不需要 |
| 擷取 Token 使用量 | (檢視輸出) | `resp.usage.total_tokens` | 若後端傳回使用量物件，便會提供此資訊 |

## 基準測試 Markdown 匯出

使用指令碼 `Workshop/scripts/export_benchmark_markdown.py` 執行新的基準測試 (與以下項目相同的邏輯 `samples/session03/benchmark_oss_models.py`) 並輸出適用於 GitHub 的 Markdown 表格與原始 JSON。

### 範例

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

產生的檔案：
| 檔案 | 內容 |
|------|----------|
| `benchmark_report.md` | Markdown 表格與解讀提示 |
| `benchmark_report.json` | 原始指標陣列 (用於差異比較 / 趨勢追蹤) |

在環境中設定 `BENCH_STREAM=1` 即可在支援時納入首個 Token 延遲。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->