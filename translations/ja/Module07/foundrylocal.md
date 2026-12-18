# Windows と Mac 向け Foundry Local

このガイドでは、Windows と Mac に Microsoft Foundry Local をインストールして実行し、統合する方法を説明します。すべての手順とコマンドは、Microsoft Learn のドキュメントに照らして検証済みです。

- はじめに: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- アーキテクチャ: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI リファレンス: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDK の統合: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF モデルをコンパイル (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: ローカルとクラウド: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) インストール / Windows でのアップグレード

- インストール:
```cmd
winget install Microsoft.FoundryLocal
```
- アップグレード:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- バージョン確認:
```cmd
foundry --version
```
     
**インストール / Mac**

**macOS**: 
ターミナルを開き、次のコマンドを実行します:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI の基本 (3 つのカテゴリ)

- モデル:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- サービス:
```cmd
foundry server --help
foundry server status
foundry status
```
- キャッシュ:
```cmd
foundry cache --help
foundry cache list
```

注意:
- サービスは OpenAI 互換の REST API を公開します。エンドポイントのポートは動的に割り当てられます。ポートを確認するには `foundry server status` を使用します。
- SDK を使うと便利です。対応している場合、SDK がエンドポイントを自動的に検出します。
- Windows 版 Foundry Local v2.5.0 では、small-chat エイリアス `qwen3-0.6b` は次のものに解決されます `qwen3-0.6b-generic-cpu:4`。CLI ではエイリアスを使用し、OpenAI 互換リクエストでは解決されたバリアント ID を使用します。カタログ項目と使用可能なバリアントは、デバイス、ハードウェア、カタログの提供状況によって異なります。対象のマシン上で `foundry model list` を確認してください。
- 次を参照してください: [Foundry Local v2.5.0 リリースノート](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [v2.5.0 SDK クイックスタート](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)、および [最新の SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) ローカルエンドポイントを確認する (動的ポート)

Foundry Local は、サービスを起動するたびに動的なポートを割り当てます:
```cmd
foundry server status
```
報告された `http://localhost:<PORT>` を `base_url` として、OpenAI 互換パスと組み合わせて使用します（ (例: `/v1/chat/completions`).

## 4) OpenAI Python SDK による簡易テスト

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
参考資料:
- SDK の統合: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) 独自のモデルを使用する (Olive でコンパイル)

カタログにないモデルが必要な場合は、Olive を使用して Foundry Local 向けに ONNX にコンパイルします。

大まかな手順 (手順についてはドキュメントを参照):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
ドキュメント:
- BYOM のコンパイル: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) トラブルシューティング

- サービスの状態とログを確認:
```cmd
foundry server status
foundry status
```
- キャッシュをクリアまたは移動:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- 最新のプレビューに更新:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) 関連する Windows Developer Experience

- Foundry Local や Windows ML など、Windows でのローカル AI とクラウド AI の選択肢:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Foundry Local と VS Code AI Toolkit (を使用して `foundry server status` チャットエンドポイント URL を取得します):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[次の Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->