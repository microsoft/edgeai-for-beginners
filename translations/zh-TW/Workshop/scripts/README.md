# 工作坊指令碼

此目錄包含用於維護工作坊教材品質與一致性的自動化和支援指令碼。

## 目錄

| 檔案 | 用途 |
|------|---------|
| `lint_markdown_cli.py` | 檢查 Markdown 程式碼區塊，阻擋已淘汰的 Foundry Local CLI 指令模式。 |
| `export_benchmark_markdown.py` | 執行多模型延遲基準測試，並產生 Markdown 和 JSON 報告。 |

## 1. Markdown CLI 模式檢查器

`lint_markdown_cli.py` 掃描所有非翻譯 `.md` 檔案，找出不允許的 Foundry Local CLI 模式 <strong>在圍欄程式碼區塊中</strong> (``` ... ```)。說明性文字仍可為提供歷史背景而提及已淘汰的指令。

### 已淘汰的模式 (在程式碼圍欄中封鎖)

檢查器會封鎖已淘汰的 CLI 模式。請改用新式替代方案。

### 必要的替代方式
| 已淘汰 | 改用 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | 基準測試指令碼與系統工具 (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### 結束代碼
| 代碼 | 意義 |
|------|---------|
| 0 | 未偵測到違規項目 |
| 1 | 找到一或多個已淘汰的模式 |

### 在本機執行
在儲存庫根目錄中 (建議):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux：
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Pre-Commit Hook (選用)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
這會阻擋引入已淘汰模式的提交。

### CI 整合
GitHub Actions 工作流程 (`.github/workflows/markdown-cli-lint.yml`) 會在每次推送和提取要求時執行檢查器，目標為 `main` 和 `Reactor` 分支。合併前必須修正失敗的工作。

### 新增已淘汰的模式
1. 開啟 `lint_markdown_cli.py`.
2. 附加一個 tuple `(regex, suggestion)` 至 `DEPRECATED` 清單。使用原始字串，並在適當處加入 `\b` 字詞邊界。
3. 在本機執行檢查器以確認能偵測到。
4. 提交並推送；CI 會強制執行新規則。

新增範例：
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 允許說明性提及
由於只會檢查圍欄程式碼區塊，因此你可以放心在敘述文字中說明已淘汰的指令。如果你 <em>必須</em> 在圍欄程式碼區塊中展示指令以作對比，請新增一個不含 <strong>的圍欄程式碼區塊</strong> 三個反引號 (例如使用縮排或引號) 或改寫成虛構形式。

### 略過特定檔案 (進階)
如有需要，請在儲存庫外的獨立檔案中放入舊版範例，或在草稿期間使用不同副檔名重新命名。翻譯副本會自動略過 (包含以下內容的路徑 `translations`).

### 疑難排解
| 問題 | 原因 | 解決方式 |
|-------|-------|-----------|
| 檢查器標示了你更新的行 | 正規表示式範圍過廣 | 使用額外的字詞邊界縮小模式範圍 (`\b`) 或錨點 |
| CI 失敗，但本機通過 | Python 版本不同，或有未提交的變更 | 在本機重新執行、確認工作目錄乾淨，並檢查工作流程使用的 Python 版本 (3.11) |
| 需要暫時略過 | 緊急修補 | 之後立即套用修正；考慮使用臨時分支並提交後續提取要求 (避免新增略過開關) |

### 理由
讓文件與 <em>目前</em> 穩定的 CLI 介面保持一致，可避免工作坊進行受阻與學員困惑，並透過維護中的 Python 指令碼集中進行效能測量，避免 CLI 子指令逐漸偏離。

---
作為工作坊品質工具鏈的一部分進行維護。若要提出改進 (例如自動修正建議或產生 HTML 報告)，請開啟問題或提交 PR。

## 2. 範例驗證指令碼

`validate_samples.py` 驗證所有 Python 範例檔案的語法、匯入項目及最佳實務遵循情況。

### 使用方式
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### 檢查項目
- ✅ Python 語法有效性
- ✅ 是否包含必要的匯入項目
- ✅ 錯誤處理實作 (詳細模式)
- ✅ 型別提示的使用情況 (詳細模式)
- ✅ 函式文件字串 (詳細模式)
- ✅ SDK 參考連結 (詳細模式)

### 環境變數
- `SKIP_IMPORT_CHECK=1` - 略過匯入驗證
- `SKIP_SYNTAX_CHECK=1` - 略過語法驗證

### 結束代碼
- `0` - 所有範例皆通過驗證
- `1` - 一或多個範例驗證失敗

## 3. 範例測試執行器

`test_samples.py` 對所有範例執行冒煙測試，以確認它們能無錯誤地執行。

### 使用方式
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### 必要條件
- Foundry Local 服務正在執行： `foundry server start`
- 模型已載入： `foundry run phi-4-mini`
- 相依性已安裝： `pip install -r requirements.txt`

### 測試項目
- ✅ 範例可執行且不會發生執行階段錯誤
- ✅ 產生必要的輸出
- ✅ 失敗時適當處理錯誤
- ✅ 效能 (執行時間)

### 環境變數
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - 用於測試的模型
- `TEST_TIMEOUT=30` - 每個範例的逾時秒數

### 預期的失敗情況
若未安裝選用的相依性，部分測試可能會失敗 (例如 `ragas`, `sentence-transformers`)。請使用以下指令安裝：
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 結束代碼
- `0` - 所有測試皆通過
- `1` - 一或多個測試失敗

## 4. 基準測試 Markdown 匯出器

指令碼： `export_benchmark_markdown.py`

為一組模型產生可重現的效能表格。

### 使用方式
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 輸出
| 檔案 | 說明 |
|------|-------------|
| `benchmark_report.md` | Markdown 表格 (平均值、p95、tokens/秒，可選擇測量首個 token) |
| `benchmark_report.json` | 用於差異比較與歷史紀錄的原始指標陣列 |

### 選項
| 旗標 | 說明 | 預設值 |
|------|-------------|---------|
| `--models` | 以逗號分隔的模型別名 | (必要) |
| `--prompt` | 每一輪使用的提示 | (必要) |
| `--rounds` | 每個模型的輪數 | 3 |
| `--output` | Markdown 輸出檔案 | `benchmark_report.md` |
| `--json` | JSON 輸出檔案 | `benchmark_report.json` |
| `--fail-on-empty` | 所有基準測試皆失敗時傳回非零結束碼 | 關閉 |

環境變數 `BENCH_STREAM=1` 會加入首個 token 延遲測量。

### 注意事項
- 重複使用 `workshop_utils` 以確保模型初始化與快取行為一致。
- 若從不同的工作目錄執行，指令碼會嘗試使用替代路徑尋找 `workshop_utils`.
- 若要比較 GPU：先執行一次，透過 CLI 設定啟用加速，再重新執行並比較 JSON 差異。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->