# 変更履歴

EdgeAI for Beginnersにおける注目すべき変更をすべてここに記録しています。このプロジェクトでは日付ベースの項目とKeep a Changelog形式を使用します (追加、変更、修正、削除、ドキュメント、移動).

## 2026-12-13

### 変更
- Azureクラウドのサンプルを、日付付きの `2024-08-01-preview` エンドポイントから、一般提供されているMicrosoft Foundry Models v1 APIに移行しました `/openai/v1/`.
- コース要件とインストール例全体で、Python OpenAI SDKの最小バージョンを3.68.0に更新しました。
- Foundry LocalはGA製品である一方、現在のPython SDKパッケージはPyPIでAlpha、CLIはPreviewであることを明記しました。GA版Python SDKのリリースが確認されていないため、コースでは最新のPythonパッケージのバージョン固定を維持しています。
- Workshopの依存関係のバージョン固定を、コースのPython 3.11最小要件をサポートする最新リリースに更新しました。datasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1、Rich 15.0.0です。NumPy 2.5とscikit-learn 1.10にはPython 3.12が必要です。
- Module08の `requests` バージョン固定を2.34.2に更新しました。
- Workshop Session 2のRAGASサンプルとノートブックを、非推奨の `ragas.metrics` インスタンスと `evaluate()` 呼び出しから `ragas.metrics.collections` に移行しました `llm_factory`.
- Module08サンプル10のLangChainおよびSemantic Kernelの例を、LangChain 1.x `create_agent` とSemantic Kernelの `async_client` およびキーワード `kernel.invoke` 引数に対応するよう更新し、対応する要件の最小バージョンも引き上げました。

### 削除
- 非推奨の `asyncio` PyPIバックポートをModule08サンプル09および10から削除しました。 `asyncio` はPythonに同梱されています。
- 未使用の `langchain-community` 依存関係をModule08サンプル10から削除しました。

## 2026-12-12

### 変更
- Foundry Local CLIの例を、現在の `foundry run`, `foundry server`とモデル/キャッシュコマンドを使用するよう更新しました。
- Foundry Localは動的なポートを割り当てるため、サンプルでは `foundry server status`.
- が表示するエンドポイントを使用することを明記しました。
- コース全体の所要時間とPhi Silicaのパフォーマンスに関する、裏付けのない主張を削除しました。

### GemmaとQwenのガイダンスを更新し、利用可能なモデルの重みとライセンス条項を区別したうえで、最新のモデルカードを参照するようにしました。
- 修正
- Workshop検証スクリプトのインポート照合とPython構文エラーを修正しました。
- Workshopスモークランナーを更新し、サンプルをモジュールとして実行し、現在のFoundry Localステータスコマンドを使用するようにしました。 `foundry model info`, `download`サポート対象の `unload` コマンドを許可するようMarkdown CLIリンターを修正し、英語の例を復元して回帰テストを追加しました。
- Module08チャットサンプルのChainlit依存関係を、現在の修正済みリリースに更新しました。

## 2025-10-30

### 追加 - Module06 AIエージェントの包括的な強化
- **Microsoft Agent Frameworkの統合** (`Module06/01.IntroduceAgent.md`):
  - 本番環境に対応したエージェント開発のためのMicrosoft Agent Frameworkに関する包括的なセクション
  - エッジ展開向けFoundry Localとの詳細な統合パターン
  - 特化型SLMモデルを使用したマルチエージェントのオーケストレーション例
  - リソース管理と監視を含むエンタープライズ展開パターン
  - エッジエージェントシステム向けのセキュリティおよびコンプライアンス機能
  - 実際の導入例 (小売、医療、カスタマーサービス)

