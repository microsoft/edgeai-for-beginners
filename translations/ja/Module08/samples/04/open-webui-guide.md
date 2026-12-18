# Open WebUI + Foundry Local 統合ガイド

このガイドでは、Open WebUIをMicrosoft Foundry Localに接続し、ローカルAIモデルを活用したChatGPTのようなプロフェッショナルなインターフェースを構築する方法を説明します。

## 概要

Open WebUIは、OpenAI互換APIに接続できる、モダンで使いやすいチャットインターフェースを提供します。Foundry Localに接続すると、次の機能を利用できます。

- **プロフェッショナルなUI**: モダンなデザインのChatGPT風インターフェース
- <strong>ローカルでのプライバシー保護</strong>: すべての処理がデバイス上で行われる
- <strong>モデルの切り替え</strong>: さまざまなローカルモデルを簡単に切り替え
- <strong>会話履歴</strong>: チャット履歴とコンテキストを保持
- <strong>ファイルのアップロード</strong>: 文書分析とファイル処理機能
- <strong>カスタムペルソナ</strong>: システムプロンプトと役割のカスタマイズ

## 前提条件

### 必要なソフトウェア

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### モデルの読み込み

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## クイックセットアップ (推奨)

### 手順1：DockerでOpen WebUIを実行する

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### 手順2：初期セットアップ

1. <strong>ブラウザーを開く</strong>: 次の場所に移動します `http://localhost:3000`
2. <strong>アカウントを作成する</strong>: 管理者ユーザーを設定します (最初のユーザーが管理者になります)
3. <strong>接続を確認する</strong>: モデルが自動的にドロップダウンに表示されるはずです

### 手順3：接続をテストする

1. ドロップダウンからモデルを選択します (例：「qwen3-0.6b」)
2. テストメッセージを入力します：「こんにちは! 自己紹介をしてください」
3. ローカルモデルからストリーミング応答が表示されるはずです

## 詳細設定

### 環境変数

| 変数 | 用途 | デフォルト | 例 |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Localのエンドポイント | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | APIキー (必須ですが、ローカルでは使用されません) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | セッション暗号化キー | 自動生成 | `your-secret-key` |
| `ENABLE_SIGNUP` | 新規ユーザー登録を許可する | `True` | `False` |

### 手動設定 (代替方法)

環境変数が機能しない場合は、手動で設定します。

1. <strong>設定を開く</strong>: 「設定」をクリックします (歯車アイコン)
2. **「接続」に移動します**: 設定 → 接続 → OpenAI
3. **APIの詳細を設定する**:
   - APIベースURL： `http://host.docker.internal:<port>/v1`
   - APIキー： `foundry-local-key` (任意の値で動作します)
4. <strong>保存してテストする</strong>: 「保存」をクリックし、モデルでテストします

### 永続データストレージ

会話と設定を永続化するには：

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## トラブルシューティング

### 接続の問題

<strong>問題</strong>: "接続が拒否されました」またはモデルが読み込まれない

<strong>解決策</strong>:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### モデルが表示されない

<strong>問題</strong>: Open WebUIのドロップダウンにモデルが表示されない

<strong>デバッグ手順</strong>:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

<strong>修正方法</strong>: モデルが正しく読み込まれていることを確認します。
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Dockerネットワークの問題

<strong>問題</strong>: `host.docker.internal` 名前を解決できない

**Windowsでの解決方法**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

<strong>代替方法</strong>: マシンのIPアドレスを確認します。
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### パフォーマンスの問題

<strong>応答が遅い</strong>:
1. モデルがGPUアクセラレーションを使用しているか確認します。 `foundry model ls`
2. 十分なシステムリソースがあることを確認する (RAM/GPUメモリ)
3. テストにはより小さなモデルの使用を検討してください

<strong>メモリの問題</strong>:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## 使用ガイド

### 基本的なチャット

1. <strong>モデルを選択する</strong>: ドロップダウンから選択します (Foundry Localのモデルが表示されます)
2. <strong>メッセージを入力する</strong>: 下部のテキスト入力欄を使います
3. <strong>送信する</strong>: Enterキーを押すか、「送信」ボタンをクリックします
4. <strong>応答を確認する</strong>: ストリーミング応答をリアルタイムで確認します

### 高度な機能

<strong>ファイルのアップロード</strong>:
1. クリップアイコンをクリックします
2. 文書をアップロードします (PDF、TXTなど)
3. 内容について質問します
4. モデルが文書を分析し、その内容に基づいて応答します

<strong>カスタムシステムプロンプト</strong>:
1. 設定 → パーソナライズ
2. カスタムシステムプロンプトを設定します
3. 一貫したAIの人格と/動作を作成します

<strong>会話の管理</strong>:
- <strong>新しいチャット</strong>: 「+」をクリックして新しい会話を開始します
- <strong>チャット履歴</strong>: サイドバーから以前の会話にアクセスします
- <strong>エクスポート</strong>: チャット履歴をテキスト形式でダウンロードします/JSON

<strong>モデルの比較</strong>:
1. 同じOpen WebUIを複数のブラウザータブで開きます
2. 各タブで異なるモデルを選択します
3. 同じプロンプトへの応答を比較します

### 統合パターン

<strong>開発ワークフロー</strong>:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## 本番環境へのデプロイ

### セキュアなセットアップ

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### マルチユーザーのセットアップ

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### 監視とログ記録

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## クリーンアップ

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## 次のステップ

### 機能強化のアイデア

1. <strong>カスタムモデル</strong>: 独自にファインチューニングしたモデルをFoundry Localに追加します
2. **API統合**: Open WebUIの関数を使って外部APIに接続します
3. <strong>文書処理</strong>: 高度なRAGパイプラインをセットアップします
4. <strong>マルチモーダル</strong>: 画像分析用のビジョンモデルを設定します

### スケーリングに関する考慮事項

- <strong>負荷分散</strong>: リバースプロキシの背後に複数のFoundry Localインスタンスを配置します
- <strong>モデルのルーティング</strong>: 用途に応じて異なるモデルを使用します
- <strong>リソース管理</strong>: 同時利用時のGPUメモリを最適化します
- <strong>バックアップ戦略</strong>: 会話データと設定を定期的にバックアップします

## 参考資料

- [Open WebUIのドキュメント](https://docs.openwebui.com/)
- [Open WebUIのGitHubリポジトリ](https://github.com/open-webui/open-webui)
- [Foundry Localのドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Dockerインストールガイド](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->