# 工作坊指令碼

此目錄包含用於維持工作坊教材質素和一致性的自動化及支援指令碼。

## 內容

| 檔案 | 用途 |
|------|---------|
| `lint_markdown_cli.py` | 檢查 Markdown 程式碼圍欄，以阻止已棄用的 Foundry Local CLI 指令模式。 |
| `export_benchmark_markdown.py` | 執行多模型延遲基準測試，並輸出 Markdown 和 JSON 報告。 |

## 1. Markdown CLI 模式檢查工具

`lint_markdown_cli.py` 掃描所有非翻譯 `.md` 檔案，找出不允許的 Foundry Local CLI 模式 <strong>圍欄程式碼區塊內</strong> (``` ... ```)。說明文字仍可為歷史背景而提及已棄用的指令。

### 已棄用模式 (在程式碼圍欄內禁止)

此檢查工具會阻止已棄用的 CLI 模式。請改用較新的替代方案。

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
| 代碼 | 含義 |
|------|---------|
| 0 | 未偵測到違規項目 |
| 1 | 找到一個或多個已棄用模式 |

### 本機執行
在儲存庫根目錄執行 (建議):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux：
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### 提交前掛鈎 (可選)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
這會阻止提交引入已棄用的模式。

### CI 整合
GitHub Action 工作流程 (`.github/workflows/markdown-cli-lint.yml`) 會在每次推送和提取要求時執行檢查工具，以檢查 `main` 和 `Reactor` 分支。合併前必須修正失敗的工作。

### 新增已棄用模式
1. 開啟 `lint_markdown_cli.py`.
2. 新增一個元組 `(regex, suggestion)` 至 `DEPRECATED` 清單。使用原始字串，並在適當位置加入 `\b` 字詞邊界。
3. 在本機執行檢查工具，以確認能偵測到該模式。
4. 提交並推送；CI 會強制執行新規則。

新增範例：
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 容許說明性提及
由於只會對圍欄程式碼區塊執行檢查，因此你可以在敘述文字中安全地描述已棄用的指令。如果你 <em>必須</em> 在圍欄內展示它們以作對比，請加入一個圍欄區塊 <strong>而不使用</strong> 三個反引號 (例如，縮排或加上引號) 或改寫成偽代碼形式。

### 略過特定檔案 (進階)
如有需要，可在編寫期間將舊版範例放在儲存庫以外的獨立檔案中，或以不同副檔名重新命名。翻譯副本會自動略過 (包含以下內容的路徑 `translations`).

### 疑難排解
| 問題 | 原因 | 解決方法 |
|-------|-------|-----------|
| 檢查工具標示了你已更新的行 | 正規表示式範圍過廣 | 透過加入額外的字詞邊界收窄模式 (`\b`) 或錨點 |
| CI 失敗，但本機通過 | Python 版本不同，或有未提交的變更 | 在本機重新執行、確保工作目錄乾淨，並檢查工作流程使用的 Python 版本 (3.11) |
| 需要暫時繞過檢查 | 緊急修補 | 立即套用修正；可考慮使用臨時分支，並建立後續 PR (避免加入繞過開關) |

### 原因
讓文件與 <em>目前</em> 穩定的 CLI 功能保持一致，可避免工作坊運作受阻和學員混淆，並透過持續維護的 Python 指令碼集中進行效能測量，避免 CLI 子指令逐漸偏離。

---
作為工作坊質素工具鏈的一部分維護。如需改進 (例如自動修正建議或產生 HTML 報告)，請開啟 issue 或提交 PR。

## 2. 範例驗證指令碼

`validate_samples.py` 驗證所有 Python 範例檔案的語法、匯入項目及最佳實務合規情況。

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
- ✅ 已包含所需匯入項目
- ✅ 已實作錯誤處理 (詳細模式)
- ✅ 已使用類型提示 (詳細模式)
- ✅ 函式文件字串 (詳細模式)
- ✅ SDK 參考連結 (詳細模式)

### 環境變數
- `SKIP_IMPORT_CHECK=1` - 略過匯入驗證
- `SKIP_SYNTAX_CHECK=1` - 略過語法驗證

### 結束代碼
- `0` - 所有範例均通過驗證
- `1` - 一個或多個範例驗證失敗

## 3. 範例測試執行器

`test_samples.py` 對所有範例執行冒煙測試，以確認它們能正常執行而不會出錯。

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
- 模型已載入： `foundry run phi-4-mini`
- 依賴項目已安裝： `pip install -r requirements.txt`

### 測試項目
- ✅ 範例可執行而不會出現執行時錯誤
- ✅ 已產生所需輸出
- ✅ 失敗時會妥善處理錯誤
- ✅ 效能 (執行時間)

### 環境變數
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - 用於測試的模型
- `TEST_TIMEOUT=30` - 每個範例的逾時秒數

### 預期的失敗情況
若未安裝可選依賴項目，部分測試可能會失敗 (例如， `ragas`, `sentence-transformers`)。請使用以下指令安裝：
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 結束代碼
- `0` - 所有測試均通過
- `1` - 一個或多個測試失敗

## 4. 基準測試 Markdown 匯出工具

指令碼： `export_benchmark_markdown.py`

為一組模型產生可重現的效能表格。

### 用法
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 輸出內容
| 檔案 | 說明 |
|------|-------------|
| `benchmark_report.md` | Markdown 表格 (平均值、p95、tokens/秒；可選首個 token) |
| `benchmark_report.json` | 用於差異比較及記錄歷史的原始指標陣列 |

### 選項
| 旗標 | 說明 | 預設值 |
|------|-------------|---------|
| `--models` | 以逗號分隔的模型別名 | (必需) |
| `--prompt` | 每輪使用的提示 | (必需) |
| `--rounds` | 每個模型的輪數 | 3 |
| `--output` | Markdown 輸出檔案 | `benchmark_report.md` |
| `--json` | JSON 輸出檔案 | `benchmark_report.json` |
| `--fail-on-empty` | 所有基準測試均失敗時傳回非零結束代碼 | 關閉 |

環境變數 `BENCH_STREAM=1` 會加入首個 token 延遲測量。

### 備註
- 重用 `workshop_utils` 以確保模型啟動及快取方式一致。
- 若從其他工作目錄執行，指令碼會嘗試使用備用路徑來尋找 `workshop_utils`.
- 如要比較 GPU 效能：先執行一次，透過 CLI 設定啟用加速，再重新執行並比較 JSON 差異。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->