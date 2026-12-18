# サンプル 01: OpenAI SDK を使ったクイックチャット

Microsoft Foundry Local を使用したローカル AI 推論で OpenAI SDK を使う方法を示す、シンプルなチャットの例です。

## 概要

このサンプルでは、次の方法を紹介します。
- Foundry Local で OpenAI Python SDK を使用する
- Azure OpenAI とローカルの Foundry 構成の両方に対応する
- 適切なエラー処理とフォールバック戦略を実装する
- サービス管理に FoundryLocalManager を使用する

## 前提条件

- **Foundry Local**: インストール済みで、PATH から利用できること
- **Python**: 3.11–3.13 (共有の Module08 requirements)
- <strong>モデル</strong>: Foundry Local で利用可能なモデルのエイリアス (デフォルト: `qwen3-0.6b`)

## インストール

1. **Python 環境をセットアップする:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **依存関係をインストールする:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **モデルを選択する (任意):** 設定する `MODEL` Foundry Local カタログのエイリアスに設定します。SDK がそのモデルをダウンロードして読み込みます。

## 使い方

### Foundry Local (デフォルト)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

クラウド経路では、一般提供されている Microsoft Foundry Models v1 API を使用します。
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`日付付きの API バージョン設定は不要です。

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## コードの機能

### FoundryLocalManager との連携

このサンプルでは、適切なサービス管理のために公式の Foundry Local SDK を使用します。

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### エラー処理

このサンプルは、モデルの読み込みエラーとリクエストエラーを報告します。エンドポイントとキーを設定すれば、Azure OpenAI も引き続き利用できます。

## 環境変数

| 変数 | 説明 | デフォルト | 必須 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local のエイリアスまたは Azure のデプロイ名 | `qwen3-0.6b` | いいえ |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI リソースのエンドポイント。 `/openai/v1/` | - | Azure の場合 |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API キー | - | Azure の場合 |

## トラブルシューティング

### よくある問題

1. **SDK のインポートエラー:** 固定バージョンの Module08 requirements をインストールしてください。

2. **接続が拒否される:**
   - 選択したカタログのエイリアスが利用可能で、ローカルランタイムがインストールされていることを確認してください。

3. **モデルが見つからない:**
   - 利用可能なモデルを一覧表示します: `foundry model ls`
   - 次のコマンドでエイリアスを確認し、 `manager.catalog.list_models()` ダウンロードを再試行してください。

### 検証

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## 参考資料

- [Foundry Local のドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local GitHub](https://github.com/microsoft/Foundry-Local)
- [OpenAI 互換 API リファレンス](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->