# 🎙️ AI Podcast Studio 工作坊

> 🌏 [中文版 (中文版)](translation/zh-cn/README.md)

![標誌](../../../translated_images/zh-TW/logo.8711e39dc8257d7b.webp)

## 你的任務

歡迎來到 **AI Podcast Studio**! 你即將推出自己的科技 Podcast，名稱是「Future Bytes」——不過有個轉折：你將打造一支由 AI 驅動的製作團隊，協助你完成節目。不必再花上無數時間研究、撰寫腳本和編輯音訊。你將透過編寫程式，化身擁有 AI 超能力的 Podcast 製作人。

## 故事背景

想像一下：你和朋友想製作一個介紹最酷科技趨勢的 Podcast，但大家都忙著上學、工作，或忙於生活。要是你能打造一支 AI 代理團隊，幫你處理繁重工作呢？一個代理負責研究主題，另一個撰寫引人入勝的腳本，第三個則將文字轉成自然的對話。聽起來像科幻小說嗎？讓我們把它變成現實。

## 你將學到什麼

完成這場工作坊後，你將學會如何：
- 🤖 部署自己的本機 AI 模型 (無 API 費用，也不依賴雲端!)
- 🔧 建立能真正協同合作的專用 AI 代理
- 🎬 打造從構想到音訊的完整 Podcast 製作流程

## 你的旅程：三幕劇

![劇情架構](../../../translated_images/zh-TW/arch.5965fe504e4a3a93.webp)

就像任何精彩故事一樣，我們的旅程分成三幕。每一幕都會逐步打造你的 AI Podcast Studio：

| 幕次 | 你的任務 | 內容概要 | 解鎖技能 |
|---------|-----------|--------------|----------------|
| <strong>第一幕</strong> | [認識你的 AI 助理](md/01.BuildAIAgentWithSLM.md) | 你將探索如何建立能聊天、搜尋網路，甚至解決問題的 AI 代理。把它們想成永不休息的研究實習生。 | 🎯 建立你的第一個代理<br>🛠️ 賦予它超能力 (工具!)<br>🧠 教它思考<br>🌐 連上網際網路 |
| <strong>第二幕</strong> | [組建你的製作團隊](md/02.AIAgentOrchestrationAndWorkflows.md) | 精彩的部分現在才要開始! 你將協調多個 AI 代理，讓它們像真正的 Podcast 團隊一樣合作。一個負責研究，一個負責撰寫，由你核准——團隊合作，夢想成真。 | 🎭 協調多個代理<br>🔄 建立核准工作流程<br>🖥️ 使用 DevUI 介面進行測試<br>✋ 讓人類掌握主導權 |
| <strong>第三幕</strong> | [讓你的 Podcast 化為現實](md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md) | 精彩大結局! 將文字腳本轉成實際的 Podcast 音訊，搭配逼真的聲音與自然對話。你的「Future Bytes」Podcast 已準備好發布! | 🎤 文字轉語音魔法<br>👥 多位講者的聲音<br>⏱️ 長篇音訊<br>🚀 全面自動化 |

每一幕都會解鎖新能力。如果你夠大膽，也可以跳著進行，不過我們建議依照故事順序體驗!

## 環境需求

本工作坊支援多種硬體環境：
- **CPU**: 適合測試與小規模使用
- **GPU**: 建議用於正式環境，可大幅提升推論速度
- **NPU**: 支援新一代神經處理器加速

## 你需要準備什麼

### 軟體檢查清單 ✅
- **Python 3.11+** (你的程式語言)
- **Ollama** (在你的電腦上執行 AI 模型)
- **VS Code** (你的程式碼編輯器)
- **Python 擴充功能** (讓 VS Code 更聰明)
- **Git** (用來下載程式碼)

### 硬體檢查 💻
- **我的電腦能執行嗎?**: 8GB RAM、10GB 可用空間 (可以執行，但可能會比較慢)
- <strong>理想的配置</strong>: 16GB 以上 RAM、效能不錯的 GPU (執行起來很順暢!)
- **有 NPU 嗎?**: 那就更好了! 解鎖新一代效能 🚀

