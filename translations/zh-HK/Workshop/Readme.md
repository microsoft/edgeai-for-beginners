# EdgeAI 初學者工作坊

> **打造可用於正式環境的 Edge AI 應用程式：實踐學習路徑**
>
> 透過 6 個循序漸進的課堂，掌握本機 AI 部署，由首次聊天完成到多代理協調。

---

## 🎯 簡介

歡迎參加 **EdgeAI 初學者工作坊** ——這是一份實用的實作指南，帶你打造完全在本機硬件上運行的智能應用程式。本工作坊透過逐步增加難度的練習，運用 Microsoft Foundry Local 和小型語言模型，將 Edge AI 的理論概念轉化為實際技能 (SLM).

### 為何參加本工作坊？

**Edge AI 革命已經來臨**

全球各地的機構正由依賴雲端的 AI 轉向邊緣運算，主要有以下三個原因：

1. <strong>私隱與合規</strong> ——在本機處理敏感資料，無需傳送至雲端 (HIPAA、GDPR、金融法規)
2. <strong>效能</strong> ——消除網絡延遲 (本機往返需時 50–500 毫秒，雲端往返需時 500–2000 毫秒)
3. <strong>成本控制</strong> ——免除按 token 收費的 API 費用，無需承擔雲端開支即可擴展

**不過，Edge AI 有所不同**

要在本機部署 AI，需要掌握新技能：
- 按資源限制選擇及優化模型
- 本機服務管理與硬件加速
- 為較小型模型設計提示詞
- 邊緣裝置的正式環境部署模式

<strong>本工作坊助你掌握這些技能</strong>

透過六個重點課堂，你會由基本的本機聊天範例，逐步學習模型比較、檢索及多代理模式。你可按自己的設定和可用時間，選擇選修練習。

---

## 🎓 學習目標

完成本工作坊後，你將能夠：

### 核心能力
1. **部署及管理本機 AI 服務**
   - 安裝及設定 Microsoft Foundry Local
   - 為邊緣部署選擇合適的模型
   - 管理模型生命週期 (下載、載入、快取)
   - 監察資源使用情況並優化效能

2. **建立 AI 驅動的應用程式**
   - 在本機實作 OpenAI 相容的聊天完成
   - 為小型語言模型設計有效的提示詞
   - 處理串流回應，改善使用體驗
   - 將本機模型整合至現有應用程式

3. **建立 RAG (檢索增強生成) 系統**
   - 使用嵌入向量建立語意搜尋
   - 以特定領域知識為 LLM 回應提供依據
   - 使用業界標準指標評估 RAG 品質
   - 由原型擴展至正式環境

4. <strong>優化模型效能</strong>
   - 為你的使用情境測試多個模型
   - 量度延遲、吞吐量及首個 token 所需時間
   - 按速度選擇最佳模型/質素取捨
   - 在實際情境中比較 SLM 與 LLM 的取捨

5. <strong>協調多代理系統</strong>
   - 為不同任務設計專門代理
   - 實作代理記憶及上下文管理
   - 在複雜工作流程中協調代理
   - 在多個模型之間智能路由請求

6. <strong>部署可用於正式環境的解決方案</strong>
   - 實作錯誤處理及重試邏輯
   - 監察 token 使用量及系統資源
   - 使用模型作為工具的模式建立可擴展架構
   - 規劃由邊緣運算遷移至混合部署的路徑 (邊緣運算 + 雲端)

---

## 🎓 學習成果

### 你將會建立的項目

完成本工作坊後，你將建立以下項目：

| 課堂 | 成果 | 展現的技能 |
|---------|-------------|---------------------|
| **1** | 具串流功能的聊天應用程式 | 服務設定、基本完成、串流使用體驗 |
| **2** | 具評估功能的 RAG 系統 | 嵌入向量、語意搜尋、品質指標 |
| **3** | 多模型基準測試套件 | 效能量度、模型比較 |
| **4** | SLM 與 LLM 比較器 | 取捨分析、優化策略 |
| **5** | 多代理協調器 | 代理設計、記憶管理、協調 |
| **6** | 智能路由系統 | 意圖偵測、模型選擇、可擴展性 |

