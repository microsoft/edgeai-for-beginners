# Podcast 應用程式

一個使用 AI 代理生成播客腳本的控制台應用程式。

## 使用方法

```bash
python podcast_app.py
```

## 工作流程

1. <strong>歡迎</strong> - 應用程式向用戶問候
2. <strong>輸入主題</strong> - 用戶提供播客主題
3. <strong>搜尋代理程式</strong> - 搜尋相關資料
4. <strong>產生腳本代理程式</strong> - 撰寫播客腳本
5. <strong>審閱</strong> - 用戶審閱並批准/拒絕腳本
6. <strong>儲存</strong> - 已批准的腳本會儲存至 `podcast.txt`

## 需求

- Python 3.11+，以及套件清單載於 `code/Installations/requirements.txt`
- 工作坊 README 中所述的 Ollama 模型及環境設定

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->