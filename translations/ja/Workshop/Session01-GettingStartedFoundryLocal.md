# セッション 1: Foundry Local の概要

## 概要

Microsoft Foundry Local を使用して、初めての AI モデルをインストール、構成、実行する方法を学びます。この実践的なセッションでは、Phi-4、Qwen、DeepSeek などのモデルを使って初めてのチャットアプリケーションを構築するまで、ローカル推論の手順を順を追って紹介します。

**リリース状況:** Foundry Local は GA 製品ですが、現在の Python SDK
パッケージは PyPI で Alpha に分類されており、CLI は Preview です。このワークショップ
ではサンプルに現在の SDK パッケージを使用します。本番環境でこれらのインターフェイスを使用する前に、 [パッケージの状況](https://pypi.org/project/foundry-local-sdk/)
および [CLI のライフサイクル](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
を確認してください。

## 学習目標

このセッションを終えると、次のことができるようになります。

- <strong>インストールと構成</strong>: 適切なインストール確認を行い、Foundry Local をセットアップする
- **CLI 操作を習得する**: Foundry Local CLI を使用してモデルを管理、デプロイする
- <strong>初めてのモデルを実行する</strong>: ローカル AI モデルを正常にデプロイし、操作する
- <strong>チャットアプリを構築する</strong>: Foundry Local Python SDK を使用して基本的なチャットアプリケーションを作成する
- **ローカル AI を理解する**: ローカル推論とモデル管理の基礎を理解する

## 前提条件

### システム要件

- **Windows**: Windows 11 (22H2 以降) または **macOS**: macOS 11 以降 (限定的なサポート)
- **RAM**: 最低 8GB、16GB 以上を推奨
- <strong>ストレージ</strong>: モデル用に 10GB 以上の空き容量
- **Python**: 3.11 以降がインストール済みであること
- <strong>管理者アクセス</strong>: インストールには管理者権限が必要

### 開発環境

- Python 拡張機能を備えた Visual Studio Code (推奨)
- コマンドラインへのアクセス (Windows では PowerShell、macOS では Terminal)
- リポジトリのクローン用 Git (任意)

## ワークショップの流れ (30 分)

### ステップ 1: Foundry Local をインストールする (5 分)

#### Windows へのインストール

Windows パッケージマネージャーを使用して Foundry Local をインストールします。

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

別の方法: こちらから直接ダウンロード [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### macOS へのインストール (限定的なサポート)

> [!NOTE]
> macOS のサポートは現在プレビュー段階です。最新の提供状況は公式ドキュメントを確認してください。

利用可能な場合は、Homebrew を使用してインストールします。

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**macOS ユーザー向けの別の方法:**
- Windows 11 仮想マシンを使用する (Parallels/UTM) を使用して Windows の手順に従う
- 利用可能であればコンテナーで実行して構成する `FOUNDRY_LOCAL_ENDPOINT`

### ステップ 2: インストールを確認する (3 分)

インストール後、ターミナルを再起動し、Foundry Local が動作していることを確認します。

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

想定される出力には、バージョン情報と利用可能なコマンドが表示されます。

### ステップ 3: Python 環境をセットアップする (5 分)

このワークショップ専用の Python 環境を作成します。

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### ステップ 4: 初めてのモデルを実行する (7 分)

それでは、初めての AI モデルをローカルで実行しましょう!

#### まず Phi-4 Mini を試す (最初におすすめするモデル)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> このコマンドはモデルをダウンロードし、 (初回の実行時に) Foundry Local サービスを自動的に起動します。

#### 実行中の状態を確認する

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### 別のモデルを試す

phi-4-mini が動作したら、他のモデルも試してみましょう。

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### ステップ 5: 初めてのチャットアプリケーションを構築する (10 分)

それでは、起動したばかりのモデルを使用する Python アプリケーションを作成しましょう。

#### チャットスクリプトを作成する

次の名前で新しいファイルを作成します `my_first_chat.py` (または、用意されているサンプルを使用します):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> <strong>関連するサンプル</strong>: より高度な使い方については、以下を参照してください。
>
> - **Python サンプル**: `Workshop/samples/session01/chat_bootstrap.py` - ストリーミング応答とエラー処理を含む
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - 詳しい解説付きの対話型バージョン

#### チャットアプリケーションをテストする

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

別の方法: 用意されているサンプルをそのまま使用する

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

または、対話型ノートブックを確認する
ワークショップの/notebooks/session01_chat_bootstrap.ipynb を VS Code で開く

次の会話例を試してください。

- 「Microsoft Foundry Local とは何ですか？」
- 「AI モデルをローカルで実行するメリットを 3 つ挙げてください」
- 「エッジ AI について教えてください」

## 達成したこと

おめでとうございます! 次のことを完了しました。

1. ✅ **Foundry Local をインストールし、** 正常に動作することを確認しました
2. ✅ **初めての AI モデルを起動し、** (qwen3-0.6b を) ローカルで実行しました
3. ✅ **さまざまなモデルをテストし、** コマンドラインから操作しました
4. ✅ **チャットアプリケーションを構築し、** ローカル AI に接続しました
5. ✅ **クラウドに依存せずに、** ローカル AI 推論を体験しました

## 実行内容の理解

### ローカル AI 推論

- AI モデルはすべてコンピューター上で実行されます
- データがクラウドに送信されることはありません
- CPU または GPU を使ってローカルで応答が生成されます/GPU
- プライバシーとセキュリティが保たれます

### モデル管理

- `foundry run` モデルをダウンロードして起動します
- **Foundry Local SDK 2.5.0** マネージャー、任意の Web サービス、およびカタログモデルを初期化します
- モデルは今後の利用に備えてローカルにキャッシュされます
- 複数のモデルをダウンロードできますが、通常、一度に実行されるのは 1 つです
- サービスがモデルのライフサイクルを自動的に管理します

### SDK と CLI のアプローチ

- **CLI のアプローチ**: を使用した手動のモデル管理 `foundry run <model>`
- **SDK のアプローチ**: を初期化し、 `FoundryLocalManager` を使って `Configuration`からダウンロードして、/カタログモデルを読み込む
- <strong>推奨事項</strong>: アプリケーションには SDK、テストや探索には CLI を使用してください

## よく使うコマンドのリファレンス

### 基本的な CLI コマンド

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### おすすめのモデル

- **qwen3-0.6b**: CPU で動作する小型のスターターモデル
- **phi-4-mini**: より大きな汎用モデル
- **qwen2.5-0.5b**: 推論が最速で、メモリ使用量が最小限
- **gpt-oss-20b**: より高品質な応答を生成するが、より多くのリソースが必要
- **qwen2.5-coder-0.5b**: プログラミングやコード関連タスク向けに最適化

## トラブルシューティング

### 「Foundry コマンドが見つかりません」

**解決策:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### 「モデルの読み込みに失敗しました」

**解決策:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### 「localhost で接続が拒否されました」

**解決策:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## 次のステップ

### すぐに実行できること

1. <strong>さまざまなモデルやプロンプトを</strong> 試す
2. **チャットアプリケーションを変更して、** 異なるモデルを試す
3. <strong>独自のプロンプトを</strong> 作成して応答をテストする
4. **セッション 2: RAG アプリケーションの構築を** 学ぶ

### 高度な学習パス

1. **セッション 2**: RAG を使って AI ソリューションを構築する (検索拡張生成)
2. **セッション 3**: さまざまなオープンソースモデルを比較する
3. **セッション 4**: 最先端のモデルを活用する
4. **セッション 5**: マルチエージェント AI システムを構築する

## 環境変数 (任意)

より高度な使い方では、次の環境変数を設定できます。

| 変数 | 用途 | 例 |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | 使用するデフォルトモデル | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | エンドポイント URL を上書き | `http://localhost:<port>/v1` |

プロジェクトディレクトリに `.env` ファイルを作成します。
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

を `<port>` に置き換えます。ポートは `foundry server status`.

## その他のリソース

### ドキュメント

- [Foundry Local Python SDK リファレンス](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local インストールガイド](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [モデルカタログ](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### サンプルコード

- **Session01 Python サンプル**: `Workshop/samples/session01/chat_bootstrap.py` ストリーミング機能付きの完全なチャットアプリ
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` 対話型チュートリアル
- [Module08 Sample 01](../Module08/samples/01/README.md) - REST チャットのクイックスタート
- [Module08 Sample 02](../Module08/samples/02/README.md) - OpenAI SDK との統合
- [Module08 Sample 03](../Module08/samples/03/README.md) - モデルの検出とベンチマーク

### コミュニティ

- [Foundry Local GitHub ディスカッション](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI コミュニティ](https://techcommunity.microsoft.com/category/artificialintelligence)

---

<strong>セッションの所要時間</strong>: 実習 30 分 + 質疑応答 15 分
<strong>難易度</strong>: 初級
<strong>前提条件</strong>: Windows 11/macOS 11 以降、Python 3.11 以降、管理者アクセス

## ワークショップの例となるシナリオ

### 実際の状況

<strong>シナリオ</strong>: ある企業の IT チームは、機密性の高い従業員のフィードバックを外部サービスにデータを送信せずに処理するため、デバイス上での AI 推論を評価する必要があります。

<strong>目標</strong>: 完全なデータプライバシーを維持しながら、ローカル AI モデルが 1 秒未満の応答時間で質の高い回答を提供できることを実証します。

### テスト用プロンプト

セットアップの確認には、次のプロンプトを使用してください。

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### 成功基準

- ✅ すべてのプロンプトに 2 秒以内で応答がある
- ✅ データがローカルマシンの外に送信されない
- ✅ 応答が適切で役に立つ
- ✅ チャットアプリケーションがスムーズに動作する

この検証により、Foundry Local のセットアップがセッション 2～6 の応用ワークショップに向けて準備できていることを確認できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->