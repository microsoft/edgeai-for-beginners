# サンプル 04: Chainlit を使用した本番環境向けチャットアプリケーション

Microsoft Foundry Local を使用して、本番環境に対応したチャットアプリケーションを構築する複数の方法を紹介する包括的なサンプルです。最新の Web インターフェイス、ストリーミング応答、最先端のブラウザー技術を取り上げます。

## 内容

- **🚀 Chainlit チャットアプリ** (`app.py`)：ストリーミングに対応した本番環境向けチャットアプリケーション
- **🌐 WebGPU デモ** (`webgpu-demo/`)：ハードウェアアクセラレーションを使用したブラウザー内 AI 推論
- **🎨 Open WebUI との統合** (`open-webui-guide.md`)：ChatGPT のようなプロフェッショナルなインターフェイス
- **📚 学習用ノートブック** (`chainlit_app.ipynb`)：インタラクティブな学習教材

## クイックスタート

### 1. Chainlit チャットアプリケーション

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

次の場所で開きます： `http://localhost:8080`

### 2. WebGPU ブラウザーデモ

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

次の場所で開きます： `http://localhost:5173`

### 3. Open WebUI のセットアップ

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

次の場所で開きます： `http://localhost:3000`

## アーキテクチャパターン

### ローカルとクラウドの選択基準

| シナリオ | 推奨事項 | 理由 |
|----------|----------------|--------|
| <strong>プライバシーに配慮が必要なデータ</strong> | 🏠 ローカル (Foundry) | データがデバイスの外に出ない |
| <strong>複雑な推論</strong> | ☁️ クラウド (Azure OpenAI) | より大規模なモデルを利用可能 |
| <strong>リアルタイムチャット</strong> | 🏠 ローカル (Foundry) | レイテンシが低く、応答が速い |
| <strong>ドキュメント分析</strong> | 🔄 ハイブリッド | 抽出はローカル、分析はクラウドで実行 |
| <strong>コード生成</strong> | 🏠 ローカル (Foundry) | プライバシーと特化型モデル |
| <strong>調査タスク</strong> | ☁️ クラウド (Azure OpenAI) | 幅広い知識ベースが必要 |

### テクノロジーの比較

| テクノロジー | ユースケース | メリット | デメリット |
|------------|----------|------|------|
| **Chainlit** | Python 開発者、迅速なプロトタイピング | 簡単なセットアップ、ストリーミングに対応 | Python のみ |
| **WebGPU** | プライバシーを最大限に確保、オフラインでの利用 | ブラウザー内で動作し、サーバー不要 | モデルサイズに制限あり |
| **Open WebUI** | 本番環境へのデプロイ、チーム利用 | プロフェッショナルな UI、ユーザー管理 | Docker が必要 |

## 前提条件

