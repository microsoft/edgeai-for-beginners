# Windows 與 Mac 上的 Foundry Local

本指南會協助你在 Windows 和 Mac 上安裝、執行及整合 Microsoft Foundry Local。所有步驟和命令均已根據 Microsoft Learn 文件驗證。

- 開始使用： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- 架構： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- 命令列介面參考： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- 整合 SDK： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 編譯 HF 模型 (自帶模型): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI：本機與雲端： https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) 安裝 / 在 Windows 上升級

- 安裝：
```cmd
winget install Microsoft.FoundryLocal
```
- 升級：
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- 版本檢查：
```cmd
foundry --version
```
     
**安裝 / Mac**

**macOS**: 
開啟終端機並執行以下命令：
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) 命令列介面基礎 (三個類別)

- 模型：
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- 服務：
```cmd
foundry server --help
foundry server status
foundry status
```
- 快取：
```cmd
foundry cache --help
foundry cache list
```

注意事項：
- 此服務會提供與 OpenAI 相容的 REST API。端點連接埠會動態分配；請使用 `foundry server status` 以找出該端點。
- 使用 SDK 會更方便；在支援的情況下，SDK 會自動尋找端點。
- 在 Windows 版 Foundry Local v2.5.0 中，小型聊天別名 `qwen3-0.6b` 會解析為 `qwen3-0.6b-generic-cpu:4`。在命令列介面中使用該別名，並在與 OpenAI 相容的請求中使用解析後的變體 ID。目錄項目和可用變體取決於裝置、硬件及目錄是否可用；請在 `foundry model list` 目標機器上檢查。
- 請參閱 [Foundry Local v2.5.0 版本資訊](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK 快速入門指南](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)，以及 [最新 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) 尋找本機端點 (動態連接埠)

Foundry Local 每次啟動服務時都會分配一個動態連接埠：
```cmd
foundry server status
```
將回報的 `http://localhost:<PORT>` 作為你的 `base_url` 並配合與 OpenAI 相容的路徑使用 (例如， `/v1/chat/completions`).

## 4) 透過 OpenAI Python SDK 進行快速測試

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
參考資料：
- SDK 整合： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) 自帶模型 (使用 Olive 編譯)

如果你需要的模型不在目錄中，可以使用 Olive 將其編譯為 ONNX，以供 Foundry Local 使用。

概略流程 (步驟請參閱文件):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
文件：
- 自帶模型編譯： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) 疑難排解

- 檢查服務狀態和記錄：
```cmd
foundry server status
foundry status
```
- 清除或移動快取：
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- 更新至最新預覽版：
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) 相關的 Windows 開發者體驗

- Windows 本機與雲端 AI 選項，包括 Foundry Local 和 Windows ML：
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- 搭配 Foundry Local 使用的 VS Code AI Toolkit (使用 `foundry server status` 以取得聊天端點 URL):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[下一步：Windows 開發者](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->