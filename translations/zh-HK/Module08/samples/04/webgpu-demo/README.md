# WebGPU + ONNX Runtime 示範

此示範展示如何使用 WebGPU 進行硬件加速，直接在瀏覽器中執行 AI 模型。

## 示範內容

- **瀏覽器內執行 AI**: 完全在瀏覽器中執行模型
- **WebGPU 加速**: 在可用時進行硬件加速推論
- <strong>以私隱為先</strong>: 資料不會離開你的裝置
- <strong>無需安裝</strong>: 適用於任何相容的瀏覽器
- <strong>自動切換</strong>: 如果無法使用 WebGPU，則改用 CPU

## 系統要求

**瀏覽器相容性:**
- Chrome/Edge 113+，並已啟用 WebGPU
- 檢查 WebGPU 狀態： `chrome://gpu`
- 啟用 WebGPU： `chrome://flags/#enable-unsafe-webgpu`

## 執行示範

### 選項 1：本機伺服器 (建議)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### 選項 2：VS Code Live Server

1. 在 VS Code 安裝「Live Server」擴充功能
2. 按右鍵 `index.html` →「Open with Live Server」
3. 示範會自動在瀏覽器中開啟

## 你會看到的內容

1. **WebGPU 偵測**: 檢查瀏覽器相容性
2. <strong>模型載入</strong>: 下載並初始化 MNIST 分類器
3. <strong>推論執行</strong>: 使用範例資料進行預測
4. <strong>效能指標</strong>: 顯示載入時間和推論速度
5. <strong>結果顯示</strong>: 預測信心度和原始輸出

## 預期效能

| 執行提供者 | 模型載入 | 推論 | 備註 |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 秒 | ~10–50 毫秒 | 硬件加速 |
| **CPU (WASM)** | ~2–5 秒 | ~50–200 毫秒 | 軟件後備方案 |

## 疑難排解

**無法使用 WebGPU:**
- 更新至 Chrome/Edge 113+
- 在以下位置啟用 WebGPU： `chrome://flags`
- 檢查 GPU 驅動程式是否為最新版本
- 示範會自動切換至 CPU

**載入錯誤:**
- 確保透過 HTTP 提供服務 (而非 file://)
- 檢查網絡連線，以便下載模型
- 確認 CORS 沒有封鎖 ONNX 模型

**效能問題:**
- WebGPU 比 CPU 快得多
- 首次執行可能會因下載模型而較慢
- 之後執行時會使用瀏覽器快取

## 與 Foundry Local 整合

此 WebGPU 示範展示了 Foundry Local 的互補功能：

- <strong>用戶端推論</strong> 以達致最佳私隱保障
- <strong>離線功能</strong> 在沒有互聯網連線時使用  
- <strong>邊緣部署</strong> 適用於資源有限的環境
- <strong>混合式架構</strong> 結合本機與伺服器推論

用於正式環境的應用程式可考慮：
- 使用 Foundry Local 進行伺服器端推論
- 使用 WebGPU 進行用戶端預處理/後處理
- 在本機推論與遠端推論之間/實作智能路由

## 技術詳情

**使用的模型:**
- MNIST 數字分類器 (ONNX 格式)
- 輸入：28x28 灰階圖像
- 輸出：10 類別機率分佈
- 大小： ~500KB (可快速下載)

**ONNX Runtime Web:**
- 用於 GPU 加速的 WebGPU 執行提供者
- 用於 CPU 後備方案的 WASM 執行提供者
- 自動最佳化和計算圖最佳化

**瀏覽器 API:**
- 使用 WebGPU 存取硬件
- 使用 Web Workers 在背景處理 (未來改進)
- 使用 WebAssembly 進行高效運算

## 下一步

- 嘗試使用自訂 ONNX 模型
- 實作圖片上載和分類功能
- 為較大型模型加入串流推論
- 整合攝影機/和麥克風輸入

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->