### 能力矩陣

| 技能程度 | 第 1–2 堂 | 第 3–4 堂 | 第 5–6 堂 |
|-------------|-------------|-------------|-------------|
| <strong>初學者</strong> | ✅ 設定及基礎知識 | ⚠️ 有挑戰性 | ❌ 難度過高 |
| <strong>中級</strong> | ✅ 快速重溫 | ✅ 核心學習 | ⚠️ 延伸目標 |
| <strong>進階</strong> | ✅ 輕鬆完成 | ✅ 深入完善 | ✅ 正式環境模式 |

### 有助職涯發展的技能

**完成本工作坊後，你將能夠:**

✅ <strong>建立以私隱為先的應用程式</strong>
- 處理 PHI 的醫療保健應用程式/在本機處理 PII
- 符合合規要求的金融服務
- 需要資料主權的政府系統

✅ <strong>針對邊緣環境優化</strong>
- 資源有限的 IoT 裝置
- 離線優先的流動應用程式
- 低延遲即時系統

✅ <strong>設計智能架構</strong>
- 用於複雜工作流程的多代理系統
- 邊緣與雲端混合部署
- 具成本效益的 AI 基礎設施

✅ **帶領 Edge AI 項目**
- 評估項目是否適合採用 Edge AI
- 選擇合適的模型及框架
- 設計可擴展的本機 AI 解決方案

---

## 🗺️ 工作坊架構

### 課堂概覽 (6 堂 × 30 分鐘 = 3 小時)

| 課堂 | 主題 | 重點 | 時間 |
|---------|-------|-------|----------|
| **1** | 開始使用 Foundry Local | 安裝、驗證、首次完成 | 30 分鐘 |
| **2** | 使用 RAG 建立 AI 解決方案 | 提示詞工程、嵌入向量、評估 | 30 分鐘 |
| **3** | 開源模型 | 探索、基準測試、選擇模型 | 30 分鐘 |
| **4** | 前沿模型 | SLM 與 LLM、優化、框架 | 30 分鐘 |
| **5** | AI 驅動的代理 | 代理設計、協調、記憶 | 30 分鐘 |
| **6** | 模型作為工具 | 路由、串接、擴展策略 | 30 分鐘 |

---

## 🚀 快速開始

### 先決條件

**系統需求:**
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>記憶體</strong>: 最低 8GB，建議 16GB 或以上
- <strong>儲存空間</strong>: 模型需預留 10GB 或以上可用空間
- **CPU**: 支援 AVX2 的現代處理器
- **GPU** (可選)：支援 CUDA 的 GPU 或 Qualcomm NPU 可提供加速