- **本番環境向けSLMエージェント展開戦略**:
  - **Foundry Local**: インストール、構成、本番環境向けパターンを含む、エンタープライズグレードのエッジAIランタイムに関する包括的なドキュメント
  - **Ollama**: 包括的な監視とモデル管理を備えた、コミュニティ重視の展開を強化
  - **VLLM**: 高度な最適化手法とエンタープライズ機能を備えた高性能推論エンジン
  - 3つすべてのプラットフォームを対象とした本番展開チェックリストと比較表

- **エッジ最適化SLMフレームワークの強化**:
  - **ONNX Runtime**: クロスプラットフォームのSLMエージェント展開に関する新しい包括的なセクション
  - Windows、Linux、macOS、iOS、Androidにまたがる汎用展開パターン
  - ハードウェアアクセラレーションの選択肢 (CPU、GPU、NPU) を自動検出
  - 本番環境向け機能とエージェント固有の最適化
  - Microsoft Agent Frameworkとの統合を含む、完全な実装例

- <strong>参考資料とさらなる学習</strong>:
  - 100以上の信頼できる情報源を含む包括的なリソースライブラリ
  - AIエージェントと小規模言語モデルに関する主要な研究論文
  - 主要なすべてのフレームワークとツールの公式ドキュメント
  - 業界レポート、市場分析、技術ベンチマーク
  - 教育リソース、カンファレンス、コミュニティフォーラム
  - 標準、仕様、コンプライアンスフレームワーク

### 変更 - Module06コンテンツの最新化
- <strong>学習目標の強化</strong>: Microsoft Agent Frameworkの習熟とエッジ展開機能を追加
- <strong>本番環境を重視</strong>: 概念中心のガイダンスから、本番環境の例を含む実装可能なガイダンスへ移行
- <strong>コード例</strong>: すべての例を最新のSDKパターンとベストプラクティスに更新
- <strong>アーキテクチャパターン</strong>: 階層型エージェントアーキテクチャとエッジからクラウドへの連携を追加
- <strong>パフォーマンス最適化</strong>: リソース管理と自動スケーリングの推奨事項を追加して強化

### ドキュメント - Module06の構成強化
- **Agent Frameworkを包括的に解説**: 基本概念からエンタープライズ展開まで
- <strong>本番展開戦略</strong>: Foundry Local、Ollama、VLLMの完全なガイド
- <strong>クロスプラットフォーム最適化</strong>: 汎用展開向けにONNX Runtimeを追加
- <strong>リソースライブラリ</strong>: 継続的な学習と実装のための豊富な参考資料

### 追加 - Module06 Model Context Protocol (MCP) ドキュメントの更新
- **MCP入門の最新化** (`Module06/03.IntroduceMCP.md`):
  - modelcontextprotocol.ioの最新MCP仕様に合わせて更新 (2025-06-18版)
  - AIアプリケーションを標準化された方法で接続するための、公式USB-Cの比喩を追加
  - 公式の2層設計に合わせてアーキテクチャセクションを更新 (データ層 + トランスポート層)
  - サーバープリミティブを含め、コアプリミティブのドキュメントを強化 (ツール、リソース、プロンプト) およびクライアントプリミティブ (サンプリング、エリシテーション、ロギング)

