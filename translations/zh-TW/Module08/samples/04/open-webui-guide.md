# Open WebUI + Foundry Local 整合指南

本指南說明如何將 Open WebUI 連線至 Microsoft Foundry Local，透過本機 AI 模型打造專業且類似 ChatGPT 的介面。

## 概觀

Open WebUI 提供現代化、易於使用的聊天介面，可連線至任何相容於 OpenAI 的 API。將它連線至 Foundry Local 後，您就能享有：

- <strong>專業介面</strong>: 設計現代化、類似 ChatGPT 的介面
- <strong>本機隱私保護</strong>: 所有處理作業都在您的裝置上進行
- <strong>切換模型</strong>: 輕鬆切換不同的本機模型
- <strong>對話紀錄</strong>: 保留聊天紀錄與上下文
- <strong>上傳檔案</strong>: 文件分析與檔案處理功能
- <strong>自訂角色設定</strong>: 系統提示詞與角色自訂

## 先決條件

### 必要軟體

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### 載入模型

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## 快速設定 (建議方式)

### 步驟 1：使用 Docker 執行 Open WebUI

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### 步驟 2：初始設定

1. <strong>開啟瀏覽器</strong>: 前往 `http://localhost:3000`
2. <strong>建立帳戶</strong>: 設定管理員使用者 (第一位使用者會成為管理員)
3. <strong>確認連線</strong>: 模型應會自動顯示在下拉式選單中

### 步驟 3：測試連線

1. 從下拉式選單中選取您的模型 (例如：「qwen3-0.6b」)
2. 輸入測試訊息：「嗨! 你可以自我介紹一下嗎？」
3. 您應會看到本機模型以串流方式回覆

## 進階設定

### 環境變數

| 變數 | 用途 | 預設值 | 範例 |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local 端點 | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API 金鑰 (必須設定，但在本機不會使用) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | 工作階段加密金鑰 | 自動產生 | `your-secret-key` |
| `ENABLE_SIGNUP` | 允許新使用者註冊 | `True` | `False` |

### 手動設定 (替代方式)

如果環境變數無法運作，請手動設定：

1. <strong>開啟設定</strong>: 按一下「設定」 (齒輪圖示)
2. **前往「連線」**: 設定 → 連線 → OpenAI
3. **設定 API 詳細資料**:
   - API 基底 URL： `http://host.docker.internal:<port>/v1`
   - API 金鑰： `foundry-local-key` (任何值都可使用)
4. <strong>儲存並測試</strong>: 按一下「儲存」，然後使用模型進行測試

### 持續性資料儲存

若要保留對話與設定：

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 疑難排解

### 連線問題

<strong>問題</strong>: "連線遭拒」或模型未載入"

<strong>解決方法</strong>:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### 模型未顯示

<strong>問題</strong>: Open WebUI 的下拉式選單中沒有顯示模型

<strong>除錯步驟</strong>:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

<strong>修正方法</strong>: 確認模型已正確載入：
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker 網路問題

<strong>問題</strong>: `host.docker.internal` 無法解析

**Windows 解決方法**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

<strong>替代方式</strong>: 找出您電腦的 IP：
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### 效能問題

<strong>回應速度緩慢</strong>:
1. 確認模型是否使用 GPU 加速： `foundry model ls`
2. 確認系統資源充足 (RAM/GPU 記憶體)
3. 測試時可考慮使用較小的模型

<strong>記憶體問題</strong>:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## 使用指南

### 基本聊天

1. <strong>選取模型</strong>: 從下拉式選單中選擇 (顯示 Foundry Local 模型)
2. <strong>輸入訊息</strong>: 使用底部的文字輸入欄位
3. <strong>傳送</strong>: 按 Enter 或按一下「傳送」按鈕
4. <strong>檢視回覆</strong>: 即時查看串流回覆

### 進階功能

<strong>上傳檔案</strong>:
1. 按一下迴紋針圖示
2. 上傳文件 (PDF、TXT 等)
3. 針對內容提問
4. 模型會分析文件並根據內容回覆

<strong>自訂系統提示詞</strong>:
1. 設定 → 個人化
2. 設定自訂系統提示詞
3. 建立一致的 AI 個性/行為

<strong>對話管理</strong>:
- <strong>新增聊天</strong>: 按一下「+」開始新對話
- <strong>聊天紀錄</strong>: 從側邊欄存取先前的對話
- <strong>匯出</strong>: 將聊天紀錄下載為文字檔/JSON

<strong>模型比較</strong>:
1. 在多個瀏覽器分頁中開啟同一個 Open WebUI
2. 在每個分頁中選取不同模型
3. 比較各模型對相同提示詞的回覆

### 整合模式

<strong>開發工作流程</strong>:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## 正式環境部署

### 安全設定

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### 多使用者設定

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### 監控與記錄

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## 清理

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## 後續步驟

### 強化構想

1. <strong>自訂模型</strong>: 將您自行微調的模型新增至 Foundry Local
2. **API 整合**: 透過 Open WebUI 函式連線至外部 API
3. <strong>文件處理</strong>: 設定進階 RAG 管線
4. <strong>多模態</strong>: 設定視覺模型以分析影像

### 擴充考量

- <strong>負載平衡</strong>: 透過反向 Proxy 部署多個 Foundry Local 執行個體
- <strong>模型路由</strong>: 為不同用途配置不同模型
- <strong>資源管理</strong>: 針對並行使用者最佳化 GPU 記憶體
- <strong>備份策略</strong>: 定期備份對話資料與設定

## 參考資料

- [Open WebUI 文件](https://docs.openwebui.com/)
- [Open WebUI GitHub 存放庫](https://github.com/open-webui/open-webui)
- [Foundry Local 文件](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker 安裝指南](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->