## 設定你的工作室 🎬

### 步驟 1：啟用 Python

請確認你安裝的是 Python 3.11 或更新版本：

```bash
python --version
# Should show Python 3.11.x or higher
```

還沒有 Python？請至 [python.org](https://python.org) 下載——完全免費!

### 步驟 2：取得 Ollama (你的 AI 模型執行工具)

前往 [ollama.ai](https://ollama.ai) 並下載適用於你作業系統的 Ollama。可以把它想成是在本機執行 AI 模型的引擎。

檢查是否已準備就緒：

```bash
ollama --version
```

### 步驟 3：下載你的 AI 大腦 🧠

現在來下載 Qwen-3-8B 模型 (就像聘請你的第一位 AI 助理):

```bash
ollama pull qwen3:8b
```

*這可能需要幾分鐘。正好可以休息一下，喝杯咖啡! ☕*

### 步驟 4：設定 VS Code

下載 [Visual Studio Code](https://code.visualstudio.com/) 如果你還沒有的話。它是市面上最棒的程式碼編輯器 (不服來辯 😄).

### 步驟 5：Python 擴充功能

在 VS Code 中：
1. 按下 `Ctrl+Shift+X` (或 `Cmd+Shift+X` 在 Mac 上按)
2. 搜尋「Python」
3. 安裝 Microsoft 官方的 Python 擴充功能

### 步驟 6：大功告成! 🎉

真的，你已經準備好大展身手了。讓我們來施展 AI 魔法吧!

### 步驟 7：安裝 Microsoft Agent Framework 和相關套件 📦

安裝本工作坊所需的所有相依套件：

```bash
python -m pip install -r WorkshopForAgentic/code/Installations/requirements.txt
```

*這會安裝 Microsoft Agent Framework 和所有必要套件。去泡杯咖啡吧——第一次設定可能需要幾分鐘! ☕*

請在儲存庫根目錄執行這個指令。requirements 檔案已固定相容的 Agent Framework
和 Ollama Python 版本；DevUI 與 Ollama 整合套件則是預覽版套件。
複製 `WorkshopForAgentic/code/.env.example` 到 `WorkshopForAgentic/code/.env`
並將 `OLLAMA_CHAT_MODEL_ID` 設為 `qwen3:8b`，該模型列於
[Ollama 模型庫](https://ollama.com/library/qwen3)。搜尋範例
也需要在 `OLLAMA_API_KEY`設定 Ollama API 金鑰：網路搜尋是託管式
服務，會將搜尋查詢傳送至 Ollama，即使聊天是在本機執行。
請勿提交你的金鑰。執行範例前，請先啟動 Ollama 伺服器。

## 工作坊說明

工作坊期間將逐步說明詳細的專案結構、設定步驟及執行方式。

## 疑難排解 (遇到問題時) 🔧

### 「唉，模型下載怎麼這麼久!"
<strong>解決方法</strong>: 使用 VPN，或為 Ollama 設定鏡像來源。有時候網路就是會跟我們作對。

### 「我的電腦快不行了! 記憶體不足!"
<strong>解決方法</strong>: 改用較小的模型，或調整 `num_ctx` 設定以減少記憶體用量。想像成讓 AI 開始節食。

### 「我可以用 GPU 讓它跑快一點嗎？」
<strong>解決方法</strong>: Ollama 會自動偵測 GPU! 只要確認 GPU 驅動程式是最新版本即可。免費提升速度! 🏎️

## 更多資源 (想深入了解的話) 📚

- [Ollama 文件](https://github.com/ollama/ollama) — 深入了解本機 AI 模型
- [Microsoft Agent Framework](https://microsoft.github.io/autogen/) — 深入了解如何打造代理團隊
- [Qwen 模型資訊](https://qwenlm.github.io/) — 認識 AI 助理的大腦

## 授權條款

MIT 授權條款 — 打造酷炫的作品、分享出去，讓世界變得更美好! 🌍

## 想參與貢獻嗎？

發現錯誤？有新點子？提出 Issue 或 PR 吧! 我們熱愛社群交流的氛圍。✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->