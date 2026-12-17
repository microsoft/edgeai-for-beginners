# Workshop Notebooks－快速入門指南

## 目錄

- [先決條件](#prerequisites)
- [初始設定](#initial-setup)
- [工作階段 04：模型比較](#session-04-model-comparison)
- [工作階段 05：多代理程式協調器](#session-05-multi-agent-orchestrator)
- [工作階段 06：以意圖為基礎的模型路由](#session-06-intent-based-model-routing)
- [環境變數](#environment-variables)
- [常用命令](#common-commands)

---

## 先決條件

### 1. 安裝 Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**確認安裝:**
```bash
foundry --version
```

### 2. 安裝 Python 相依套件

```bash
cd Workshop
pip install -r requirements.txt
```

或個別安裝：
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## 初始設定

### 啟動 Foundry Local 服務

**執行任何筆記本之前都必須先完成:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

預期輸出：
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### 下載並載入模型

筆記本預設使用以下模型：

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### 確認設定

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## 工作階段 04：模型比較

### 目的
比較小型語言模型的效能 (SLM) 與大型語言模型 (LLM).

### 快速設定

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### 執行筆記本

1. <strong>開啟</strong> `session04_model_compare.ipynb` 在 VS Code 或 Jupyter 中
2. <strong>重新啟動核心</strong> (核心 → 重新啟動核心)
3. <strong>執行所有儲存格</strong> 依序

### 重要設定

**預設模型:**
- **SLM:** `phi-4-mini` (~4GB RAM，速度較快)
- **LLM:** `qwen2.5-1.5b` (~3GB RAM，經記憶體最佳化)

**環境變數 (選用):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### 預期輸出

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### 自訂

**使用不同的模型:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**自訂提示:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### 驗證檢查清單

- [ ] 儲存格 12 顯示正確的模型 (phi-4-mini、qwen2.5-1.5b)
- [ ] 儲存格 12 顯示正確的端點 (連接埠 <port>)
- [ ] 儲存格 16 診斷通過 (✅ 服務正在執行)
- [ ] 儲存格 20 執行前檢查通過 (兩個模型皆正常)
- [ ] 儲存格 22 比較完成並顯示延遲值
- [ ] 儲存格 24 驗證顯示 🎉 所有檢查皆已通過!

### 時間估計
- **首次執行:** 5–10 分鐘 (包含模型下載時間)
- **後續執行:** 1–2 分鐘

---

## 工作階段 05：多代理程式協調器

### 目的
示範如何使用 Foundry Local SDK 進行多代理程式協作，讓代理程式共同產生經過完善的輸出。

### 快速設定

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### 執行筆記本

1. <strong>開啟</strong> `session05_agents_orchestrator.ipynb`
2. <strong>重新啟動核心</strong>
3. <strong>執行所有儲存格</strong> 依序

### 重要設定

**預設設定 (兩個代理程式使用相同模型):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**進階設定 (使用不同模型):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### 架構

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### 預期輸出

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### 擴充功能

**新增更多代理程式:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**批次測試:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### 時間估計
- **首次執行:** 3–5 分鐘
- **後續執行:** 每個問題 1–2 分鐘

---

## 工作階段 06：以意圖為基礎的模型路由

### 目的
根據偵測到的意圖，將提示智慧地路由至專用模型。

### 快速設定

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**注意:** 工作階段 06 預設使用 CPU 模型，以確保最大的相容性。

### 執行筆記本

1. <strong>開啟</strong> `session06_models_router.ipynb`
2. <strong>重新啟動核心</strong>
3. <strong>執行所有儲存格</strong> 依序

### 重要設定

**預設目錄 (CPU 模型):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**替代方案 (GPU 模型):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### 意圖偵測

路由器會使用 regex 模式偵測意圖：

| 意圖 | 模式範例 | 路由至 |
|--------|-----------------|-----------|
| `code` | 「refactor」、「implement function」 | phi-3.5-mini |
| `classification` | 「categorize」、「classify this」 | qwen2.5-0.5b |
| `summarize` | 「summarize」、「tl;dr」 | qwen3-0.6b |
| `general` | 其他所有情況 | qwen3-0.6b |

### 預期輸出

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### 自訂

**新增自訂意圖:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**啟用 Token 追蹤:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### 切換至 GPU 模型

如果您有 8GB 以上的 VRAM：

1. 在 **儲存格 #6**, 將 CPU 目錄註解掉
2. 取消註解 GPU 目錄
3. 載入 GPU 模型：
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. 重新啟動核心並重新執行筆記本

### 時間估計
- **首次執行:** 5–10 分鐘 (模型載入)
- **後續執行:** 每次測試 30–60 秒

---

## 環境變數

### 全域設定

啟動 Jupyter 前先設定/VS Code：

**Windows (命令提示字元):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### 筆記本內設定

在任何筆記本的開頭設定：

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## 常用命令

### 服務管理

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### 模型管理

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### 測試端點

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### 診斷命令

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## 最佳做法

### 開始使用任何筆記本之前

1. **確認服務正在執行:**
   ```bash
   foundry server status
   ```

2. **確認模型已載入:**
   ```bash
   foundry model list
   ```

3. <strong>重新啟動筆記本核心</strong> 若要重新執行

4. <strong>清除所有輸出</strong> 以便乾淨地執行

### 資源管理

1. **預設使用 CPU 模型** 以確保相容性
2. **切換至 GPU 模型** 僅在您有 8GB 以上 VRAM 時使用
3. **關閉其他 GPU 應用程式** 再開始執行
4. <strong>讓服務保持執行</strong> 以供不同筆記本工作階段使用
5. <strong>監控資源使用情況</strong> 使用工作管理員 / nvidia-smi

### 疑難排解

1. <strong>務必先檢查服務</strong> 再開始偵錯程式碼
2. <strong>重新啟動核心</strong> 若看到過期的設定
3. <strong>重新執行診斷儲存格</strong> 每次變更後
4. <strong>檢查模型名稱</strong> 確認其與已載入的模型相符
5. <strong>確認端點連接埠</strong> 確認其與服務狀態相符

---

## 快速參考：模型別名

### 常用模型

| 別名 | 大小 | 最適用途 | RAM/VRAM | 變體 |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | 一般聊天、摘要 | 4–6GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | 程式碼生成、重構 | 3–5GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | 一般任務、效率高 | 3–4GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | 快速、資源需求低 | 2–3GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | 分類、資源需求極低 | 1–2GB | `-cpu`, `-cuda-gpu` |

### 變體命名

- <strong>基本名稱</strong> (例如， `phi-4-mini`)：自動為您的硬體選取最佳變體
- **`-cpu`**: 針對 CPU 最佳化，適用於各種環境
- **`-cuda-gpu`**: 針對 NVIDIA GPU 最佳化，需要 8GB 以上 VRAM
- **`-npu`**: 針對 Qualcomm NPU 最佳化，需要 NPU 驅動程式

**建議:** 使用基本名稱 (不加後綴) 並讓 Foundry Local 自動選取最佳變體。

---

## 成功指標

看到以下內容就表示已準備就緒：

✅ `foundry server status` 顯示「running」
✅ `foundry model list` 顯示您所需的模型
✅ 服務可透過正確的端點連線
✅ 健康檢查傳回 200 OK
✅ 筆記本診斷儲存格通過
✅ 輸出中沒有連線錯誤

---

## 取得協助

### 文件
- <strong>主要儲存庫</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 參考**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>疑難排解</strong>: 請參閱 `troubleshooting.md` 此目錄中的內容

### GitHub 問題
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**最後更新:** 2025 年 10 月 8 日
**版本:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->