**軟件需求:**
- **Python 3.11+** ([下載](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([安裝指南](#1-install-foundry-local))
- **Git** ([下載](https://git-scm.com/downloads))
- **Visual Studio Code** (建議使用) ([下載](https://code.visualstudio.com/))

### 三步完成設定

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

**驗證是否正常運作:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
<strong>尋找可用模型</strong>
如要查看 Foundry Local 執行個體中有哪些可用模型，你可以查詢 models 端點：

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

#### 2. 複製儲存庫並安裝相依項目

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

#### 3. 執行你的首個範例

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

循序漸進的實作範例，示範各項概念：

| 課堂 | 範例 | 說明 | 執行時間 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 基本聊天及串流 | ~30 秒 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 使用嵌入向量的 RAG | ~45 秒 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG 品質評估 | ~60 秒 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | 多模型基準測試 | ~2–3 分鐘 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM 與 LLM 比較 | ~45 秒 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | 多代理系統 | ~60 秒 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 按意圖路由 | ~45 秒 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | 多步驟流程 | ~60 秒 |

### Jupyter Notebook

透過說明及視覺化內容進行互動式探索：

| 課堂 | Notebook | 說明 | 難度 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | 聊天基礎及串流 | ⭐ 初級 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | 建立 RAG 系統 | ⭐⭐ 中級 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | 評估 RAG 品質 | ⭐⭐ 中級 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | 模型基準測試 | ⭐⭐ 中級 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | 模型比較 | ⭐⭐ 中級 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | 代理協調 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 意圖路由 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | 流程協調 | ⭐⭐⭐ 進階 |

### 文件

全面的指南及參考資料：

| 文件 | 說明 | 適用情況 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 快速設定指南 | 從頭開始 |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | 命令及 API 速查表 | 需要快速解答 |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK 模式及範例 | 編寫程式碼 |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 環境變數指南 | 設定範例 |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | 常見問題及解決方法 | 除錯 |

---

## 🎓 學習路徑建議

### 初學者 (3–4 小時)
1. ✅ 第 1 堂：開始使用 (重點放在設定及基本聊天)
2. ✅ 第 2 堂：RAG 基礎 (初期可略過評估)
3. ✅ 第 3 堂：簡易基準測試 (只測試 2 個模型)
4. ⏭️ 暫時略過第 4–6 堂
5. 🔄 建立首個應用程式後，再回來學習第 4–6 堂

### 中級開發人員 (3 小時)
1. ⚡ 第 1 堂：快速驗證設定
2. ✅ 第 2 堂：完成包含評估的 RAG 流程
3. ✅ 第 3 堂：完整基準測試套件
4. ✅ 第 4 堂：模型優化
5. ✅ 第 5–6 堂：專注學習架構模式

### 進階實踐者 (2–3 小時)
1. ⚡ 第 1–3 堂：快速重溫及驗證
2. ✅ 第 4 堂：深入探討優化
3. ✅ 第 5 堂：多代理架構
4. ✅ 第 6 堂：正式環境模式及擴展
5. 🚀 延伸：建立自訂路由邏輯及混合部署

---

## 工作坊課堂教材 (每節 30 分鐘的重點實驗)

如果你正按精簡的 6 堂工作坊形式學習，請使用這些專用指南 (每份指南均對應並補充上文的綜合模組文件):

| 工作坊課堂 | 指南 | 核心重點 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | 安裝、驗證、執行 phi 及 GPT-OSS-20B、加速 |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | 提示詞工程、RAG 模式、CSV 及文件內容基礎、遷移 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face 整合、基準測試、模型選擇 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM 與 LLM、WebGPU、Chainlit RAG、ONNX 加速 |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | 代理角色、記憶、工具、協調 |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | 路由、串接、擴展至 Azure 的路徑 |

每個工作階段檔案都包括：摘要、學習目標、30 分鐘示範流程、入門專案、驗證清單、疑難排解，以及官方 Foundry Local Python SDK 的參考資料。

### 範例指令碼

安裝工作坊所需依賴項 (Windows):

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

如果在另一部 (Windows) 電腦或 VM 上執行 Foundry Local 服務，請匯出端點：

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| 工作階段 | 指令碼(個) | 說明 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | 初始化服務及串流聊天 |
| 2 | `samples/session02/rag_pipeline.py` | 基本 RAG (記憶體內嵌入) |
|   | `samples/session02/rag_eval_ragas.py` | 使用 ragas 指標評估 RAG |
| 3 | `samples/session03/benchmark_oss_models.py` | 多模型延遲及吞吐量基準測試 |
| 4 | `samples/session04/model_compare.py` | SLM 與 LLM 比較 (延遲及範例輸出) |
| 5 | `samples/session05/agents_orchestrator.py` | 雙代理研究 → 編輯流程 |
| 6 | `samples/session06/models_router.py` | 基於意圖的路由示範 |
|   | `samples/session06/models_pipeline.py` | 多步驟計劃/執行/改進鏈 |

### 環境變數 (所有範例通用)

| 變數 | 用途 | 範例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 基本範例使用的預設單一模型別名 | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 明確指定 SLM 與較大型模型以作比較 | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | 以逗號分隔的基準測試模型別名清單 | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | 每個模型的基準測試重複次數 | `3` |
| `BENCH_PROMPT` | 基準測試所用的提示 | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers 嵌入模型 | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | 覆寫 RAG 流程的測試查詢 | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | 覆寫代理流程的查詢 | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 研究代理的模型別名 | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 編輯代理的模型別名 (可以不同) | `gpt-oss-20b` |
| `SHOW_USAGE` | 當 `1`時，會列印每次完成的 token 用量 | `1` |
| `RETRY_ON_FAIL` | 當 `1`時，聊天發生暫時性錯誤便重試一次 | `1` |
| `RETRY_BACKOFF` | 重試前的等待秒數 | `1.0` |

如果未設定變數，指令碼會採用合理的預設值。單一模型示範通常只需設定 `FOUNDRY_LOCAL_ALIAS`.

### 工具模組

所有範例現時共用一個輔助工具 `samples/workshop_utils.py` 提供以下功能：

* 已快取的 `FoundryLocalManager` 及 OpenAI 用戶端建立
* `chat_once()` 具備可選重試及用量列印功能的輔助工具
* 簡單的 token 用量報告 (透過以下方式啟用 `SHOW_USAGE=1`)

這樣可減少重複內容，並突顯高效協調本機模型的最佳做法。

## 可選增強功能 (跨工作階段)

| 主題 | 增強功能 | 工作階段 | 環境變數 / 切換設定 |
|-------|-------------|----------|--------------|
| 確定性 | 固定溫度及穩定的提示集 | 1–6 | 設定 `temperature=0`, `top_p=1` |
| Token 用量可視化 | 一致的成本/效率教學 | 1–6 | `SHOW_USAGE=1` |
| 串流首個 Token | 感知延遲指標 | 1,3,4,6 | `BENCH_STREAM=1` (基準測試) |
| 重試韌性 | 處理暫時性的冷啟動 | 全部 | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 多模型代理 | 不同角色的專門分工 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 自適應路由 | 意圖及成本啟發式規則 | 6 | 透過升級邏輯擴充路由器 |
| 向量記憶 | 長期語義回憶 | 2,5,6 | 整合 FAISS/Chroma 嵌入索引 |
| 追蹤記錄匯出 | 審核及評估 | 2,5,6 | 每個步驟附加 JSON 行 |
| 質素評分準則 | 定性追蹤 | 3–6 | 次級評分提示 |
| 冒煙測試 | 工作坊前快速驗證 | 全部 | `python Workshop/tests/smoke.py` |

### 確定性快速入門

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

相同輸入重複執行時，預期 token 數量保持穩定。

### RAG 評估 (第 2 節)

使用 `rag_eval_ragas.py` 在小型合成資料集上計算答案相關性、忠實度及上下文精確度：

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

可提供較大的問題、上下文及標準答案 JSONL 檔案，以擴充此功能，然後轉換成 Hugging Face `Dataset`.

## CLI 指令準確性附錄

本工作坊刻意只使用目前有文件記載的 / 穩定 Foundry Local CLI 指令。

### 參考的穩定指令

| 類別 | 指令 | 用途 |
|----------|---------|---------|
| 核心 | `foundry --version` | 顯示已安裝的版本 |
| 服務 | `foundry server start` | 啟動本機服務 (如未有自動啟動) |
| 服務 | `foundry server status` | 顯示服務狀態 |
| 模型 | `foundry model list` | 列出目錄中的 / 可用模型 |
| 模型 | `foundry model download <alias>` | 將模型權重下載至快取 |
| 模型 | `foundry run <alias>` | 執行模型；如有需要，CLI 會下載模型 |
| 模型 | `foundry model unload <alias>` | 從記憶體卸載模型 |
| 模型 | `foundry complete <model> "<prompt>"` | 傳送單次提示 |
| 服務 | `foundry server stop` | 停止 Foundry Local 伺服器 |
| 快取 | `foundry cache remove <alias>` | 移除已快取的模型 |
| 快取 | `foundry cache list` | 列出已快取的 (已下載) 模型 |

### 單次提示模式

不要使用已棄用的 `model chat` 子指令，請改用：

```powershell
foundry complete <alias> "Your question here"
```

這會執行單次提示/回應循環，然後結束。

### 已移除 / 應避免的模式

| 已棄用 / 未有文件記載 | 替代方式 / 指引 |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | 使用純文字 `foundry model list` |
| `foundry model list --cached` | 使用 `foundry cache list` |
| `foundry model stats <model>` | 使用基準測試 Python 指令碼及作業系統工具 (工作管理員 / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### 基準測試及遙測

- 延遲、p95、每秒 token 數：/延遲、p95、每秒 token 數： `samples/session03/benchmark_oss_models.py`
- 首個 token 延遲 (串流)：設定 `BENCH_STREAM=1`
- 資源使用量：作業系統監察工具 (工作管理員、活動監視器、 `nvidia-smi`).

隨着上游 CLI 遙測指令日趨穩定，可以只需少量修改便將其納入工作階段 Markdown 檔案。

### 自動化 Lint 防護

自動化 linter 會防止 Markdown 檔案的圍欄程式碼區塊重新引入已棄用的 CLI 模式：

指令碼： `Workshop/scripts/lint_markdown_cli.py`

圍欄程式碼區塊內禁止使用已棄用的模式。

建議替代方式：
| 已棄用 | 替代方式 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | 基準測試指令碼及系統工具 |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

在本機執行：
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action： `.github/workflows/markdown-cli-lint.yml` 每次推送及 PR 時執行。

可選的 pre-commit hook：
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI → SDK 快速遷移表

| 工作 | CLI 單行指令 | SDK (Python) 對應方式 | 備註 |
|------|---------------|-------------------------|-------|
| 執行模型一次 (提示) | `foundry complete qwen3-0.6b "Hello"` | 初始化 `FoundryLocalManager` 使用 `Configuration`，使用 `manager.catalog.get_model("qwen3-0.6b")`，下載/載入模型、呼叫 `manager.start_web_service()`，然後使用 `manager.urls[0] + "/v1"` | SDK 2.5.0 單例及可選網絡服務模式 |
| 下載 (快取) 模型 | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | 從 SDK 目錄解析模型 |
| 列出目錄 | `foundry model list` | `# use manager for each alias or maintain known list` | CLI 會彙總結果；SDK 目前按別名逐一實例化 |
| 列出已快取的模型 | `foundry cache list` | 使用 Foundry Local CLI 檢視已下載的模型 | SDK 2.5.0 透過目錄管理模型 |
| 取得端點 URL | (隱式) | `manager.urls[0] + "/v1"` | 需要設定可選的網絡服務 |
| 預熱模型 | `foundry run <alias>` 然後發出首個提示 | `chat_once(alias, messages=[...])` (工具程式) | 工具會處理初始化時的冷啟動延遲預熱 |
| 量度延遲 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (或新的匯出程式碼) | 建議使用指令碼以取得一致的指標 |
| 停止 / 卸載模型 | `foundry model unload <alias>` | (未有提供此功能 – 重新啟動服務 / 處理程序) | 工作坊流程通常不需要 |
| 擷取 token 用量 | (檢視輸出) | `resp.usage.total_tokens` | 如果後端傳回用量物件，便會提供相關資料 |

## 匯出基準測試 Markdown

使用指令碼 `Workshop/scripts/export_benchmark_markdown.py` 執行全新的基準測試 (採用與……相同的邏輯 `samples/session03/benchmark_oss_models.py`) 並輸出方便 GitHub 使用的 Markdown 表格及原始 JSON。

### 範例

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

產生的檔案：
| 檔案 | 內容 |
|------|----------|
| `benchmark_report.md` | Markdown 表格及解讀提示 |
| `benchmark_report.json` | 原始指標陣列 (用於差異比較 / 趨勢追蹤) |

在環境中設定 `BENCH_STREAM=1` 即可在支援的情況下納入首個 token 延遲。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->