- **MCPの参考資料とリソースを包括的に追加**:
  - 追加 **初心者向けMCP** リンク (https://aka.ms/mcp-for-beginners) 
  - MCPの公式ドキュメントと仕様 (modelcontextprotocol.io)
  - MCP Inspectorやリファレンス実装などの開発リソース
  - 技術標準 (JSON-RPC 2.0、JSON Schema、OpenAPI、Server-Sent Events)


### 追加 - Module04 Qualcomm QNNの統合
- **新しいセクション7：Qualcomm QNN最適化スイート** (`Module04/05.QualcommQNN.md`):
  - Qualcommの統合AI推論フレームワークを解説する400行超の包括的なガイド
  - ヘテロジニアスコンピューティングを詳しく解説 (Hexagon NPU、Adreno GPU、Kryo CPU)
  - インテリジェントなワークロード分散を備えた、Snapdragonプラットフォーム向けハードウェア対応最適化
  - 高度な量子化手法 (INT8、INT16、混合精度) モバイル展開向け
  - バッテリー駆動デバイスやリアルタイムアプリケーション向けの電力効率に優れた推論最適化
  - QNN SDKのセットアップと環境構成を含む完全なインストールガイド
  - 実践例：PyTorchからQNNへの変換、複数バックエンドの最適化、コンテキストバイナリの生成
  - 高度な使用パターン：カスタムバックエンドの構成、動的量子化、パフォーマンスプロファイリング
  - 包括的なトラブルシューティングセクションとコミュニティリソース

- **Module04の構成を強化**:
  - README.mdを更新し、段階的な7つのセクションを追加 (以前は6つ)
  - パフォーマンスベンチマーク表にQualcomm QNNを追加 (速度を5～15倍向上、メモリ使用量を50～80%削減)
  - モバイルAI展開と電力最適化に関する包括的な学習成果

### 変更 - Module04ドキュメントの更新
- **Microsoft Oliveのドキュメントを強化** (`Module04/03.MicrosoftOlive.md`):
  - 100以上の最適化レシピを事前構築済みで収録する「Olive Recipes Repository」セクションを追加
  - サポート対象のモデルファミリーを詳しく解説 (Phi、Llama、Qwen、Gemma、Mistral、DeepSeek)
  - レシピのカスタマイズとコミュニティへの貢献に関する実践例
  - パフォーマンスベンチマークと統合ガイダンスを追加して強化

- **Module04のセクション順序を変更**:
  - Apple MLXをセクション5に移動 (以前はセクション6)
  - Workflow Synthesisをセクション6に移動 (以前はセクション7)  
  - Qualcomm QNNをセクション7に配置 (モバイルに特化した/エッジ重視)
  - それに応じてすべてのファイル参照とナビゲーションリンクを更新

### 修正 - Workshopサンプルの検証
- **chat_bootstrap.pyの検証と修復**:
  - 破損したインポート文を修正 (`util.util.workshop_utils` → `util.workshop_utils`)
  - 不足していた `__init__.py` をutilパッケージに作成し、Pythonモジュールを正しく解決できるようにしました
  - 必要な依存関係をインストール (openai、foundry-local-sdk) conda環境に
  - 既定およびカスタムプロンプトの両方で、サンプルが正常に実行されることを検証しました
  - Foundry Localサービスおよびモデル読み込みとの統合を確認しました (CUDA最適化を使用したphi-4-mini)

### ドキュメント - ガイドの包括的な更新
- **Module04 README.mdを全面的に再構成**:
  - OpenVINO、Olive、MLXと並ぶ主要な最適化フレームワークとしてQualcomm QNNを追加
  - 章の学習成果を更新し、モバイルAI展開と電力最適化を追加
  - QNNの指標とモバイルのユースケースを加え、パフォーマンス比較表を強化/エッジのユースケース
  - エンタープライズ向けソリューションからプラットフォーム固有の最適化へと、論理的な流れを維持

- <strong>相互参照とナビゲーション</strong>:
  - 新しいセクション番号に合わせ、すべての内部リンクとファイル参照を更新
  - Workflow Synthesisの説明を拡充し、モバイル、デスクトップ、クラウド環境を追加
  - Qualcomm開発者エコシステムへの包括的なリソースリンクを追加

## 2025-10-08

### 追加 - Workshopの包括的な更新
- **Workshop README.mdを全面改訂**:
  - Edge AIの価値提案を説明する包括的な導入を追加 (プライバシー、パフォーマンス、コスト)
  - 詳細なコンピテンシーを含む6つの中核学習目標を作成
  - 成果物とコンピテンシーマトリックスを含む学習成果表を追加
  - 業界との関連性を高める、キャリアに直結するスキルのセクションを追加
  - 前提条件と3ステップのセットアップを含むクイックスタートガイドを追加
  - Pythonサンプルのリソース表を作成 (実行時間付きの8ファイル)
  - Jupyterノートブックの表を追加 (難易度評価付きの8つのノートブック)
  - ドキュメントの表を作成 (「使用する場面」のガイダンス付き主要ドキュメント7件)
  - さまざまなスキルレベルに応じた学習パスの推奨を追加

- **Workshopの検証およびテスト基盤**:
  - 作成 `scripts/validate_samples.py` 構文、インポート、ベストプラクティスを包括的に検証するツール
  - 作成 `scripts/test_samples.py` すべてのPythonサンプル用スモークテストランナー
  - 検証ドキュメントを以下に追加 `scripts/README.md`

- <strong>包括的なドキュメント</strong>:
  - 作成 `SAMPLES_UPDATE_SUMMARY.md` すべての改善点を解説する400行超の詳細ガイド
  - 作成 `UPDATE_COMPLETE.md` 更新完了のエグゼクティブサマリー
  - 作成 `QUICK_REFERENCE.md` Workshop用クイックリファレンスカード

### 変更 - Workshop Pythonサンプルの最新化
- **8つすべてのPythonサンプルをベストプラクティスに合わせて更新**:
  - すべてのI/O操作にtry-exceptブロックを追加し、エラー処理を強化/O操作
  - 型ヒントと包括的なdocstringを追加
  - 一貫した [INFO]/[ERROR]/[RESULT] ロギングパターンを実装
  - インストール方法のヒントを付けて、オプションのインポートを保護
  - すべてのサンプルでユーザーへのフィードバックを改善

- **session01/chat_bootstrap.py**:
  - 包括的なエラーメッセージを追加してクライアントの初期化を強化
  - チャンク検証を追加し、ストリーミングのエラー処理を改善
  - サービスが利用できない場合の例外処理を強化

- **session02/rag_pipeline.py**:
  - sentence-transformersのインポートガードとインストール方法のヒントを追加
  - 埋め込みと生成処理のエラー処理を強化
  - 構造化された結果を用いて出力形式を改善

- **session02/rag_eval_ragas.py**:
  - オプションのインポートを保護 (ragas、datasets) ユーザーフレンドリーなエラーメッセージを表示
  - 評価指標のエラー処理を追加
  - 評価結果の出力形式を強化

- **session03/benchmark_oss_models.py**:
  - 適切な縮退動作を実装 (モデルに障害が発生しても処理を続行)
  - 詳細な進捗報告とモデルごとのエラー処理を追加
  - 包括的なエラー回復機能により統計計算を強化

- **session04/model_compare.py**:
  - 型ヒントを追加 (Tupleの戻り値型)
  - 構造化されたJSON結果を用いて出力形式を強化
  - モデルごとのエラー処理と復旧を実装

- **session05/agents_orchestrator.py**:
  - Agent.actを強化() 包括的なdocstringを追加
  - 段階ごとのロギングを含むパイプラインのエラー処理を追加
  - メモリ管理と状態追跡を改善

- **session06/models_router.py**:
  - すべてのルーティングコンポーネントの関数ドキュメントを強化
  - route関数に詳細なロギングを追加() 関数
  - 構造化された結果を用いてテスト出力を改善

- **session06/models_pipeline.py**:
  - chatにエラー処理を追加() ヘルパー関数
  - パイプラインを強化() 段階ごとのロギングと進捗報告を追加
  - mainを改善() 包括的なエラー回復機能を追加

### ドキュメント - Workshopドキュメントの強化
- メインのREADME.mdを更新し、実践的な学習パスを紹介するWorkshopセクションを追加
- 強化 STUDY_GUIDE.mdにWorkshopの包括的なセクションを追加。内容：
  - 学習目標と学習の重点領域
  - 自己評価の質問
  - 所要時間の目安付き実践演習
  - 集中的およびパートタイム学習向けの時間配分
  - 進捗管理テンプレートにWorkshopを追加
- 時間配分ガイドを20時間から30時間に更新 (Workshopを含む)
- READMEにWorkshopサンプルの説明と学習成果を追加

### 修正
- Workshopサンプル全体で一貫性のなかったエラー処理パターンを解消
- 適切なガードを追加し、オプションの依存関係のインポートエラーを修正
- 重要な関数に不足していた型ヒントを追加
- エラー時のユーザーフィードバック不足に対処
- 包括的なテスト基盤を用いて検証上の問題を修正

---

## 2025-09-23

### 変更点 - 主要モジュール 08 の近代化
- **Microsoft Foundry-Local リポジトリのパターンに包括的に準拠**
  - すべてのコード例を最新の `FoundryLocalManager` および OpenAI SDK 統合を使用するよう更新
  - 非推奨の手動 `requests` 呼び出しを適切な SDK の使用に置き換え
  - 公式の Microsoft ドキュメントとサンプルに実装パターンを準拠

- **05.AIPoweredAgents.md の近代化**:
  - マルチエージェントのオーケストレーションを最新の SDK パターンに更新
  - 高度な機能でコーディネーターの実装を強化 (フィードバックループ、パフォーマンス監視)
  - 包括的なエラー処理とサービスの健全性チェックを追加
  - ローカルサンプルへの適切な参照を統合 (`samples/05/multi_agent_orchestration.ipynb`)
  - 関数呼び出しの例を最新の `tools` を使用するよう更新し、非推奨の `functions`
  - 本番環境に対応したパターンに監視と統計情報の追跡を追加

- **06.ModelsAsTools.md を全面改訂**:
  - 基本的なツールレジストリをインテリジェントなモデルルーターの実装に置き換え
  - タスクの種類に応じてモデルを選択するキーワードベースの機能を追加 (一般、推論、コード、クリエイティブ)
  - 柔軟なモデル割り当てに対応した環境変数ベースの構成を統合
  - 包括的なサービス健全性監視とエラー処理を追加
  - リクエストの監視とパフォーマンス追跡を備えた本番環境へのデプロイパターンを追加
  - 次のローカル実装に準拠 `samples/06/router.py` および `samples/06/model_router.ipynb`

- <strong>ドキュメント構成の改善</strong>:
  - 近代化と SDK への準拠を強調する概要セクションを追加
  - 絵文字と書式を改善し、読みやすさを向上
  - ドキュメント全体にローカルサンプルファイルへの適切な参照を追加
  - 本番環境に対応した実装ガイダンスとベストプラクティスを収録

### 追加内容
- 最新の SDK 統合を強調する包括的な概要セクションを Module 08 のファイルに追加
- 高度な機能を紹介するアーキテクチャのハイライト (マルチエージェントシステム、インテリジェントなルーティング)
- 実践的な体験に役立つローカルサンプル実装への直接リンク
- 監視とエラー処理のパターンを含む本番環境へのデプロイガイダンス
- 高度な機能とベンチマークを備えたインタラクティブな Jupyter Notebook の例

### 修正内容
- ドキュメントと実際のサンプル実装の不一致
- Module 08 全体の古い SDK 使用パターン
- 包括的なローカルサンプルライブラリへの参照不足
- 各セクション間で一貫性のない実装方法

---

## 2025-09-18

### 追加内容
- Module 08: Microsoft Foundry Local – 開発者向け完全ツールキット
  - 6 つのセッション: セットアップ、Azure AI Foundry との統合、オープンソースモデル、最先端のデモ、エージェント、ツールとしてのモデル
  - 実行可能なサンプルは次の場所にあります `Module08/samples/01`–`06` Windows の cmd の手順付き
    - `01` REST によるクイックチャット (`chat_quickstart.py`)
    - `02` OpenAI を使った SDK クイックスタート/Foundry Local と Azure OpenAI に対応 (`sdk_quickstart.py`)
    - `03` CLI による一覧表示とベンチマーク (`list_and_bench.cmd`)
    - `04` Chainlit デモ (`app.py`)
    - `05` マルチエージェントのオーケストレーション (`python -m samples.05.agents.coordinator`)
    - `06` ツールとしてのモデルのルーター (`router.py`)
- 環境変数の構成を備えた Session 2 SDK サンプルで Azure OpenAI に対応
- `.vscode/settings.json` 参照先を指定するため `Module08/.venv` Python の解析解決を改善
- `.env` を使用し `PYTHONPATH` VS Code 向けのヒント/Pylance で認識されるようにする

### 変更内容
- 既定のモデルを次のように変更 `phi-4-mini` Module 08 のドキュメントとサンプル全体に適用し、Module 08 内に残っていた `phi-3.5` に関する記述を削除
- ルーターの (`Module08/samples/06/router.py`) 改善点:
  - 次を使用したエンドポイントの検出 `foundry service status` 正規表現による解析
  - `/v1/models` 起動時のヘルスチェック
  - 環境変数で構成可能なモデルレジストリ (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- 要件を更新: `Module08/requirements.txt` に追加 `openai` (と併せて `requests`, `chainlit`)
- Chainlit サンプルのガイダンスを明確化し、トラブルシューティングを追加。ワークスペース設定によるインポート解決に対応

### 修正内容
- インポートの問題を解決:
  - ルーターが存在しない次のモジュールに依存しないよう変更 `utils` 関数をインライン化
  - コーディネーターで相対インポートを使用 (`from .specialists import ...`) モジュールパス経由で呼び出すよう変更
  - VS Code の/次を解決するための Pylance 構成 `chainlit` およびパッケージのインポート
- 次の軽微なタイプミスを修正 `STUDY_GUIDE.md` Module 08 の対象範囲を追加

### 削除内容
- 未使用の次の項目を削除 `Module08/infra/obs.py` 空の次のディレクトリを削除 `infra/` ドキュメントではオプションとして可観測性のパターンを維持

### 移動内容
- Module 08 のデモを次の場所に集約 `Module08/samples` セッション番号付きのフォルダーに整理
  - Chainlit アプリを次の場所に移動 `samples/04`
  - エージェントを次の場所に移動 `samples/05` 次を追加 `__init__.py` パッケージ解決用のファイル

### ドキュメント
- Module 08 の各セッションのドキュメントとすべてのサンプル README を、Microsoft Learn および信頼できるベンダーの参照情報で拡充
- `Module08/README.md` Samples Overview、ルーターの構成、検証のヒントを追加
- `Module07/README.md` Windows の Foundry Local セクションを Learn のドキュメントと照合して検証
- `STUDY_GUIDE.md` を更新:
  - 概要、スケジュール、進捗トラッカーに Module 08 を追加
  - 包括的な参照情報セクションを追加 (Foundry Local、Azure AI、Olive、ONNX Runtime、OpenVINO、MLX、Llama.cpp、vLLM、Ollama、AI Toolkit、Windows ML)

---

## 履歴 (概要)
- コースのアーキテクチャとモジュールを確立 (モジュール 01–07)
- コンテンツを段階的に近代化し、書式を標準化し、事例研究を追加
- 最適化フレームワークの対象範囲を拡大 (Llama.cpp、Olive、OpenVINO、Apple MLX)

## 未リリース / バックログ (提案)
- Foundry Local が利用可能かを検証する、サンプルごとの任意のスモークテスト
- モデルへの言及を整合させるため翻訳を確認 (例: `phi-4-mini`) 適切な場合
- チームがワークスペース全体で厳格な設定を望む場合に備え、最小限の pyright 設定を追加」} Teenage? Check 73 fragment requirements updated: next includes

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->