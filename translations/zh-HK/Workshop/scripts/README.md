# 工作坊指令碼

此目錄包含用於維護工作坊教材質素和一致性的自動化及支援指令碼。

## 目錄

| 檔案 | 用途 |
|------|---------|
| `lint_markdown_cli.py` | 檢查 Markdown 程式碼圍欄，禁止使用已棄用的 Foundry Local CLI 指令模式。 |
| `export_benchmark_markdown.py` | 執行多模型延遲基準測試，並輸出 Markdown 和 JSON 報告。 |

## 1. Markdown CLI 模式檢查器

`lint_markdown_cli.py` 會掃描所有非翻譯 `.md` 檔案，查找不允許使用的 Foundry Local CLI 模式 **（只限圍欄程式碼區塊）** (``` ... ```)。說明文字仍可為歷史背景提及已棄用的指令。

### 已棄用模式 (在程式碼圍欄內禁止使用)

檢查器會禁止使用已棄用的 CLI 模式。請改用現代替代方案。

### 必須替換的項目
| 已棄用 | 改用 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | 基準測試指令碼及系統工具 (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### 結束代碼
| 代碼 | 意思 |
|------|---------|
| 0 | 未偵測到違規項目 |
| 1 | 發現一項或多項已棄用模式 |

### 在本機執行
在儲存庫根目錄執行 (建議):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux：
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### 提交前掛鉤 (可選)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
這會阻止提交引入已棄用的模式。

### CI 整合
GitHub Action 工作流程 (`.github/workflows/markdown-cli-lint.yml`) 會在每次推送及提交提取要求時，對以下分支執行檢查器： `main` 和 `Reactor` 合併前必須修正失敗的工作。

### 新增已棄用模式
1. 開啟 `lint_markdown_cli.py`.
2. 新增一個元組 `(regex, suggestion)` 至 `DEPRECATED` 清單。使用原始字串，並在適當位置加入 `\b` 字詞邊界。
3. 在本機執行檢查器以確認能否偵測到。
4. 提交並推送；CI 會強制執行新規則。

新增範例：
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 允許在說明中提及
由於只會檢查圍欄程式碼區塊，因此你可以在敘述文字中安全地描述已棄用的指令。如果你 <em>必須</em> 在圍欄內展示指令作對比，請使用一個不含 <strong>的圍欄區塊</strong> 三個反引號 (例如使用縮排或引述) 或改寫為偽代碼形式。

### 略過特定檔案 (進階)
如有需要，可在草擬期間將舊版範例放在儲存庫以外的獨立檔案中，或改用不同副檔名。翻譯副本會自動略過 (包含以下內容的路徑 `translations`).

### 疑難排解
| 問題 | 原因 | 解決方法 |
|-------|-------|-----------|
| 檢查器標示了你已更新的行 | 正規表示式範圍過廣 | 在模式中加入更多字詞邊界以縮窄範圍 (`\b`) 或加入錨點 |
| CI 失敗，但本機通過 | Python 版本不同，或有未提交的變更 | 在本機重新執行，確保工作目錄乾淨，並檢查工作流程使用的 Python 版本 (3.11) |
| 需要暫時略過檢查 | 緊急修補 | 立即套用修正；考慮使用臨時分支，並提交後續 PR (避免新增略過檢查的開關) |

### 原因
讓文件與 <em>目前</em> 穩定的 CLI 功能保持一致，可減少工作坊遇到的問題及學員的困惑，並透過維護中的 Python 指令碼集中進行效能測量，避免 CLI 子指令日漸分歧。

---
作為工作坊質素工具鏈的一部分進行維護。如需改進 (例如自動修正建議或產生 HTML 報告)，請提出 issue 或提交 PR。

## 2. 範例驗證指令碼

`validate_samples.py` 驗證所有 Python 範例檔案的語法、匯入項目及最佳實踐合規情況。

### 用法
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
- ✅ Python 語法有效
- ✅ 已包含必要的匯入項目
- ✅ 已實作錯誤處理 (詳細模式)
- ✅ 已使用型別提示 (詳細模式)
- ✅ 函式文件字串 (詳細模式)
- ✅ SDK 參考連結 (詳細模式)

### 環境變數
- `SKIP_IMPORT_CHECK=1` - 略過匯入驗證
- `SKIP_SYNTAX_CHECK=1` - 略過語法驗證

### 結束代碼
- `0` - 所有範例均通過驗證
- `1` - 一個或多個範例驗證失敗

## 3. 範例測試執行器

`test_samples.py` 對所有範例執行冒煙測試，以確認它們能否無錯誤地執行。

### 用法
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

### 先決條件
- Foundry Local 服務正在執行： `foundry server start`
- 已載入模型： `foundry run phi-4-mini`
- 已安裝相依項目： `pip install -r requirements.txt`

### 測試項目
- ✅ 範例可執行，且不會出現執行階段錯誤
- ✅ 已產生必要輸出
- ✅ 失敗時會妥善處理錯誤
- ✅ 效能 (執行時間)

### 環境變數
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - 用於測試的模型
- `TEST_TIMEOUT=30` - 每個範例的逾時秒數

### 預期中的失敗
若未安裝可選的相依項目，部分測試可能會失敗 (例如： `ragas`, `sentence-transformers`)。請使用以下指令安裝：
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 結束代碼
- `0` - 所有測試均通過
- `1` - 一個或多個測試失敗

## 4. 基準測試 Markdown 匯出器

指令碼： `export_benchmark_markdown.py`

為一組模型產生可重複的效能表格。

### 用法
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 輸出
| 檔案 | 描述 |
|------|-------------|
| `benchmark_report.md` | Markdown 表格 (平均值、p95、tokens/秒，可選擇加入首個 token 的延遲) |
| `benchmark_report.json` | 用於比較差異及追蹤歷史的原始指標陣列 |

### 選項
| 旗標 | 描述 | 預設值 |
|------|-------------|---------|
| `--models` | 以逗號分隔的模型別名 | (必須提供) |
| `--prompt` | 每輪使用的提示詞 | (必須提供) |
| `--rounds` | 每個模型的執行輪數 | 3 |
| `--output` | Markdown 輸出檔案 | `benchmark_report.md` |
| `--json` | JSON 輸出檔案 | `benchmark_report.json` |
| `--fail-on-empty` | 所有基準測試均失敗時以非零狀態結束 | 關閉 |

環境變數 `BENCH_STREAM=1` 會加入首個 token 的延遲測量。

### 備註
- 沿用 `workshop_utils` 以一致方式載入模型及快取。
- 若從不同的工作目錄執行，指令碼會嘗試使用備用路徑尋找 `workshop_utils`.
- 比較 GPU 效能：先執行一次，透過 CLI 設定啟用加速，再重新執行並比較 JSON 差異。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->