# WebGPU + ONNX Runtime 示範

此示範展示如何使用 WebGPU 進行硬體加速，直接在瀏覽器中執行 AI 模型。

## 此示範展示的功能

- **以瀏覽器為基礎的 AI**: 完全在瀏覽器中執行模型
- **WebGPU 加速**: 可用時進行硬體加速推論
- <strong>以隱私為優先</strong>: 資料不會離開您的裝置
- <strong>免安裝</strong>: 可在任何相容的瀏覽器中運作
- <strong>平順切換</strong>: 若無法使用 WebGPU，則改用 CPU

## 需求

**瀏覽器相容性:**
- Chrome/已啟用 WebGPU 的 Edge 113 以上版本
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
2. 按一下滑鼠右鍵 `index.html` →「使用 Live Server 開啟」
3. 示範會自動在瀏覽器中開啟

## 您將看到的內容

1. **WebGPU 偵測**: 檢查瀏覽器相容性
2. <strong>模型載入</strong>: 下載並初始化 MNIST 分類器
3. <strong>推論執行</strong>: 使用範例資料執行預測
4. <strong>效能指標</strong>: 顯示載入時間和推論速度
5. <strong>結果顯示</strong>: 預測信心度與原始輸出

## 預期效能

| 執行提供者 | 模型載入 | 推論 | 備註 |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~約 2–5 秒 | ~約 10–50 毫秒 | 硬體加速 |
| **CPU (WASM)** | ~約 2–5 秒 | ~約 50–200 毫秒 | 軟體備援 |

## 疑難排解

**無法使用 WebGPU:**
- 更新至 Chrome/Edge 113 以上版本
- 在以下位置啟用 WebGPU： `chrome://flags`
- 確認 GPU 驅動程式為最新版本
- 示範會自動改用 CPU

**載入錯誤:**
- 確認您是透過 HTTP 提供服務 (而非 file://)
- 檢查網路連線，確保可下載模型
- 確認 CORS 沒有封鎖 ONNX 模型

**效能問題:**
- WebGPU 相較於 CPU 可大幅提升速度
- 首次執行可能因下載模型而較慢
- 後續執行會使用瀏覽器快取

## 與 Foundry Local 整合

此 WebGPU 示範可補足 Foundry Local，展示以下功能：

- <strong>用戶端推論</strong> 以提供最高程度的隱私保護
- <strong>離線功能</strong> 在無法連上網際網路時使用  
- <strong>邊緣部署</strong> 適用於資源受限的環境
- <strong>混合式架構</strong> 結合本機與伺服器端推論

對於正式環境的應用程式，請考慮：
- 使用 Foundry Local 進行伺服器端推論
- 使用 WebGPU 進行用戶端前處理/後處理
- 在本機與遠端推論之間/實作智慧路由

## 技術詳細資訊

**使用的模型:**
- MNIST 數字分類器 (ONNX 格式)
- 輸入：28x28 灰階影像
- 輸出：10 類別機率分布
- 大小： ~500KB (快速下載)

**ONNX Runtime Web:**
- 用於 GPU 加速的 WebGPU 執行提供者
- 用於 CPU 備援的 WASM 執行提供者
- 自動最佳化與圖形最佳化

**瀏覽器 API:**
- 用於硬體存取的 WebGPU
- 用於背景處理的 Web Workers (未來改進)
- 用於高效率運算的 WebAssembly

## 後續步驟

- 嘗試使用自訂 ONNX 模型
- 實作實際的影像上傳與分類
- 為較大型模型新增串流推論
- 整合相機/麥克風輸入

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->