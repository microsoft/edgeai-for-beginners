# 初學者 EdgeAI 工作坊

> **打造可投入生產環境的邊緣 AI 應用程式實作學習路徑**
>
> 透過 6 個循序漸進的課程，掌握 Microsoft Foundry Local 的本機 AI 部署，從首次聊天完成到多代理協調。

---

## 🎯 簡介

歡迎參加 **初學者 EdgeAI 工作坊** ——這是一份實用的實作指南，助你打造完全在本機硬件上運行的智能應用程式。工作坊使用 Microsoft Foundry Local 和小型語言模型，透過難度循序漸進的練習，將邊緣 AI 的理論概念轉化為實際技能 (SLM).

### 為甚麼要參加這個工作坊？

**邊緣 AI 革命已經來臨**

全球各地的機構正從依賴雲端的 AI 轉向邊緣運算，原因主要有以下三點：

1. <strong>私隱與合規</strong> ——無需傳送至雲端，即可在本機處理敏感資料 (HIPAA、GDPR、金融監管規定)
2. <strong>效能</strong> ——消除網絡延遲 (本機往返延遲為 50–500 毫秒，雲端往返延遲為 500–2000 毫秒)
3. <strong>成本控制</strong> ——免除按 token 計費的 API 成本，無需增加雲端開支即可擴展

**但邊緣 AI 並不一樣**

在本地部署 AI 需要掌握新的技能：
- 為資源受限的環境選擇及最佳化模型
- 本機服務管理與硬件加速
- 針對較小型模型的提示詞工程
- 適用於邊緣裝置的生產部署模式

<strong>本工作坊助你掌握這些技能</strong>

透過六個重點課程，你將從基本的本機聊天範例逐步進階至模型比較、檢索及多代理模式。你可按自己的設定和可用時間選擇選修練習。

---

## 📚 學習目標

完成本工作坊後，你將能夠：

### 核心能力
1. **部署及管理本機 AI 服務**
   - 安裝及設定 Microsoft Foundry Local
   - 為邊緣部署選擇合適的模型
   - 管理模型生命週期 (下載、載入、快取)
   - 監察資源使用量並最佳化效能

2. **打造 AI 驅動的應用程式**
   - 在本機實作兼容 OpenAI 的聊天完成
   - 為小型語言模型設計有效的提示詞
   - 處理串流回應，提升使用者體驗
   - 將本機模型整合至現有應用程式

3. **建立 RAG (檢索增強生成) 系統**
   - 運用嵌入向量建立語義搜尋
   - 以特定領域知識作為 LLM 回應的依據
   - 使用業界標準指標評估 RAG 品質
   - 由原型擴展至生產環境

4. <strong>最佳化模型效能</strong>
   - 為你的使用情境對多個模型進行基準測試
   - 量度延遲、吞吐量及首個 token 的時間
   - 按速度選擇最佳模型/品質取捨
   - 在實際情境中比較 SLM 與 LLM 的取捨

5. <strong>協調多代理系統</strong>
   - 為不同任務設計專用代理
   - 實作代理記憶及上下文管理
   - 在複雜工作流程中協調代理
   - 智能地將請求分配至多個模型

6. <strong>部署可投入生產環境的方案</strong>
   - 實作錯誤處理及重試邏輯
   - 監察 token 用量及系統資源
   - 使用模型作為工具的模式建立可擴展架構
   - 規劃由邊緣轉移至混合部署的路徑 (邊緣 + 雲端)

---

## 🎓 學習成果

### 你將打造的內容

完成本工作坊後，你將建立以下內容：

| 課程 | 成果 | 展示的技能 |
|---------|-------------|---------------------|
| **1** | 具備串流功能的聊天應用程式 | 服務設定、基本完成、串流使用者體驗 |
| **2** | 附有評估功能的 RAG 系統 | 嵌入向量、語義搜尋、品質指標 |
| **3** | 多模型基準測試套件 | 效能量度、模型比較 |
| **4** | SLM 與 LLM 比較器 | 取捨分析、最佳化策略 |
| **5** | 多代理協調器 | 代理設計、記憶管理、協調 |
| **6** | 智能路由系統 | 意圖偵測、模型選擇、可擴展性 |

