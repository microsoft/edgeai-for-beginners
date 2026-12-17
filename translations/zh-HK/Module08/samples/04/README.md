# 範例 04：使用 Chainlit 建立生產級聊天應用程式

此範例全面展示如何使用 Microsoft Foundry Local 建立多種可供正式環境使用的聊天應用程式，當中包括現代化網頁介面、串流回應，以及尖端瀏覽器技術。

## 內容包括

- **🚀 Chainlit 聊天應用程式** (`app.py`)：支援串流的生產級聊天應用程式
- **🌐 WebGPU 示範** (`webgpu-demo/`)：透過硬件加速進行瀏覽器端 AI 推理
- **🎨 Open WebUI 整合** (`open-webui-guide.md`)：專業的 ChatGPT 風格介面
- **📚 教學筆記本** (`chainlit_app.ipynb`)：互動式學習教材

## 快速開始

### 1. Chainlit 聊天應用程式

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

開啟位置： `http://localhost:8080`

### 2. WebGPU 瀏覽器示範

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

開啟位置： `http://localhost:5173`

### 3. 設定 Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

開啟位置： `http://localhost:3000`

## 架構模式

### 本機與雲端決策矩陣

| 情境 | 建議 | 原因 |
|----------|----------------|--------|
| <strong>私隱敏感資料</strong> | 🏠 本機 (Foundry) | 資料絕不會離開裝置 |
| <strong>複雜推理</strong> | ☁️ 雲端 (Azure OpenAI) | 可使用規模更大的模型 |
| <strong>即時聊天</strong> | 🏠 本機 (Foundry) | 延遲較低，回應較快 |
| <strong>文件分析</strong> | 🔄 混合式 | 本機用於擷取，雲端用於分析 |
| <strong>程式碼生成</strong> | 🏠 本機 (Foundry) | 私隱保障 + 專門模型 |
| <strong>研究任務</strong> | ☁️ 雲端 (Azure OpenAI) | 需要廣泛的知識庫 |

### 技術比較

| 技術 | 使用情境 | 優點 | 缺點 |
|------------|----------|------|------|
| **Chainlit** | Python 開發人員、快速原型製作 | 設定簡單，支援串流 | 僅限 Python |
| **WebGPU** | 最高私隱保障、離線情境 | 瀏覽器原生功能，無需伺服器 | 模型規模有限 |
| **Open WebUI** | 正式環境部署、團隊 | 專業介面、使用者管理 | 需要 Docker |

## 先決條件

