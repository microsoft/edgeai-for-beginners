# Workshop Notebooks - トラブルシューティングガイド

## 目次

- [よくある問題と解決策](#common-issues-and-solutions)
- [セッション04固有の問題](#session-04-specific-issues)
- [セッション05固有の問題](#session-05-specific-issues)
- [セッション06固有の問題](#session-06-specific-issues)
- [ハードウェア固有の問題](#hardware-specific-issues)
- [診断コマンド](#diagnostic-commands)
- [サポートを受ける](#getting-help)

---

## よくある問題と解決策

### 🔴 CUDAのメモリ不足

**エラーメッセージ:**
```
CUDA failure 2: out of memory
```

**根本原因:** モデルの読み込みに必要なVRAMがGPUにありません。

**解決策:**

#### 方法1：CPU版を使用する (推奨)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 方法2：GPUで小さいモデルを使用する
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 方法3：GPUメモリを解放する
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 方法4：GPUメモリを増やす (可能であれば)
- ブラウザーのタブ、動画編集ソフト、その他のGPUアプリを閉じる
- Windowsの視覚効果を減らす
- 内蔵GPUと専用GPUがある場合は専用GPUを使用する

---

### 🔴 APIConnectionError: 接続エラー

**エラーメッセージ:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**根本原因:** Foundry Localサービスが実行されていないか、アクセスできません。

**解決策:**

#### 手順1：サービスの状態を確認する
```bash
foundry server status
```

#### 手順2：停止している場合はサービスを開始する
```bash
foundry server start
```

#### 手順3：エンドポイントを確認する
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 手順4：必要なモデルを読み込む
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 手順5：ノートブックのカーネルを再起動する
サービスを開始してモデルを読み込んだ後、ノートブックのカーネルを再起動し、すべてのセルを再実行してください。

---

### 🔴 カタログにモデルが見つからない

**エラーメッセージ:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**根本原因:** モデルがFoundry Localにダウンロードまたは読み込みされていません。

**解決策:**

#### 方法1：モデルをダウンロードして読み込む
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 方法2：自動選択モードを使用する
CATALOGを更新して、ベースモデル名を使用する (なし `-cpu` サフィックス):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDKが最適なバリアントを自動的に選択します (CPU、GPU、またはNPU) お使いのハードウェアに応じて。

---

### 🔴 HttpResponseError: 500 - モデルの読み込みに失敗しました

**エラーメッセージ:**
```
HttpResponseError: 500 - Failed loading model
```

**根本原因:** モデルファイルが破損しているか、ハードウェアと互換性がありません。

**解決策:**

#### モデルを再ダウンロードする
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### 別のバリアントを使用する
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: モジュールが見つかりません

**エラーメッセージ:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**根本原因:** foundry-local-sdkパッケージがインストールされていません。

**解決策:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � 初回リクエストが遅い

**症状:** 最初の補完には30秒以上かかりますが、以降のリクエストは高速です。

**根本原因:** これは正常な動作です。最初のリクエスト時にサービスがモデルをメモリに読み込んでいます。

**解決策:**

#### モデルを事前に読み込む
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### サービスを起動したままにする
```bash
# Start service manually and leave it running
foundry server start
```

---

## セッション04固有の問題

### ポート設定の誤り

**問題:** ノートブックで古い、または正しくないエンドポイントが使用されています。

**解決策:**

1. Foundry Localが使用しているエンドポイントを確認します：
```bash
foundry server status
# Use the URL shown in the status output.
```

2. ノートブックのCell 10を更新します：
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. カーネルを再起動し、セル6、8、10、12、16、20、22を再実行します

---

### モデル選択の誤り

**問題:** ノートブックでqwen2.5-1.5bではなくgpt-oss-20bまたはqwen2.5-7bが表示されています

**解決策:**

1. ノートブックのカーネルを再起動する (古い変数の状態がクリアされます)
2. Cell 10を再実行する (モデルのエイリアスを設定する)
3. Cell 12を再実行する (設定を表示する)
4. **確認:** Cell 12に表示されるはずです `LLM Model: qwen2.5-1.5b`

---

### 診断セルが失敗する

**問題:** Cell 16に「❌ Foundry Localサービスが見つかりません」と表示される!"

**解決策:**

1. サービスが実行中であることを確認します：
```bash
foundry server status
```

2. エンドポイントを手動でテストします：
```bash
curl http://localhost:<port>/v1/models
```

3. curlは動作するがノートブックでは動作しない場合：
   - ノートブックのカーネルを再起動する
   - セル6、8、10、12、14、16の順に再実行する

4. curlが失敗する場合：
   - サービスを開始する： `foundry server start`
   - モデルを読み込む： `foundry run phi-4-mini` および `foundry run qwen2.5-1.5b`

---

### 事前チェックが失敗する

**問題:** 診断は成功したのにCell 20で接続エラーが表示される

**解決策:**

1. モデルが読み込まれていることを確認します：
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. モデルが見つからない場合：
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. モデルを読み込んだ後、Cell 20を再実行する

---

### 比較結果がNoneになる

**問題:** Cell 22は完了するが、レイテンシがNoneと表示される

**解決策:**

1. まず事前チェックが成功したことを確認する (Cell 20)
2. Cell 22を再実行する。最初のリクエストではモデルのウォームアップが必要な場合があります
3. 両方のモデルが読み込まれていることを確認する： `foundry model list`

---

## セッション05固有の問題

### エージェントが誤ったモデルを使用する

**問題:** エージェントが想定したモデルを使用していません

**解決策:**

設定を確認します：
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

モデルが正しくない場合はカーネルを再起動してください。

---

### メモリコンテキストのオーバーフロー

**問題:** 時間が経つにつれてエージェントの応答品質が低下する

**解決策:** すでに自動的に処理されています。エージェントはメモリに直近の6件のメッセージのみを保持します。

---

## セッション06固有の問題

### CPU版とGPU版のモデルの混同

**問題:** デフォルト設定を使用するとCUDAエラーが発生する

**解決策:** デフォルト設定ではCPUモデルを使用するようになりました。CUDAエラーが表示される場合：

1. デフォルトのCPUカタログを使用していることを確認します：
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. カーネルを再起動し、すべてのセルを再実行する

---

### 意図検出が機能しない

**問題:** プロンプトが誤ったモデルに振り分けられる

**解決策:**

意図検出をテストします：
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

パターンの調整が必要な場合はRULESを更新してください。

---

## ハードウェア固有の問題

### NVIDIA GPU

**GPUの状態を確認する:**
```bash
nvidia-smi
```

**よくある問題:**
- <strong>ドライバーが古い</strong>: NVIDIAドライバーを更新する
- **CUDAのバージョンが一致しない**: Foundry Localを再インストールする
- **GPUメモリが断片化している**: システムを再起動する

### Qualcomm NPU

**NPUの状態を確認する:**
```bash
foundry device info
```

**よくある問題:**
- **NPUドライバーがインストールされていない**: Qualcomm NPUドライバーをインストールする
- **NPU版が利用できない**: CPU版を使用する
- **Windowsのバージョンが古すぎる**: 最新のWindows 11に更新する

### CPUのみのシステム

**推奨モデル:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**パフォーマンスのヒント:**
- 最小のモデルを使用する
- 減らす max_tokens
- 初回リクエストには余裕を持つ

---

## 診断コマンド

### すべてを確認する
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Pythonの場合
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## サポートを受ける

### 1. ログを確認する
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHubの課題
- 既存の課題を検索する： https://github.com/microsoft/Foundry-Local/issues
- 次の情報を含めて新しい課題を作成する：
  - エラーメッセージ (全文)
  - の出力 `foundry server status`
  - の出力 `foundry --version`
  - GPU/NPU情報 (nvidia-smiなど)
  - 再現手順

### 3. ドキュメント
- <strong>メインリポジトリ</strong>: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLIリファレンス**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- <strong>トラブルシューティング</strong>: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## 簡単な修正方法のチェックリスト

問題が起きた場合は、次の手順を順に試してください：

- [ ] サービスが実行中であることを確認する： `foundry server status`
- [ ] サービスを再起動する： `foundry server stop && foundry server start`
- [ ] モデルが存在することを確認する： `foundry model list | grep phi-4-mini`
- [ ] 必要なモデルを読み込む： `foundry run phi-4-mini`
- [ ] GPUメモリを確認する： `nvidia-smi` (NVIDIAの場合)
- [ ] など、CPUで実行可能なベースエイリアスを使用する `qwen3-0.6b`カタログにバリアントを選択させる
- [ ] ノートブックのカーネルを再起動する
- [ ] ノートブックの出力をクリアして、すべてのセルを再実行する
- [ ] SDKを再インストールする： `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] システムを再起動する (最終手段)

---

## 予防のヒント

### ベストプラクティス

1. **まず必ずサービスを確認する:**
   ```bash
   foundry server status
   ```

2. **デフォルトでCPU版を使用する:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **ノートブックを実行する前にモデルを事前に読み込む:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **サービスを起動したままにする:**
   - 停止しない/サービスを不必要に開始する
   - セッション間もバックグラウンドで実行しておく

5. **リソースを監視する:**
   - 実行前にGPUメモリを確認する
   - 不要なGPUアプリケーションを閉じる
   - タスクマネージャーを使用する / nvidia-smi

6. **定期的に更新する:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**最終更新日:** 2025年10月8日

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->