### 能力矩陣

| 技能程度 | 課程 1–2 | 課程 3–4 | 課程 5–6 |
|-------------|-------------|-------------|-------------|
| <strong>初級</strong> | ✅ 設定與基礎 | ⚠️ 有挑戰性 | ❌ 難度過高 |
| <strong>中級</strong> | ✅ 快速複習 | ✅ 核心學習 | ⚠️ 延伸目標 |
| <strong>進階</strong> | ✅ 輕鬆完成 | ✅ 深入改進 | ✅ 生產環境模式 |

### 可應用於職涯的技能

**完成本工作坊後，你將具備以下能力:**

✅ <strong>打造以私隱為先的應用程式</strong>
- 處理 PHI 的醫療應用程式/在本機處理 PII
- 符合合規要求的金融服務
- 符合資料主權要求的政府系統

✅ <strong>針對邊緣環境進行最佳化</strong>
- 資源有限的 IoT 裝置
- 離線優先的流動應用程式
- 低延遲即時系統

✅ <strong>設計智能架構</strong>
- 用於複雜工作流程的多代理系統
- 邊緣與雲端混合部署
- 成本最佳化的 AI 基礎設施

✅ **主導邊緣 AI 項目**
- 評估項目的邊緣 AI 可行性
- 選擇合適的模型及框架
- 設計可擴展的本機 AI 方案

---

## 🗺️ 工作坊架構

### 課程概覽 (6 節課 × 30 分鐘 = 3 小時)

| 課程 | 主題 | 重點 | 時間 |
|---------|-------|-------|----------|
| **1** | 開始使用 Foundry Local | 安裝、驗證、首次完成 | 30 分鐘 |
| **2** | 使用 RAG 建構 AI 方案 | 提示詞工程、嵌入向量、評估 | 30 分鐘 |
| **3** | 開源模型 | 模型探索、基準測試、選擇 | 30 分鐘 |
| **4** | 尖端模型 | SLM 與 LLM、最佳化、框架 | 30 分鐘 |
| **5** | AI 驅動的代理 | 代理設計、協調、記憶 | 30 分鐘 |
| **6** | 將模型作為工具 | 路由、串接、擴展策略 | 30 分鐘 |

---

## 🚀 快速入門

### 先決條件

**系統要求:**
- <strong>作業系統</strong>: Windows 10/11、macOS 11+ 或 Linux (Ubuntu 20.04+)
- <strong>記憶體</strong>: 最低 8GB，建議 16GB 或以上
- <strong>儲存空間</strong>: 至少 10GB 可用空間以存放模型
- **CPU**: 支援 AVX2 的現代處理器
- **GPU** (可選)：支援 CUDA 的裝置或 Qualcomm NPU，以提供加速

