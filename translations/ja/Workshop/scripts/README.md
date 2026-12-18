# ワークショップスクリプト

このディレクトリには、ワークショップ資料全体の品質と一貫性を維持するための自動化スクリプトとサポートスクリプトが含まれています。

## 内容

| ファイル | 目的 |
|------|---------|
| `lint_markdown_cli.py` | 非推奨の Foundry Local CLI コマンドパターンをブロックするため、Markdown のコードフェンスを lint します。 |
| `export_benchmark_markdown.py` | 複数モデルのレイテンシベンチマークを実行し、Markdown と JSON のレポートを出力します。 |

## 1. Markdown CLI パターンリンター

`lint_markdown_cli.py` 翻訳対象ではないすべての `.md` ファイルをスキャンして、許可されていない Foundry Local CLI パターンを検出します <strong>フェンスで囲まれたコードブロック内の</strong> (``` ... ```)ものが対象です。説明文では、歴史的な背景を伝えるために非推奨コマンドに言及してもかまいません。

### 非推奨パターン (コードフェンス内でブロック)

このリンターは非推奨の CLI パターンをブロックします。代わりに最新の方法を使用してください。

### 必須の置き換え
| 非推奨 | 代わりに使用 |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | ベンチマークスクリプト + システムツール (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### 終了コード
| コード | 意味 |
|------|---------|
| 0 | 違反は検出されませんでした |
| 1 | 1つ以上の非推奨パターンが見つかりました |

### ローカルでの実行
リポジトリのルートから (推奨):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### プリコミットフック (任意)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
これにより、非推奨パターンを含むコミットがブロックされます。

### CI との統合
GitHub Actions ワークフローが (`.github/workflows/markdown-cli-lint.yml`) プッシュとプルリクエストのたびにリンターを実行します。対象は `main` および `Reactor` ブランチです。マージする前に、失敗したジョブを修正する必要があります。

### 新しい非推奨パターンの追加
1. 開く `lint_markdown_cli.py`.
2. タプルを追加します `(regex, suggestion)` リストに `DEPRECATED` 生文字列を使用し、必要に応じて `\b` 単語境界を含めてください。
3. ローカルでリンターを実行し、検出できることを確認します。
4. コミットしてプッシュします。CI が新しいルールを適用します。

追加例:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### 説明文での言及を許可する
適用対象はフェンスで囲まれたコードブロックのみなので、説明文では非推奨コマンドを安全に記述できます。対比のためにフェンス内で <em>どうしても</em> 示す必要がある場合は、フェンス付きブロックを追加せずに <strong>記述してください</strong> トリプルバッククォートを使わずに (たとえば、インデントするか引用する) または疑似形式に書き換えてください。

### 特定ファイルのスキップ (上級者向け)
必要に応じて、レガシーの例をリポジトリ外の別ファイルに置くか、作成中に拡張子を変更してください。翻訳版のコピーに対する意図的なスキップは自動的に行われます。対象は (次を含むパスです `translations`).

### トラブルシューティング
| 問題 | 原因 | 解決策 |
|-------|-------|-----------|
| 更新した行にリンターが警告する | 正規表現の範囲が広すぎる | 単語境界を追加してパターンを絞り込む (`\b`) またはアンカーを使用する |
| CI は失敗するが、ローカルでは成功する | Python のバージョンが異なる、または変更が未コミット | ローカルで再実行し、作業ツリーがクリーンであることを確認して、ワークフローの Python バージョンを確認してください (3.11) |
| 一時的に回避する必要がある | 緊急ホットフィックス | 直後に修正を適用してください。一時ブランチを使用し、後続の PR を作成することも検討してください (回避用スイッチの追加は避ける) |

### 理由
ドキュメントを <em>現在の</em> 安定した CLI の機能に合わせることで、ワークショップでの問題や学習者の混乱を防ぎ、変更され続ける CLI サブコマンドではなく、保守されている Python スクリプトを通じてパフォーマンス測定を一元化できます。

---
ワークショップの品質ツールチェーンの一部として保守されています。機能強化については (例: 自動修正の提案や HTML レポートの生成)、issue を作成するか PR を送信してください。

## 2. サンプル検証スクリプト

`validate_samples.py` すべての Python サンプルファイルについて、構文、インポート、ベストプラクティスへの準拠を検証します。

### 使い方
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### チェック項目
- ✅ Python 構文の妥当性
- ✅ 必須のインポートが存在する
- ✅ エラー処理の実装 (詳細モード)
- ✅ 型ヒントの使用 (詳細モード)
- ✅ 関数の docstring (詳細モード)
- ✅ SDK リファレンスへのリンク (詳細モード)

### 環境変数
- `SKIP_IMPORT_CHECK=1` - インポート検証をスキップ
- `SKIP_SYNTAX_CHECK=1` - 構文検証をスキップ

### 終了コード
- `0` - すべてのサンプルが検証に合格
- `1` - 1つ以上のサンプルが失敗

## 3. サンプルテストランナー

`test_samples.py` すべてのサンプルでスモークテストを実行し、エラーなく実行できることを確認します。

### 使い方
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### 前提条件
- Foundry Local サービスが実行中であること: `foundry server start`
- モデルが読み込まれていること: `foundry run phi-4-mini`
- 依存関係がインストールされていること: `pip install -r requirements.txt`

### テスト項目
- ✅ サンプルが実行時エラーなく実行できる
- ✅ 必要な出力が生成される
- ✅ 失敗時に適切なエラー処理が行われる
- ✅ パフォーマンス (実行時間)

### 環境変数
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - テストに使用するモデル
- `TEST_TIMEOUT=30` - サンプルごとのタイムアウト（秒）

### 想定される失敗
オプションの依存関係がインストールされていない場合、一部のテストは失敗することがあります (例: `ragas`, `sentence-transformers`)。次の方法でインストールします:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### 終了コード
- `0` - すべてのテストに合格
- `1` - 1つ以上のテストが失敗

## 4. ベンチマーク Markdown エクスポーター

スクリプト: `export_benchmark_markdown.py`

複数のモデルについて、再現可能なパフォーマンス表を生成します。

### 使い方
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### 出力
| ファイル | 説明 |
|------|-------------|
| `benchmark_report.md` | Markdown 表 (平均、p95、トークン数/秒、初回トークンまでの時間は任意) |
| `benchmark_report.json` | 差分比較と履歴保存用の生メトリクス配列 |

### オプション
| フラグ | 説明 | デフォルト |
|------|-------------|---------|
| `--models` | カンマ区切りのモデルエイリアス | (必須) |
| `--prompt` | 各ラウンドで使用するプロンプト | (必須) |
| `--rounds` | モデルごとのラウンド数 | 3 |
| `--output` | Markdown 出力ファイル | `benchmark_report.md` |
| `--json` | JSON 出力ファイル | `benchmark_report.json` |
| `--fail-on-empty` | すべてのベンチマークが失敗した場合にゼロ以外で終了 | オフ |

環境変数 `BENCH_STREAM=1` 初回トークンのレイテンシ測定を追加します。

### 注記
- 次を再利用します `workshop_utils` モデルの初期化とキャッシュを一貫させるために。
- 異なる作業ディレクトリから実行した場合、スクリプトはパスの代替候補を試して、次を見つけます `workshop_utils`.
- GPU の比較では、まず一度実行し、CLI 設定でアクセラレーションを有効にしてから、再実行して JSON を比較します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->