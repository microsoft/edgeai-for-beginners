# サンプル 02: OpenAI SDK の統合

OpenAI Python SDK との高度な統合を示します。Microsoft Foundry Local と Azure OpenAI の両方に対応し、ストリーミング応答と適切なエラー処理を備えています。

## 概要

このサンプルでは、次の内容を紹介します。
- Foundry Local と Azure OpenAI をシームレスに切り替え
- ユーザー体験を向上させるストリーミングチャット補完
- FoundryLocalManager SDK の適切な使用
- 堅牢なエラー処理とフォールバック機構
- 本番環境に対応したコードパターン

Azure クラウドのパスでは、GA 版の Microsoft Foundry Models v1 API を使用します。
リソースのエンドポイントはパスなしで設定します。サンプルが末尾に追加します `/openai/v1/` また、
は必要ありません。 `api-version` 設定。

## 前提条件

- **Foundry Local**: インストール済み (SDK が選択したモデルを読み込み、オプションの HTTP サービスを起動できること)
- **Python**: 共有の Module08 要件と OpenAI SDK を使用した 3.11～3.13
- **Azure OpenAI**: 有効なエンドポイントと API キー (クラウド推論用)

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

3. **ローカルモデルを選択する (任意):** 設定 `MODEL` をカタログのエイリアスにします。デフォルトは `qwen3-0.6b`.

ストリーミングの例では、モデルが表示可能なテキストを返さない場合や、
出力上限に達した場合に警告します。HTTP 成功応答でも、回答が完成しているとは限りません。
デフォルトの Foundry Local Qwen3 モデルでは、クイックスタートにドキュメント記載の
`/no_think` 切り替えを追加し、短いデモで表示可能なテキストを出力できるよう、出力トークン数を少なくとも 512 に設定します
。他のプロバイダーとモデルエイリアスでは、既存の設定がそのまま使用されます。

## 使用シナリオ

### Foundry Local (デフォルト)

**オプション 1: FoundryLocalManager を使用する (推奨)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## コードのアーキテクチャ

### クライアントファクトリーパターン

このサンプルでは、ファクトリーパターンを使用して適切なクライアントを作成します。

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### ストリーミング応答

このサンプルでは、リアルタイムの応答生成にストリーミングを使用します。

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 環境変数

### Foundry Local の構成

| 変数 | 説明 | デフォルト | 必須 |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local のエイリアスまたは Azure のデプロイ名 | `qwen3-0.6b` | いいえ |

### Azure OpenAI の構成

| 変数 | 説明 | デフォルト | 必須 |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI リソースのエンドポイント | - | はい |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API キー | - | はい |
| `MODEL` | Azure のデプロイ名 | `your-deployment-name` | はい |

## 高度な機能

### サービスの自動検出

このサンプルでは、環境変数に基づいて適切なサービスを自動的に検出します。

1. **Azure モード**: 次の場合 `AZURE_OPENAI_ENDPOINT` および `AZURE_OPENAI_API_KEY` が設定されています
2. **Foundry Local**: Azure の認証情報が設定されていない場合にデフォルトで使用されます

### エラー処理

- トラブルシューティングに役立つ明確なエラーメッセージ
- トラブルシューティングに役立つ明確なエラーメッセージ
- ネットワークの問題に対する適切な例外処理
- 必須環境変数の検証

## パフォーマンスに関する考慮事項

### ローカルとクラウドのトレードオフ

**Foundry Local の利点:**
- ✅ API 利用料金がかからない
- ✅ データのプライバシー (データがデバイスの外部に送信されない)
- ✅ 対応モデルでは低レイテンシー
- ✅ オフラインで動作

**Azure OpenAI の利点:**
- ✅ 最新の大規模モデルを利用可能
- ✅ より高いスループット
- ✅ ローカルの計算リソースが不要
- ✅ エンタープライズグレードの SLA

## トラブルシューティング

### よくある問題

1. **SDK のインポートエラー:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure の認証エラー:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **モデルを利用できない:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### ヘルスチェック

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## 次のステップ

- **サンプル 03**: モデルの検出とベンチマーク
- **サンプル 04**: Chainlit RAG アプリケーションの構築
- **サンプル 05**: マルチエージェントのオーケストレーション
- **サンプル 06**: ツールとしてのモデルによるルーティング

## 参考資料

- [Azure OpenAI のドキュメント](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Foundry Models v1 API のライフサイクル](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK リファレンス](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK のドキュメント](https://github.com/openai/openai-python)
- [ストリーミング補完ガイド](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->