- **Foundry Local**: インストール済みで、実行中であること ([ダウンロード](https://aka.ms/foundry-local-installer))
- **Python**: 仮想環境を使用した 3.11～3.13
- **Chainlit**: 2.12.0、次の場所からインストール `Module08/requirements.txt`
- <strong>モデル</strong>: 次のような互換性のあるローカルモデル `qwen3-0.6b`
- <strong>ブラウザー</strong>: Chrome/デモには WebGPU に対応した Edge
- **Docker**: Open WebUI 用 (任意)

## インストールとセットアップ

### 1. Python 環境のセットアップ

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local のセットアップ

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## サンプルアプリケーション

### Chainlit チャットアプリケーション

**機能:**
- 🚀 <strong>リアルタイムストリーミング</strong>: 生成されたトークンがすぐに表示される
- 🛡️ <strong>堅牢なエラー処理</strong>: 適切な縮退動作と復旧
- 🎨 **モダンな UI**: プロフェッショナルなチャットインターフェイスをすぐに利用可能
- 🔧 <strong>柔軟な構成</strong>: 環境変数と自動検出
- 📱 <strong>レスポンシブデザイン</strong>: デスクトップとモバイルデバイスで動作

**クイックスタート:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### WebGPU ブラウザーデモ

**機能:**
- 🌐 **ブラウザー内蔵の AI**: サーバー不要で、すべてブラウザー内で動作
- ⚡ **WebGPU アクセラレーション**: 利用可能な場合はハードウェアアクセラレーションを使用
- 🔒 <strong>プライバシーを最大限に確保</strong>: データがデバイスの外に出ることはありません
- 🎯 <strong>インストール不要</strong>: 互換性のあるブラウザーで動作
- 🔄 <strong>適切なフォールバック</strong>: WebGPU が利用できない場合は CPU に切り替え

**実行:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI との統合

**機能:**
- 🎨 **ChatGPT のようなインターフェイス**: プロフェッショナルで使い慣れた UI
- 👥 <strong>複数ユーザーのサポート</strong>: ユーザーアカウントと会話履歴
- 📁 <strong>ファイル処理</strong>: ドキュメントをアップロードして分析
- 🔄 <strong>モデルの切り替え</strong>: 異なるモデル間を簡単に切り替え
- 🐳 **Docker によるデプロイ**: 本番環境に対応したコンテナー化セットアップ

**クイックセットアップ:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## 構成リファレンス

### 環境変数

| 変数 | 説明 | 既定値 | 例 |
|----------|-------------|---------|----------|
| `MODEL` | 使用するモデルのエイリアス | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local のエンドポイント | 自動検出 | `http://localhost:<port>` |
| `API_KEY` | API キー (ローカルでは任意) | `""` | `your-api-key` |

## トラブルシューティング

### よくある問題

**Chainlit アプリケーション:**

1. **サービスが利用できない:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **ポートの競合:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python 環境の問題:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU デモ:**

1. **WebGPU がサポートされていない:**
   - Chrome を更新/Edge 113 以降
   - WebGPU を有効化： `chrome://flags/#enable-unsafe-webgpu`
   - GPU の状態を確認： `chrome://gpu`
   - デモは自動的に CPU に切り替わります

2. **モデルの読み込みエラー:**
   - モデルをダウンロードするにはインターネット接続を確認してください
   - ブラウザーのコンソールで CORS エラーを確認してください
   - HTTP 経由で配信されていることを確認してください (file: ではなく//)

**Open WebUI:**

1. **接続が拒否された:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **モデルが表示されない:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### 検証チェックリスト

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## 高度な使い方

### パフォーマンスの最適化

**Chainlit:**
- ストリーミングを使用して体感パフォーマンスを向上
- 高い同時実行性に対応するため、コネクションプーリングを実装
- 繰り返しのクエリに備えてモデルの応答をキャッシュ
- 会話履歴が大きい場合はメモリ使用量を監視

**WebGPU:**
- プライバシーと速度を最大限に高めるために WebGPU を使用
- 小型モデル向けにモデル量子化を実装
- バックグラウンド処理に Web Workers を使用
- コンパイル済みモデルをブラウザーのストレージにキャッシュ

**Open WebUI:**
- 会話履歴には永続ボリュームを使用
- Docker コンテナーのリソース制限を設定
- ユーザーデータのバックアップ戦略を実装
- SSL 終端用のリバースプロキシを設定

### 統合パターン

**ハイブリッド（ローカル）/クラウド:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**マルチモーダルパイプライン:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## 本番環境へのデプロイ

### セキュリティに関する考慮事項

- **API キー**: 環境変数を使用し、ハードコードは絶対にしない
- <strong>ネットワーク</strong>: 本番環境では HTTPS を使用し、チームでのアクセスには VPN を検討
- <strong>アクセス制御</strong>: Open WebUI に認証を実装
- <strong>データプライバシー</strong>: ローカルに留まるデータとクラウドに送信されるデータを監査
- <strong>更新</strong>: Foundry Local とコンテナーを最新の状態に保つ

### 監視とメンテナンス

- <strong>ヘルスチェック</strong>: エンドポイントの監視を実装
- <strong>ログ記録</strong>: すべてのコンポーネントのログを一元管理
- <strong>メトリクス</strong>: 応答時間、エラー率、リソース使用量を追跡
- <strong>バックアップ</strong>: 会話データと構成を定期的にバックアップ

## 参考資料とリソース

### ドキュメント
- [Chainlit ドキュメント](https://docs.chainlit.io/) - フレームワークの包括的なガイド
- [Foundry Local ドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Microsoft 公式ドキュメント
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU との統合
- [Open WebUI ドキュメント](https://docs.openwebui.com/) - 高度な構成

### サンプルファイル
- [`app.py`](../../../../../Module08/samples/04/app.py) - 本番環境向け Chainlit アプリケーション
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - 学習用ノートブック
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - ブラウザー内 AI 推論
- [`open-webui-guide.md`](./open-webui-guide.md) - Open WebUI の完全なセットアップ

### 関連サンプル
- [セッション 4 のドキュメント](../../04.CuttingEdgeModels.md) - セッションの完全ガイド
- [Foundry Local のサンプル](https://github.com/microsoft/foundry-local/tree/main/samples) - 公式サンプル

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->