- **Foundry Local**: 已安裝並正在執行 ([下載](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 至 3.13，並使用虛擬環境
- **Chainlit**: 2.12.0，安裝自 `Module08/requirements.txt`
- <strong>模型</strong>: 相容的本機模型，例如 `qwen3-0.6b`
- <strong>瀏覽器</strong>: Chrome/支援 WebGPU 的 Edge，供示範使用
- **Docker**: 適用於 Open WebUI (可選)

## 安裝與設定

### 1. 設定 Python 環境

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. 設定 Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## 範例應用程式

### Chainlit 聊天應用程式

**功能:**
- 🚀 <strong>即時串流</strong>: Token 會在生成時逐一顯示
- 🛡️ <strong>穩健的錯誤處理</strong>: 妥善降級及復原
- 🎨 <strong>現代化介面</strong>: 開箱即用的專業聊天介面
- 🔧 <strong>彈性設定</strong>: 環境變數及自動偵測
- 📱 <strong>響應式設計</strong>: 適用於桌面及流動裝置

**快速開始:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU 瀏覽器示範

**功能:**
- 🌐 **瀏覽器原生 AI**: 無需伺服器，完全在瀏覽器中執行
- ⚡ **WebGPU 加速**: 可用時啟用硬件加速
- 🔒 <strong>最高私隱保障</strong>: 資料絕不會離開你的裝置
- 🎯 <strong>無需安裝</strong>: 適用於任何相容的瀏覽器
- 🔄 <strong>平穩降級</strong>: WebGPU 不可用時改用 CPU

**執行:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI 整合

**功能:**
- 🎨 **ChatGPT 風格介面**: 專業而熟悉的介面
- 👥 <strong>支援多位使用者</strong>: 使用者帳戶及對話記錄
- 📁 <strong>檔案處理</strong>: 上載及分析文件
- 🔄 <strong>切換模型</strong>: 輕鬆切換不同模型
- 🐳 **Docker 部署**: 可供正式環境使用的容器化設定

**快速設定:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 設定參考

### 環境變數

| 變數 | 說明 | 預設值 | 範例 |
|----------|-------------|---------|----------|
| `MODEL` | 要使用的模型別名 | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local 端點 | 自動偵測 | `http://localhost:<port>` |
| `API_KEY` | API 金鑰 (本機使用時可選) | `""` | `your-api-key` |

## 疑難排解

### 常見問題

**Chainlit 應用程式:**

1. **服務無法使用:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **連接埠衝突:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python 環境問題:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU 示範:**

1. **不支援 WebGPU:**
   - 更新至 Chrome/Edge 113+
   - 啟用 WebGPU： `chrome://flags/#enable-unsafe-webgpu`
   - 檢查 GPU 狀態： `chrome://gpu`
   - 示範會自動改用 CPU

2. **模型載入錯誤:**
   - 確保網絡連線正常，以便下載模型
   - 檢查瀏覽器主控台有否 CORS 錯誤
   - 確認你是透過 HTTP 提供服務 (而非 file://)

**Open WebUI:**

1. **連線遭拒:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **模型未有顯示:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### 驗證清單

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## 進階用法

### 效能最佳化

**Chainlit:**
- 使用串流，提升感知效能
- 實作連線集區，以應付高並行量
- 快取模型回應，以便重複查詢時使用
- 對話記錄較長時監察記憶體用量

**WebGPU:**
- 使用 WebGPU，以取得最高私隱保障及速度
- 實作模型量化，以使用較小型模型
- 使用 Web Workers 在背景處理工作
- 在瀏覽器儲存空間快取已編譯的模型

**Open WebUI:**
- 使用持續性磁碟區儲存對話記錄
- 為 Docker 容器設定資源限制
- 為使用者資料實作備份策略
- 設定反向代理以終止 SSL

### 整合模式

**混合式本機/雲端:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**多模態管道:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## 正式環境部署

### 安全注意事項

- **API 金鑰**: 使用環境變數，絕不要硬編碼
- <strong>網絡</strong>: 正式環境使用 HTTPS；團隊存取時可考慮使用 VPN
- <strong>存取控制</strong>: 為 Open WebUI 實作驗證機制
- <strong>資料私隱</strong>: 審核哪些資料保留在本機，哪些資料會傳送至雲端
- <strong>更新</strong>: 保持 Foundry Local 及容器為最新版本

### 監察及維護

- <strong>健康狀態檢查</strong>: 實作端點監察
- <strong>記錄</strong>: 集中管理所有元件的記錄
- <strong>指標</strong>: 追蹤回應時間、錯誤率及資源用量
- <strong>備份</strong>: 定期備份對話資料及設定

## 參考資料及資源

### 說明文件
- [Chainlit 說明文件](https://docs.chainlit.io/) - 完整框架指南
- [Foundry Local 說明文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft 官方文件
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU 整合
- [Open WebUI 說明文件](https://docs.openwebui.com/) - 進階設定

### 範例檔案
- [`app.py`](../../../../../Module08/samples/04/app.py) - 生產級 Chainlit 應用程式
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - 教學筆記本
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - 瀏覽器端 AI 推理
- [`open-webui-guide.md`](./open-webui-guide.md) - 完整 Open WebUI 設定

### 相關範例
- [第 4 節說明文件](../../04.CuttingEdgeModels.md) - 完整課節指南
- [Foundry Local 範例](https://github.com/microsoft/foundry-local/tree/main/samples) - 官方範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->