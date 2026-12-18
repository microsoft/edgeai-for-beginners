# 工作坊筆記本－疑難排解指南

## 目錄

- [常見問題與解決方案](#common-issues-and-solutions)
- [第 04 堂的特定問題](#session-04-specific-issues)
- [第 05 堂的特定問題](#session-05-specific-issues)
- [第 06 堂的特定問題](#session-06-specific-issues)
- [硬體特定問題](#hardware-specific-issues)
- [診斷指令](#diagnostic-commands)
- [取得協助](#getting-help)

---

## 常見問題與解決方案

### 🔴 CUDA 記憶體不足

**錯誤訊息:**
```
CUDA failure 2: out of memory
```

**根本原因:** GPU 的 VRAM 不足以載入模型。

**解決方案:**

#### 選項 1：使用 CPU 版本 (建議)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 選項 2：在 GPU 上使用較小的模型
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 選項 3：清除 GPU 記憶體
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 選項 4：增加 GPU 記憶體 (如果可行)
- 關閉瀏覽器分頁、影片編輯器或其他 GPU 應用程式
- 降低 Windows 視覺效果
- 若同時有內建與獨立 GPU，請使用獨立 GPU

---

### 🔴 APIConnectionError：連線錯誤

**錯誤訊息:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**根本原因:** Foundry Local 服務未執行或無法存取。

**解決方案:**

#### 步驟 1：檢查服務狀態
```bash
foundry server status
```

#### 步驟 2：若服務已停止，請啟動服務
```bash
foundry server start
```

#### 步驟 3：確認端點
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 步驟 4：載入所需模型
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 步驟 5：重新啟動筆記本核心
啟動服務並載入模型後，請重新啟動筆記本核心並重新執行所有儲存格。

---

### 🔴 在目錄中找不到模型

**錯誤訊息:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**根本原因:** 模型尚未下載或載入 Foundry Local。

**解決方案:**

#### 選項 1：下載並載入模型
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 選項 2：使用自動選取模式
更新 CATALOG，使用基礎模型名稱 (不含 `-cpu` 後綴):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK 會自動選取最適合的版本 (CPU、GPU 或 NPU) 以符合您的硬體。

---

### 🔴 HttpResponseError：500 - 模型載入失敗

**錯誤訊息:**
```
HttpResponseError: 500 - Failed loading model
```

**根本原因:** 模型檔案已損毀或與硬體不相容。

**解決方案:**

#### 重新下載模型
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### 使用不同版本
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError：找不到模組

**錯誤訊息:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**根本原因:** 尚未安裝 foundry-local-sdk 套件。

**解決方案:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � 第一次請求速度緩慢

**症狀:** 第一次完成請求需要 30 秒以上，後續請求則很快。

**根本原因:** 這是正常情況——服務會在第一次請求時將模型載入記憶體。

**解決方案:**

#### 預先載入模型
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### 讓服務保持執行
```bash
# Start service manually and leave it running
foundry server start
```

---

## 第 04 堂的特定問題

### 連接埠設定錯誤

**問題:** 筆記本使用的是過時或不正確的端點。

**解決方案:**

1. 檢查 Foundry Local 使用的端點：
```bash
foundry server status
# Use the URL shown in the status output.
```

2. 更新筆記本中的儲存格 10：
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. 重新啟動核心，並重新執行儲存格 6、8、10、12、16、20、22

---

### 模型選取錯誤

**問題:** 筆記本顯示 gpt-oss-20b 或 qwen2.5-7b，而不是 qwen2.5-1.5b

**解決方案:**

1. 重新啟動筆記本核心 (清除舊的變數狀態)
2. 重新執行儲存格 10 (設定模型別名)
3. 重新執行儲存格 12 (顯示設定)
4. **確認:** 儲存格 12 應顯示 `LLM Model: qwen2.5-1.5b`

---

### 診斷儲存格執行失敗

**問題:** 儲存格 16 顯示「❌ 找不到 Foundry Local 服務!"

**解決方案:**

1. 確認服務正在執行：
```bash
foundry server status
```

2. 手動測試端點：
```bash
curl http://localhost:<port>/v1/models
```

3. 如果 curl 可正常運作，但筆記本不行：
   - 重新啟動筆記本核心
   - 依序重新執行儲存格：6、8、10、12、14、16

4. 如果 curl 失敗：
   - 啟動服務： `foundry server start`
   - 載入模型： `foundry run phi-4-mini` 以及 `foundry run qwen2.5-1.5b`

---

### 執行前檢查失敗

**問題:** 即使診斷通過，儲存格 20 仍顯示連線錯誤

**解決方案:**

1. 確認模型已載入：
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. 如果缺少模型：
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. 載入模型後重新執行儲存格 20

---

### 比較結果顯示 None 值

**問題:** 儲存格 22 已完成，但延遲時間顯示為 None

**解決方案:**

1. 先確認執行前檢查已通過 (儲存格 20)
2. 重新執行儲存格 22——模型可能需要先預熱
3. 確認兩個模型都已載入： `foundry model list`

---

## 第 05 堂的特定問題

### 代理程式使用錯誤的模型

**問題:** 代理程式未使用預期的模型

**解決方案:**

確認設定：
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

若模型不正確，請重新啟動核心。

---

### 記憶體上下文溢位

**問題:** 代理程式的回應品質隨時間下降

**解決方案:** 已自動處理——代理程式只會在記憶體中保留最近 6 則訊息。

---

## 第 06 堂的特定問題

### CPU 與 GPU 模型混淆

**問題:** 使用預設設定時出現 CUDA 錯誤

**解決方案:** 目前的預設設定使用 CPU 模型。如果看到 CUDA 錯誤：

1. 確認您使用的是預設 CPU 目錄：
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. 重新啟動核心並重新執行所有儲存格

---

### 意圖偵測無法運作

**問題:** 提示被導向錯誤的模型

**解決方案:**

測試意圖偵測：
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

如果需要調整模式，請更新 RULES。

---

## 硬體特定問題

### NVIDIA GPU

**檢查 GPU 狀態:**
```bash
nvidia-smi
```

**常見問題:**
- <strong>驅動程式過時</strong>: 更新 NVIDIA 驅動程式
- **CUDA 版本不相符**: 重新安裝 Foundry Local
- **GPU 記憶體碎片化**: 重新啟動系統

### Qualcomm NPU

**檢查 NPU 狀態:**
```bash
foundry device info
```

**常見問題:**
- **未安裝 NPU 驅動程式**: 安裝 Qualcomm NPU 驅動程式
- **沒有可用的 NPU 版本**: 使用 CPU 版本
- **Windows 版本過舊**: 更新至最新的 Windows 11

### 僅使用 CPU 的系統

**建議模型:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**效能提示:**
- 使用最小的模型
- 降低 max_tokens
- 對第一次請求多點耐心

---

## 診斷指令

### 檢查所有項目
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### 在 Python 中
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## 取得協助

### 1. 檢查記錄
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub 問題
- 搜尋現有問題： https://github.com/microsoft/Foundry-Local/issues
- 建立新問題並附上：
  - 錯誤訊息 (完整文字)
  - 的輸出 `foundry server status`
  - 的輸出 `foundry --version`
  - GPU/NPU 資訊 (nvidia-smi 等)
  - 重現步驟

### 3. 文件
- <strong>主要儲存庫</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI 參考**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>疑難排解</strong>: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## 快速修正檢查清單

發生問題時，請依序嘗試以下步驟：

- [ ] 確認服務正在執行： `foundry server status`
- [ ] 重新啟動服務： `foundry server stop && foundry server start`
- [ ] 確認模型存在： `foundry model list | grep phi-4-mini`
- [ ] 載入所需模型： `foundry run phi-4-mini`
- [ ] 檢查 GPU 記憶體： `nvidia-smi` (若使用 NVIDIA)
- [ ] 使用支援 CPU 的基礎別名，例如 `qwen3-0.6b`；讓目錄選取版本
- [ ] 重新啟動筆記本核心
- [ ] 清除筆記本輸出並重新執行所有儲存格
- [ ] 重新安裝 SDK： `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] 重新啟動系統 (最後手段)

---

## 預防提示

### 最佳做法

1. **務必先檢查服務:**
   ```bash
   foundry server status
   ```

2. **預設使用 CPU 版本:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **執行筆記本前預先載入模型:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **讓服務保持執行:**
   - 不要無故停止並/啟動服務
   - 讓服務在工作階段之間於背景執行

5. **監控資源:**
   - 執行前檢查 GPU 記憶體
   - 關閉不必要的 GPU 應用程式
   - 使用工作管理員 / nvidia-smi

6. **定期更新:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**最後更新日期:** 2025 年 10 月 8 日

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->