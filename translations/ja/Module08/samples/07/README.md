# Foundry LocalをAPIとして使用するサンプル

このサンプルでは、Foundry Local v2 Python SDKを使用してカタログモデルを読み込み、オプションのHTTPサービスを起動した後、HTTPを直接統合するパターンを紹介します。

## 概要

Microsoftの公式Foundry Localパターンに基づき、このサンプルでは次の機能を提供します。
- FoundryLocalManagerとのREST API直接連携
- カスタムHTTPクライアントの実装
- モデル管理とヘルスモニタリング
- ストリーミングおよび非ストリーミング応答の処理
- 本番環境に対応したエラー処理と再試行ロジック

## 前提条件

1. **Foundry Localのインストール**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Pythonの依存関係**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   共有Module08のrequirementsを使用し、Python 3.11～3.13を使用してください。

## アーキテクチャ

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 主な機能

### 1. **HTTPとの直接連携**
- SDK依存なしの純粋なREST API呼び出し
- カスタム認証とヘッダー
- リクエストの/レスポンス処理を完全に制御

### 2. <strong>モデル管理</strong>
- モデルの動的な読み込みとアンロード
- ヘルスモニタリングとステータス確認
- パフォーマンス指標の収集

### 3. <strong>本番環境向けパターン</strong>
- 指数バックオフを用いた再試行メカニズム
- フォールトトレランスのためのサーキットブレーカー
- 包括的なログ記録とモニタリング

### 4. <strong>柔軟な応答処理</strong>
- リアルタイムアプリケーション向けのストリーミング応答
- 高スループットのシナリオ向けバッチ処理
- カスタム応答の解析と検証

## 使用例

### 基本的なAPI連携
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### ストリーミング連携
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### ヘルスモニタリング
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## ファイル構成

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Microsoft Foundry Localとの連携

このサンプルは、Foundry Local v2.5.0 Python SDKのパターンに従っています。

1. **SDKとの連携**: 初期化し `Configuration` を使用する `FoundryLocalManager` シングルトン
2. **RESTエンドポイント**: への直接呼び出し `/v1/chat/completions` やその他のエンドポイント
3. <strong>認証</strong>: ローカルサービスのAPIキー値を使用 `none`
4. <strong>モデル管理</strong>: モデルハンドルを介したカタログ検索、ダウンロード、読み込み、アンロード
5. <strong>エラー処理</strong>: Microsoftが推奨するエラーコードと応答

## はじめに

1. <strong>依存関係をインストールする</strong>
   ```bash
   pip install -r requirements.txt
   ```

2. <strong>基本的な例を実行する</strong>
   ```bash
   python examples/basic_usage.py
   ```

3. <strong>ストリーミングを試す</strong>
   ```bash
   python examples/streaming.py
   ```

4. <strong>本番環境をセットアップする</strong>
   ```bash
   python examples/production.py
   ```

## 設定

カスタマイズ用の環境変数：
- `FOUNDRY_MODEL`：使用するデフォルトのモデル (デフォルト値："qwen3-0.6b")
- `FOUNDRY_TIMEOUT`：リクエストのタイムアウト（秒） (デフォルト値：30)
- `FOUNDRY_RETRIES`：再試行回数 (デフォルト値：3)
- `FOUNDRY_LOG_LEVEL`：ログレベル (デフォルト値："INFO")

## ベストプラクティス

1. <strong>接続管理</strong>: パフォーマンス向上のため、HTTP接続を再利用する
2. <strong>エラー処理</strong>: 指数バックオフを用いた適切な再試行ロジックを実装する
3. <strong>リソースモニタリング</strong>: モデルのメモリ使用量とパフォーマンスを追跡する
4. <strong>セキュリティ</strong>: ローカルサービスでも適切な認証を使用する
5. <strong>テスト</strong>: 単体テストと統合テストの両方を含める

## トラブルシューティング

### よくある問題

<strong>サービスが応答しない</strong>
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

<strong>モデルの読み込みに関する問題</strong>
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

<strong>接続エラー</strong>
- 選択したモデルエイリアスがSDKカタログに存在することを確認する
- ファイアウォールの設定を確認する
- 適切な認証ヘッダーが設定されていることを確認する

## パフォーマンスの最適化

1. <strong>コネクションプーリング</strong>: 複数のリクエストにはセッションオブジェクトを使用する
2. <strong>非同期操作</strong>: 並行リクエストにはasyncioを活用する
3. <strong>キャッシュ</strong>: 適切な場合はモデルの応答をキャッシュする
4. <strong>モニタリング</strong>: 応答時間を追跡し、タイムアウトを調整する

## 学習内容

このサンプルを完了すると、次の内容を理解できます。
- Foundry LocalとのREST API直接連携
- カスタムHTTPクライアントの実装パターン
- 本番環境に対応したエラー処理とモニタリング
- Microsoft Foundry Localサービスのアーキテクチャ
- ローカルAIサービスのパフォーマンス最適化手法

## 次のステップ

- サンプル08：Windows 11チャットアプリケーションを確認する
- サンプル09：マルチエージェントオーケストレーションを試す
- サンプル10：Foundry Localをツールとして統合する方法を学ぶ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->