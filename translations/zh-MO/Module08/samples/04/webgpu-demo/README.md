# WebGPU + ONNX Runtime 示範

此示範展示如何使用 WebGPU 進行硬件加速，直接在瀏覽器中執行 AI 模型。

## 示範內容

- **瀏覽器內 AI**: 完全在瀏覽器中執行模型
- **WebGPU 加速**: 如可用，便使用硬件加速進行推論
- <strong>私隱優先</strong>: 資料不會離開你的裝置
- <strong>無需安裝</strong>: 可在任何相容的瀏覽器中使用
- <strong>自動切換</strong>: 如無法使用 WebGPU，便改用 CPU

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

1. 在 VS Code 中安裝「Live Server」擴充功能
2. 按右鍵 `index.html` →「使用 Live Server 開啟」
3. 示範會自動在瀏覽器中開啟

## 你會看到的內容

1. **WebGPU 偵測**: 檢查瀏覽器相容性
2. <strong>模型載入</strong>: 下載並初始化 MNIST 分類器
3. <strong>執行推論</strong>: 使用範例資料進行預測
4. <strong>效能指標</strong>: 顯示載入時間及推論速度
5. <strong>結果顯示</strong>: 預測信心度及原始輸出

## 預期效能

| 執行提供者 | 模型載入 | 推論 | 備註 |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 秒 | ~10–50 毫秒 | 硬件加速 |
| **CPU (WASM)** | ~2–5 秒 | ~50–200 毫秒 | 軟件後備方案 |

## 疑難排解

**無法使用 WebGPU:**
- 請更新至 Chrome/Edge 113+
- 在以下位置啟用 WebGPU `chrome://flags`
- 檢查 GPU 驅動程式是否為最新版本
- 示範會自動改用 CPU

**載入錯誤:**
- 請確保透過 HTTP 提供服務 (而非 file://)
- 檢查網絡連線，以確保可下載模型
- 確認 CORS 沒有阻止 ONNX 模型

**效能問題:**
- 與 CPU 相比，WebGPU 可大幅提升速度
- 首次執行可能會因下載模型而較慢
- 之後執行時會使用瀏覽器快取

## 與 Foundry Local 整合

此 WebGPU 示範透過以下方式補充 Foundry Local：

- <strong>用戶端推論</strong> 以達至極致私隱
- <strong>離線功能</strong> 在沒有網絡時使用  
- <strong>邊緣部署</strong> 適用於資源受限的環境
- <strong>混合架構</strong> 結合本機及伺服器推論

在正式應用程式中，可考慮：
- 使用 Foundry Local 進行伺服器端推論
- 使用 WebGPU 進行用戶端前處理/後處理
- 在本機/遠端推論之間實施智能路由

## 技術詳情

**所用模型:**
- MNIST 數字分類器 (ONNX 格式)
- 輸入：28x28 灰階影像
- 輸出：10 類別機率分佈
- 大小： ~500KB (可快速下載)

**ONNX Runtime Web:**
- 用於 GPU 加速的 WebGPU 執行提供者
- 用於 CPU 後備方案的 WASM 執行提供者
- 自動最佳化及計算圖最佳化

**瀏覽器 API:**
- 使用 WebGPU 存取硬件
- 使用 Web Workers 在背景處理 (未來改進)
- 使用 WebAssembly 進行高效運算

## 後續步驟

- 嘗試使用自訂 ONNX 模型
- 實作實際的圖像上載及分類功能
- 為較大型模型加入串流推論
- 整合相機/麥克風輸入

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->