**軟件要求:**
- **Python 3.11+** ([下載](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([安裝指南](#1-install-foundry-local))
- **Git** ([下載](https://git-scm.com/downloads))
- **Visual Studio Code** (建議使用) ([下載](https://code.visualstudio.com/))

### 只需 3 個步驟即可完成設定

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

**在此範例中，使用指定連接埠啟動 Foundry Local**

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
如要查看 Foundry Local 執行個體中有哪些可用模型，可查詢 models 端點：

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

#### 2. 複製儲存庫並安裝相依套件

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

#### 3. 執行你的第一個範例

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ 成功!** 你應會看到一則介紹邊緣 AI 的串流回應。

---

## 📦 工作坊資源

### Python 範例

透過循序漸進的實作範例示範各個概念：

| 課程 | 範例 | 說明 | 執行時間 |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | 基本聊天與串流 | ~約 30 秒 |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | 使用嵌入向量的 RAG | ~約 45 秒 |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG 品質評估 | ~約 60 秒 |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | 多模型基準測試 | ~約 2–3 分鐘 |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM 與 LLM 比較 | ~約 45 秒 |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | 多代理系統 | ~約 60 秒 |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | 按意圖路由 | ~約 45 秒 |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | 多步驟流程 | ~約 60 秒 |

### Jupyter 筆記本

透過說明及視覺化內容進行互動探索：

| 課程 | 筆記本 | 說明 | 難度 |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | 聊天基礎與串流 | ⭐ 初級 |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | 建立 RAG 系統 | ⭐⭐ 中級 |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | 評估 RAG 品質 | ⭐⭐ 中級 |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | 模型基準測試 | ⭐⭐ 中級 |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | 模型比較 | ⭐⭐ 中級 |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | 代理協調 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | 意圖路由 | ⭐⭐⭐ 進階 |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | 流程協調 | ⭐⭐⭐ 進階 |

### 說明文件

完整的指南及參考資料：

| 文件 | 說明 | 適用情況 |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | 快速設定指南 | 從零開始 |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | 指令與 API 速查表 | 需要快速解答 |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK 模式與範例 | 編寫程式碼 |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | 環境變數指南 | 設定範例 |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | 常見問題及解決方法 | 除錯問題 |

---

## 🎓 學習路徑建議

### 初學者 (3–4 小時)
1. ✅ 課程 1：開始使用 (專注於設定及基本聊天)
2. ✅ 課程 2：RAG 基礎 (初期可跳過評估)
3. ✅ 課程 3：簡易基準測試 (只測試 2 個模型)
4. ⏭️ 暫時跳過課程 4–6
5. 🔄 建立第一個應用程式後，再返回課程 4–6

### 中級開發人員 (3 小時)
1. ⚡ 課程 1：快速驗證設定
2. ✅ 課程 2：完成 RAG 流程及評估
3. ✅ 課程 3：完整基準測試套件
4. ✅ 課程 4：模型最佳化
5. ✅ 課程 5–6：專注於架構模式

### 資深實踐者 (2–3 小時)
1. ⚡ 課程 1–3：快速複習及驗證
2. ✅ 課程 4：深入探討最佳化
3. ✅ 課程 5：多代理架構
4. ✅ 課程 6：生產環境模式及擴展
5. 🚀 延伸學習：打造自訂路由邏輯及混合部署

---

## 工作坊課程套件 (重點 30 分鐘實驗)

如果你採用濃縮的 6 節課工作坊形式，請使用這些專屬指南 (每份指南均對應並補充上方的完整模組文件):

| 工作坊課程 | 指南 | 核心重點 |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | 安裝、驗證、執行 phi 與 GPT-OSS-20B、加速 |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | 提示詞工程、RAG 模式、CSV 與文件依據、遷移 |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face 整合、基準測試、模型選擇 |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM 與 LLM、WebGPU、Chainlit RAG、ONNX 加速 |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | 代理角色、記憶、工具、協調 |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | 路由、串接、擴展至 Azure 的路徑 |

每個工作階段檔案均包括：摘要、學習目標、30 分鐘示範流程、入門專案、驗證清單、疑難排解，以及官方 Foundry Local Python SDK 的參考資料。

### 示範指令碼

安裝工作坊依賴項 (Windows):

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

如果在不同的 (Windows) 機器或 VM 上執行 Foundry Local 服務（與 macOS 不同），請匯出端點：

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| 工作階段 | 指令碼(指令碼) | 說明 |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | 初始化服務及串流聊天 |
| 2 | `samples/session02/rag_pipeline.py` | 精簡版 RAG (記憶體內嵌入) |
|   | `samples/session02/rag_eval_ragas.py` | 使用 ragas 指標評估 RAG |
| 3 | `samples/session03/benchmark_oss_models.py` | 多模型延遲及吞吐量基準測試 |
| 4 | `samples/session04/model_compare.py` | SLM 與 LLM 比較 (延遲及範例輸出) |
| 5 | `samples/session05/agents_orchestrator.py` | 雙代理研究 → 編輯流程 |
| 6 | `samples/session06/models_router.py` | 按意圖路由示範 |
|   | `samples/session06/models_pipeline.py` | 多步驟計劃/執行/完善鏈 |

### 環境變數 (所有範例通用)

| 變數 | 用途 | 範例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 基本範例的預設單一模型別名 | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | 用於比較的明確 SLM 與較大型模型 | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | 以逗號分隔的基準測試別名清單 | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | 每個模型的基準測試重複次數 | `3` |
| `BENCH_PROMPT` | 基準測試中使用的提示 | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers 嵌入模型 | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | 覆寫 RAG 流程的測試查詢 | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | 覆寫代理流程的查詢 | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | 研究代理的模型別名 | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | 編輯代理的模型別名 (可以不同) | `gpt-oss-20b` |
| `SHOW_USAGE` | 當 `1`時，會列印每次完成的 token 用量 | `1` |
| `RETRY_ON_FAIL` | 當 `1`時，遇到暫時性聊天錯誤會重試一次 | `1` |
| `RETRY_BACKOFF` | 重試前的等待秒數 | `1.0` |

如果未設定變數，指令碼會採用合理的預設值。對於單一模型示範，通常只需設定 `FOUNDRY_LOCAL_ALIAS`.

### 公用程式模組

所有範例現共用一個輔助程式 `samples/workshop_utils.py` 提供：

* 已快取的 `FoundryLocalManager` 及建立 OpenAI 用戶端
* `chat_once()` 可選擇重試及列印用量的輔助程式
* 簡單的 token 用量報告 (可透過以下方式啟用 `SHOW_USAGE=1`)

這可減少重複程式碼，並突顯高效協調本地模型的最佳做法。

## 可選增強功能 (跨工作階段)

| 主題 | 增強功能 | 工作階段 | 環境變數 / 切換 |
|-------|-------------|----------|--------------|
| 確定性 | 固定 temperature 及穩定的提示組 | 1–6 | 設定 `temperature=0`, `top_p=1` |
| Token 用量可見度 | 一致的成本/效率教學 | 1–6 | `SHOW_USAGE=1` |
| 優先串流首個 token | 感知延遲指標 | 1,3,4,6 | `BENCH_STREAM=1` (基準測試) |
| 重試韌性 | 處理暫時性冷啟動 | 全部 | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| 多模型代理 | 不同角色的專業分工 | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| 自適應路由 | 意圖及成本啟發式規則 | 6 | 擴展路由器，加入升級處理邏輯 |
| 向量記憶 | 長期語義回憶 | 2,5,6 | 整合 FAISS/Chroma 嵌入索引 |
| 追蹤匯出 | 審核及評估 | 2,5,6 | 每個步驟附加 JSON 行 |
| 品質評分準則 | 質性追蹤 | 3–6 | 次級評分提示 |
| 冒煙測試 | 工作坊前快速驗證 | 全部 | `python Workshop/tests/smoke.py` |

### 確定性快速入門

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

預期相同輸入重複執行時，token 數量保持穩定。

### RAG 評估 (工作階段 2)

使用 `rag_eval_ragas.py` 在小型合成資料集上計算答案相關性、忠實度及上下文精確度：

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

可透過提供較大的問題、上下文及標準答案 JSONL 檔案擴展，然後轉換成 Hugging Face `Dataset`.

## CLI 指令準確性附錄

本工作坊刻意只使用目前有文件記載的 / 穩定 Foundry Local CLI 指令。

### 本文提及的穩定指令

| 類別 | 指令 | 用途 |
|----------|---------|---------|
| 核心 | `foundry --version` | 顯示已安裝版本 |
| 服務 | `foundry server start` | 啟動本機服務 (若未自動啟動) |
| 服務 | `foundry server status` | 顯示服務狀態 |
| 模型 | `foundry model list` | 列出目錄中的 / 可用模型 |
| 模型 | `foundry model download <alias>` | 將模型權重下載至快取 |
| 模型 | `foundry run <alias>` | 執行模型；如有需要，CLI 會下載模型 |
| 模型 | `foundry model unload <alias>` | 從記憶體卸載模型 |
| 模型 | `foundry complete <model> "<prompt>"` | 發送單次提示 |
| 服務 | `foundry server stop` | 停止 Foundry Local 伺服器 |
| 快取 | `foundry cache remove <alias>` | 移除已快取的模型 |
| 快取 | `foundry cache list` | 列出已快取的 (已下載) 模型 |

### 單次提示模式

請使用以下方式，而非已棄用的 `model chat` 子指令：

```powershell
foundry complete <alias> "Your question here"
```

這會執行一次提示/回應流程，然後結束。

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
- 資源用量：作業系統監控工具 (工作管理員、活動監視器， `nvidia-smi`).

隨着上游的 CLI 遙測指令逐步穩定，可對工作階段 Markdown 文件作最少修改，將其納入。

### 自動化 Lint 防護

自動化 lint 工具可防止 Markdown 檔案的圍欄程式碼區塊內重新引入已棄用的 CLI 模式：

指令碼： `Workshop/scripts/lint_markdown_cli.py`

程式碼圍欄內會禁止使用已棄用的模式。

建議的替代方式：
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

## CLI → SDK 快速遷移對照表

| 工作 | CLI 單行指令 | SDK (Python) 對應方式 | 備註 |
|------|---------------|-------------------------|-------|
| 執行一次模型 (提示) | `foundry complete qwen3-0.6b "Hello"` | 初始化 `FoundryLocalManager` 並使用 `Configuration`，使用 `manager.catalog.get_model("qwen3-0.6b")`，下載/載入，呼叫 `manager.start_web_service()`，然後使用 `manager.urls[0] + "/v1"` | SDK 2.5.0 單例及可選的 Web 服務模式 |
| 下載 (快取) 模型 | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | 從 SDK 目錄解析模型 |
| 列出目錄中的模型 | `foundry model list` | `# use manager for each alias or maintain known list` | CLI 會彙總結果；SDK 目前須按別名逐一初始化 |
| 列出已快取的模型 | `foundry cache list` | 使用 Foundry Local CLI 檢查已下載的模型 | SDK 2.5.0 透過目錄管理模型 |
| 取得端點 URL | (隱式) | `manager.urls[0] + "/v1"` | 需要設定可選的 Web 服務 |
| 預熱模型 | `foundry run <alias>` 然後執行首個提示 | `chat_once(alias, messages=[...])` (公用程式) | 公用程式會處理初始冷啟動延遲預熱 |
| 量度延遲 | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (或新的匯出指令碼) | 建議使用指令碼，以獲得一致的指標 |
| 停止 / 卸載模型 | `foundry model unload <alias>` | (未有提供此功能－請重新啟動服務 / 程序) | 工作坊流程通常毋須此操作 |
| 取得 token 用量 | (檢視輸出) | `resp.usage.total_tokens` | 若後端回傳用量物件，便會提供此資訊 |

## 基準測試 Markdown 匯出

使用指令碼 `Workshop/scripts/export_benchmark_markdown.py` 執行全新的基準測試 (採用與……相同的邏輯 `samples/session03/benchmark_oss_models.py`) 並輸出適用於 GitHub 的 Markdown 表格及原始 JSON。

### 範例

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

產生的檔案：
| 檔案 | 內容 |
|------|----------|
| `benchmark_report.md` | Markdown 表格及解讀提示 |
| `benchmark_report.json` | 原始指標陣列 (用於比較差異 / 趨勢追蹤) |

在環境中設定 `BENCH_STREAM=1` 如獲支援，便會納入首個 token 延遲。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->