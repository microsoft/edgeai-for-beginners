# EdgeAI for Beginners 検証レポート

| レビュー項目 | 値 |
|---|---|
| レビュー日 | 2026-12-12 |
| リポジトリ | `microsoft/edgeai-for-beginners` |
| ベース | `main` 時点 `712511ebec6d13090b7fb80a4d097a1d13512af0` |
| ブランチ | `content-validation/2026-12-12` |
**対象範囲:** 英語ソースのみ。ルートの `translations/` および `translated_images/` は除外。

## エグゼクティブサマリー

- 古くなった Foundry Local CLI の例と固定ポートの前提、モデルファミリーに関する主張、コース所要時間の不整合、Workshop 検証スクリプトの不具合をまとめて修正しました。
- 現在のフォローアップパッチでは、空の応答に対する可視の/切り捨て警告を維持し、Qwen3 のドキュメントに記載された `/no_think` スイッチを、上限を設けた最小512トークン設定で、以前に途中で切れていた2つの既定パスに適用します。ソースを変更せずに Windows で再テストしたところ、 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` 空ではない内容が返され、 `finish_reason=stop` 両方のパスで確認できました。これは元の2つのソースフローのみを検証するもので、サンプルやノートブック全体の実行を検証するものではありません。また、以前の応答が途中で切れた理由を明らかにするものでもありません。
- Workshop では CVE-2026-6587 対応として RAGAS 0.4.4 を固定しました。公開 GHSA には修正済みバージョンが記載されていませんが、上流の 0.4.4 リリースノートでは修正済みと明記されています。分離した Python 3.12 環境でのインストール、 `pip check`、およびサンプルで使用されている旧式のメトリック/API のインポート確認は成功しました。RAG の完全な評価とモデル推論は実行していません。
- Python のコンパイル、Workshop の検証、ノートブック JSON の解析、ノートブックのコードセルの静的構文チェックはすべて成功しました。Workshop の検証では8/件中8件のサンプルが成功し、現在の Workshop テストスイートでは12/12.
- 以前の Windows 実行では、Workshop の session01/05/06 と Module08 sample02 で空の応答が確認されました。 `f2c75e...` 再テストでは、選択した Workshop session01/05/06-pipeline の応答が空でないことを確認しましたが、Module08 sample02 のストリームは依然として空で、ルーターの要約は長さ制限に達していました。 `8c8920e...`時点では、元の Module08 sample02 ストリーミングパスは表示文字数565文字、元の Workshop session06 要約パスは785文字を返しました。どちらもソースで指定された `/no_think`, `max_tokens=512`, `finish_reason=stop`を使用し、警告はありませんでした。これらの測定から以前の出力の原因は特定できません。
- 正確な head を使った対象限定の Windows チェックは `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22` 修正済み session04 ノートブックのセットアップとローカル推論アサーションに成功しましたが、ノートブック全体の実行を確認したものではありません。
- Foundry Local SDK 2.5.0 を使った分離環境での Windows スモークテストでは、プロセス内チャットの/ストリーミングと localhost HTTP チャットの/SSE が、現在の `qwen3-0.6b` カタログエイリアスを使って成功しました。コースのサンプルをエンドツーエンドで検証したものではありません。
- 前段の PR リビジョンで13個のノートブックをヘッドレス実行しようとしましたが、いずれもエンドツーエンドで完了しませんでした。設定の欠落、SDK のインポート、依存関係、ヘルパーのインポート漏れ、またはテストハーネスのガードで停止しました。
- Ollama、Agent Framework、クラウド、GPU/NPU、およびノートブックの完全な実行は未検証です。また、ロックファイルがないため Electron アプリをクリーンインストールできません。
- Module08 と Workshop の例を旧式の Foundry Local Python API から SDK 2.5.0 に移行し、OpenAI の要件を統一し、エンドポイントを読み取る前にオプションの Web サービスを明示的に起動するようにし、Workshop のルーターインポートを修正しました。更新後の head に対する範囲限定の Windows チェックで、ヘルパーと複数のサンプルフローを確認しました。残る制限は Phase 4 に記載しています。
- GitHub Models の案内を Microsoft Foundry の案内に置き換え、デプロイ例から未検証のクラウドモデル ID を削除しました。クラウドの例は、公開ライフサイクル情報によって正確な GA モデルの/バージョン/または/リージョンが2027-08-12より前に廃止されないと証明されない限り、プレースホルダーのままです。後日の廃止日だけでは不十分です。
- ユーザーは、厳格な8か月の条件を満たすには、クラウドのオファーが2027-08-12より前に廃止されないことを明示する証拠が必要だと確認しました。条件を満たす正確な GA オファーは確認できませんでした。評価した候補ではその期間を証明できないため、具体的なクラウドモデルは推奨せず、デプロイ ID はプレースホルダーのままです。
- 機密情報を伏せたシークレットスキャンで、アクセス可能な履歴に機密情報の可能性がある一致が見つかりました。有効性は未確認で、詳細は開示していません。部分クローンには Git オブジェクトが不足しているため全 ref のスキャンは不完全であり、このレポートでは履歴全体を網羅したとは主張しません。
- 2026-12-13 の SDK と API の更新確認により、Foundry Local SDK、OpenAI Python、RAGAS、Chainlit のピン留めバージョンが最新であることを確認しました。また、他の古いピン留めも更新し、非推奨の RAGAS、LangChain、Semantic Kernel の使用を移行しました。移行後の Session 2 RAGAS サンプルとノートブックは、キャッシュ済みの CPU 代替モデルを使ってエンドツーエンドで実行できました。詳細と制限事項は Phase 3 と Phase 4 に記載しています。

## 現在の PR の準備状況 (2026-12-13)

このレポートのみの更新より前にレビューしたコードリビジョンは `8a1c7141e387d72739bcbd66eac807229780a9d8`です。そのリビジョンでは6つすべての GitHub チェックが成功しました。Analyze (actions)、Analyze (javascript-typescript)、Analyze (python)、CodeQL、license/cla、lint-markdown-cli です。レポートのみのコミットにより PR の head は `124a8368b75ba70df2530b2725d10c6ad82966e8`に移りました。そのコミット後の最新チェックでは、license/cla は成功、Analyze (actions)、Analyze (javascript-typescript)、Analyze (python)、および lint-markdown-cli は保留中で、CodeQL からは結果が報告されていません。

現在の head では再テストしていない、過去の正確な SHA に基づく証拠です。 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`時点の Windows 再テストでは、元の2つの既定パスをそれぞれ1回リクエストしました。Module08 sample02 のストリーミングでは表示内容565文字が返され、Workshop session06 のルーター要約では785文字が返されました。どちらのリクエストも `max_tokens=512`と、ソースで追加された `/no_think` スイッチを使用し、 `finish_reason=stop`警告はなく、終了コードは0でした。ハーネスのプロンプトやオプションの上書きは使用していません。これらの結果が適用されるのは `8c8920e` のみです。いずれかの既定パスが `8a1c714` 時点で再テストされたことや、サンプルまたは/ノートブック全体の実行が成功したことを示すものではありません。

**推奨事項:** PR #225 はドラフトのままにしてください。6つのチェックが成功したのはレビュー済みコードリビジョン `8a1c714`であり、その後のレポートのみのコミットではありません。上記の2つの既定パスの実行時測定は過去のもので、現在の head での動作を証明しません。サンプルや/ノートブック全体の完了、および以前の切り捨ての原因は未検証です。その他のライフサイクル、プラットフォーム、依存関係、セキュリティに関するフォローアップは以下に記載したとおり残っています。メンテナーのレビュー前のマージは推奨しません。

## リポジトリの構成

以下の日付は、取得済みの `git log` 656個の到達可能なコミットを対象にした、パス指定の `origin/main` (クエリが返した最新のコミット日です。チェックアウトは非 shallow です。)各日付はその行のパスまたはグループ化されたパスに適用され、リポジトリの基準日を示すものではありません。チェックアウトは blob-filtered partial clone です。不足しているオブジェクトによりシークレットスキャンは不完全ですが、パスごとの日付クエリには影響しません。 `N/A` 該当なしを意味します。「テストが見つかりません」は構造上の観察であり、コードを実行したという主張ではありません。

| パス | 種類 | 言語またはランタイム | 依存関係ファイル | テストの有無 | 最終コミット日 |
|---|---|---|---|---|---|
| `README.md`, `introduction.md`, `STUDY_GUIDE.md`, `CHANGELOG.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` | ドキュメント | Markdown | 特定されず | 関連するテストは見つかりません | 2026-09-16 |
| `.env`, `.gitignore` | 設定 | 環境変数、Git | なし/該当なし | なし/該当なし | 2025-10-28 |
| `.github/dependabot.yml` | 設定 | YAML / Dependabot | なし/該当なし | なし/該当なし | 2026-08-21 |
| `.github/workflows/` | CI | YAML / GitHub Actions | ワークフロー固有 | GitHub Actions のチェック。Markdown CLI lint を含む | 2026-11-02 |
| `.github/ISSUE_TEMPLATE/ISSUE_TEMPLATE.md`, `bug_report.md`, `feature_request.md`, `PULL_REQUEST_TEMPLATE.md` | 設定 | Markdown / GitHub テンプレート | なし/該当なし | なし/該当なし | 2025-09-18 |
| `Module01/README.md`, `01.EdgeAIFundamentals.md`, `02.RealWorldCaseStudies.md`, `03.PracticalImplementationGuide.md`, `04.EdgeDeployment.md` | ドキュメント | Markdown。例は複数のランタイムにまたがる | 特定されず | 関連するテストは見つかりません | 2025-10-18 |
| `Module02/README.md`, `01.PhiFamily.md`, `02.QwenFamily.md`, `03.GemmaFamily.md`, `04.BitNETFamily.md`, `05.mumodel.md`, `06.phisilica.md` | ドキュメント | Markdown。モデルファミリーの例は複数のランタイムにまたがる | 特定されず | 関連するテストは見つかりません | 2025-10-01 |
| `Module03/README.md`, `01.SLMAdvancedLearning.md`, `02.DeployingSLMinLocalEnv.md`, `03.DeployingSLMinCloud.md` | ドキュメント | Markdown。ローカルおよびクラウドの例 | 特定されず | 関連するテストは見つかりません | 2025-10-24 |
| `Module04/README.md`, `01.Introduce.md`, `02.Llamacpp.md`, `03.MicrosoftOlive.md`, `04.openvino.md`, `05.AppleMLX.md`, `06.workflow-synthesis.md`, `07.QualcommQNN.md` | ドキュメント | Markdown。llama.cpp、Olive、OpenVINO、MLX、QNN | 特定されず | 関連するテストは見つかりません | 2025-10-30 |
| `Module05/README.md`, `01.IntroduceSLMOps.md`, `02.SLMOps-Distillation.md`, `03.SLMOps-Finetuing.md`, `04.SLMOps.Deployment.md` | ドキュメント | Markdown。SLMOps の例 | 特定されず | 関連するテストは見つかりません | 2025-07-21 |
| `Module06/README.md`, `01.IntroduceAgent.md`, `02.FunctionCalling.md`, `03.IntroduceMCP.md` | ドキュメント | Markdown。エージェントおよび MCP の例 | 特定されず | 関連するテストは見つかりません | 2025-10-30 |
| `Module07/README.md`, `aitoolkit.md`, `foundrylocal.md`, `windowdeveloper.md` | ドキュメント | Markdown。AI Toolkit、Foundry Local、Windows | 特定されず | 関連するテストは見つかりません | 2025-10-21 |
| `Module08/README.md`, `Module08/requirements.txt` | ドキュメント / 設定 | Markdown、Python の依存関係 | `Module08/requirements.txt` | 関連するテストは見つかりません | 2026-03-26 |
| `Module08/samples/01/` (`README.md`, `chat_quickstart.py`, `chat_quickstart.ipynb`) | サンプル / ノートブック | Python、Jupyter | `Module08/requirements.txt` 共有 | サンプル固有のテストは見つかりません | 2025-09-23 |
| `Module08/samples/02/` (`README.md`, `sdk_quickstart.py`, `sdk_quickstart.ipynb`) | サンプル / ノートブック | Python、Jupyter | `Module08/requirements.txt` 共有 | サンプル固有のテストは見つかりません | 2025-09-23 |
| `Module08/samples/03/` (`README.md`, `list_and_bench.cmd`, `list_and_bench.sh`) | サンプル | Windows コマンドファイル、シェル | 特定されず | いいえ | 2025-10-01 |
| `Module08/samples/04/` (`README.md`, `app.py`, `chainlit.md`, `.chainlit/config.toml`, `chainlit_app.ipynb`, `open-webui-guide.md`, `webgpu-demo/`) | サンプル / ノートブック / 設定 / ドキュメント | Python、Chainlit、HTML、JavaScript | `Module08/requirements.txt` 共有。WebGPU の依存関係マニフェストは不明確 | サンプル固有のテストは見つかりません | 2025-10-01 |
| `Module08/samples/05/` (`README.md`, `agents/`, `multi_agent_orchestration.ipynb`) | サンプル / ノートブック | Python、Jupyter | `Module08/requirements.txt` 共有 | サンプル固有のテストは見つかりません | 2025-09-24 |
| `Module08/samples/06/` (`README.md`, `router.py`, `model_router.ipynb`) | サンプル / ノートブック | Python、Jupyter | `Module08/requirements.txt` 共有 | サンプル固有のテストは見つかりません | 2025-10-01 |
| `Module08/samples/07/` (`README.md`, `api_client.py`, `examples/basic_usage.py`, `examples/streaming.py`) | サンプル | Python | `Module08/samples/07/requirements.txt` | サンプル固有のテストは見つかりません | 2025-09-23 |
| `Module08/samples/08/` (`README.md`, `electron.js`, `package.json`, `__tests__/external-links.test.js`) | サンプル / 設定 | JavaScript、Node.js、Electron | `Module08/samples/08/package.json` | はい。external-links テスト | 2026-12-12 |
| `Module08/samples/09/` (`README.md`, `agentic_system/`) | サンプル | Python | `Module08/samples/09/requirements.txt` | サンプル固有のテストは見つかりません | 2025-09-23 |
| `Module08/samples/10/` (`README.md`, `examples/basic_tools.py`) | サンプル | Python | `Module08/samples/10/requirements.txt` | サンプル固有のテストは見つかりませんでした | 2025-09-23 |
| `Workshop/samples/session01/` (`chat_bootstrap.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/samples/session02/` (`rag_eval_ragas.py`, `rag_pipeline.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/samples/session03/` (`benchmark_oss_models.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/samples/session04/` (`model_compare.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/samples/session05/` (`agents_orchestrator.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/samples/session06/` (`models_pipeline.py`, `models_router.py`) | サンプル | Python | `Workshop/requirements.txt` 共有 | 共有検証/スモークスクリプト。セッションごとのテストファイルはありません | 2025-10-28 |
| `Workshop/notebooks/session01_chat_bootstrap.ipynb`, `session02_rag_pipeline.ipynb`, `session02_rag_eval_ragas.ipynb`, `session03_benchmark_oss_models.ipynb`, `session04_model_compare.ipynb`, `session05_agents_orchestrator.ipynb`, `session06_models_router.ipynb`, `session06_models_pipeline.ipynb` | ノートブック | Jupyter / Python | `Workshop/requirements.txt` 共有 | 共有スクリプト。ノートブック固有のテストスイートは見つかりませんでした | 2025-11-18 |
| `Workshop/` ガイド/構成 (`Readme.md`、Session01～Session06のガイド、クイックスタート、トラブルシューティング、 `.env.example`, `ENV_CONFIGURATION.md`、クイックリファレンス) | ドキュメント / 構成 | Markdown、環境構成 | `Workshop/requirements.txt` | N/A | 2026-10-10 |
| `Workshop/scripts/` (`lint_markdown_cli.py`, `validate_samples.py`, `test_samples.py`, `export_benchmark_markdown.py`) および `Workshop/tests/smoke.py` | サンプル / 検証スクリプト | Python | `Workshop/requirements.txt` | あり。検証、テスト、スモークスクリプトが存在します | 2025-10-28 |
| `WorkshopForAgentic/README.md`, `md/01.BuildAIAgentWithSLM.md`, `md/02.AIAgentOrchestrationAndWorkflows.md`, `md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md` | ドキュメント | Markdown | 共有 `code/Installations/requirements.txt` コード用 | ドキュメントのテストは見つかりませんでした | 2026-01-04 |
| `WorkshopForAgentic/code/01.BasicAgent/00.BasicAgent-agent.ipynb`, `01.BasicAgent-tools.ipynb`, `02.BasicAgent-reasoning.ipynb`, `03.BasicAgent-websearch.ipynb` | ノートブック | Jupyter / Python | `WorkshopForAgentic/code/Installations/requirements.txt` 共有 | テストは見つかりませんでした | 2026-01-18 |
| `WorkshopForAgentic/code/02.Workflow-MultiAgent/` (`01.AgentDevUI`, `02.WorkflowDevUI`, `03.Application` エージェント/ワークフローモジュールとREADME) | サンプル / 構成 / ドキュメント | Python。UIランタイムはインベントリから確認できません | `WorkshopForAgentic/code/Installations/requirements.txt` 共有。 `.env` 構成ファイルが存在します | テストは見つかりませんでした | 2026-01-18 |
| `WorkshopForAgentic/code/03.GenerationAudio/` (`run_vibe_voice.sh`, `demo.wav`) および `code/Installations/requirements.txt` | サンプル / 構成 | Shellおよびオーディオ成果物。ランタイムは確認できません | `WorkshopForAgentic/code/Installations/requirements.txt` | テストは見つかりませんでした | 2026-01-04 |

個別のレッスンテンプレートフォルダー、専用クイズアプリケーション、リポジトリ内のトリアージ/執筆スキルは見つかりませんでした。翻訳ポリシーはCo-op Translatorによって自動化されています。生成されたルート翻訳ツリーは編集していません。

## フェーズ2：Issueとプルリクエスト

初回のドライランでは、オープンIssueが2件、直近90日間にクローズされたIssueが0件、コミュニティからのオープンPRが4件確認されました (Dependabot PRはありません)。重複Issueは確認されませんでした。初回時点では、すべての項目にラベルも担当者も設定されていませんでした。4件のPRすべてでCLAチェックに合格していましたが、その他の必須チェックは確認できず、GitHubの表示は `UNSTABLE`でした。マージは推奨しませんでした。

### Issue

| # | タイトル | モジュール | カテゴリ / 深刻度 | ステータスと重複 | 実施した対応 |
|---|---|---|---|---|---|
| [#214](https://github.com/microsoft/edgeai-for-beginners/issues/214) | [zh-MO] Module06 Function Callingチュートリアルの壊れた目次と無効なエンタープライズコードを修正 | Module06 | バグ / コンテンツエラー。中 | オープン。重複なし。関連PRあり #215はその後クローズされました | 追加しました `bug` ラベルを付け、承認済みコメントを投稿しました。英語ソースの修正のため、オープンのままにしてください。生成された翻訳は編集しないでください。 |
| [#210](https://github.com/microsoft/edgeai-for-beginners/issues/210) | 提案：Module 04にNXP i.MX 8M Plus向けllama.cppガイドを追加 | Module04 | 機能強化。深刻度N/A | オープン。重複なし。関連PRあり #212 | 追加しました `enhancement` ラベルを付け、承認済みコメントを投稿しました。改訂されたFRDM-i.MX95の範囲についてメンテナーが確認するまで、オープンのままにしてください。 |

### プルリクエスト

| # | タイトル | 種類 | CI / 競合 | リスク | 実施した対応 |
|---|---|---|---|---|---|
| [#215](https://github.com/microsoft/edgeai-for-beginners/pull/215) | [Module06] zh-MO Function Callingチュートリアルを修正し、ソースのコードフェンスを閉じる | コミュニティ | CLA合格。他のチェックは確認できず。競合の報告なし | 生成された翻訳ファイルを変更 | 追加しました `documentation`、承認済みの翻訳ポリシーコメントを投稿し、承認済みとしてクローズしました。 |
| [#213](https://github.com/microsoft/edgeai-for-beginners/pull/213) | [Fix] WorkshopとModule07：壊れた相対リンクを既存ページに向ける | コミュニティ | CLA合格。他のチェックは確認できず。競合の報告なし | 生成ポリシーが不明瞭な、ネストされた翻訳パスを含む | 追加しました `documentation` メンテナーの確認待ちとして、承認済みの保留コメントを投稿しました。 |
| [#212](https://github.com/microsoft/edgeai-for-beginners/pull/212) | ドキュメント(module04): FRDM-i.MX95ラボを追加 | コミュニティ | CLA合格。他のチェックは確認できず。競合の報告なし | 新しいハードウェア固有ラボ。解決が必要なレビュー項目が2点ありました | 追加しました `documentation` 承認済みの変更要求レビューを提出しました。 |
| [#211](https://github.com/microsoft/edgeai-for-beginners/pull/211) | [Module06] MCPメモリとドキュメント検索のリファレンスを追加 | コミュニティ | CLA合格。他のチェックは確認できず。競合の報告なし | ベンダー固有のリソースの中立性をレビューする必要があります | 追加しました `documentation` 承認済みの保留コメントを投稿しました。 |

PRはマージされませんでした。追加のIssue/PRクローズは本レポートによる提案です。

## フェーズ3：コンテンツに関する調査結果と変更

### 実施した変更

- 英語ソースのFoundry Local CLIの例とリンターを更新しました。リンターは、ドキュメントに記載されたものを拒否しなくなりました `foundry model info`, `download`および `unload` コマンド。正しい例を復元しました。エンドポイントの説明では、次の場所から報告されたエンドポイントを使用します `foundry server status`.
- 選択したModule08およびWorkshopの例から、固定ポートへのフォールバックを削除しました。手動でエンドポイントを指定する必要がある場合、サンプルはポートを暗黙に仮定せず、学習者に設定を求めるようになりました。
- Module02のGemma、Qwen、Phi系、Phi Silicaの名称、サイズ、ライセンス、コンテキスト、パフォーマンス、APIに関する主張を修正または明確化しました。
- 根拠のない、または出典のないパフォーマンスやビジネスへの影響に関する数値を概要から削除し、コース所要時間の説明を整合させました。Module08のセッション見積もりは合計28～38時間で、サンプル作業の時間は重複します。
- Workshopの検証スクリプトの不具合を修正し、ローカル環境、認証情報、モデルキャッシュ向けの除外パターンを追加しました。
- Module08のチャットアプリケーションのChainlit要件を2.12.0に更新しました。静的なソースレビューでは、変更されたMCP構成パスの使用は見つかりませんでした。
- Module08およびWorkshopのPythonサンプルとノートブックをFoundry Local SDK 2.5.0に移行しました。このバージョンでは、デフォルトで `foundry_local_sdk` パッケージとインプロセス推論が使用されます。OpenAIの要件を整合させ、バインドされたURLを使う前にオプションのWebサービスを明示的に起動し、HTTPリクエストでは解決済みのモデルIDを使い、リクエスト失敗を明示し、Workshopのsession06ルーターのインポートパスを修正しました。
- 廃止されたGitHub Modelsのウォークスルーを、Microsoft Foundryプロジェクト/クライアントの使用方法とデプロイ名のプレースホルダーに置き換えました。サンプルでは、正確なGAモデルの/バージョン/提供/リージョンのライフサイクルを確認する必要があります。後の廃止日を、より後の非推奨化日の証拠として扱ってはいません。
- 公式タグページに照らして実行可能なOllamaタグを更新し、ホスト型Phi-4 Managed Computeの提供はクラウドモデルの提供終了より前に終了するという警告を追加しました。ローカルの/オープンウェイトの提供状況は、クラウドでの提供終了とは別に扱います。
- Chainlitで全インターフェイスにバインドすることは、ネットワーク制御が必要なデプロイ構成であると明確にしました。
- Module07、Workshop、WorkshopForAgenticの英語ガイドにある古い相対リンクを修正しました。
- 宣言されているSDKとパッケージを公式の [PyPI](https://pypi.org/) メタデータおよび [Foundry Local v2.5.0のリリース](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) （2026-12-13）に照らして再確認しました。Foundry Local SDK 2.5.0は (最新リリースで、引き続きAlphaに分類されています)。OpenAI Python 3.68.0、RAGAS 0.4.4、Chainlit 2.12.0は現行です。Workshopの固定バージョンは、Python 3.11をサポートする最新リリース、すなわちdatasets 5.2.0、NumPy 2.4.6、pandas 3.1.2、scikit-learn 1.9.1、Rich 15.0.0を使用するようになりました。NumPy 2.5とscikit-learn 1.10にはPython 3.12が必要です。Module08は `requests` 現在2.34.2です。
- Session 2のRAGASサンプルとノートブックを `ragas.metrics.collections` を使うように移行しました `llm_factory`。これは、RAGAS 0.4.4で `ragas.metrics` インスタンスがv1.0で削除予定として非推奨になったためです。サンプル10のスニペットをLangChain 1.xに更新し、 `create_agent` Semantic Kernelの `async_client` およびキーワード `kernel.invoke` 引数に対応させました。非推奨の `asyncio` PyPIバックポートをサンプル09と/10から削除し、未使用の `langchain-community` 依存関係をサンプル10から削除しました。

### 引き続き対応が必要な重大な調査結果

これらは静的解析による調査結果です。すべての外部ソースにアクセスできたわけではなく、不確かな主張にはその旨を記しています。

| 領域 | 調査結果 | 深刻度 | 状態 / 根拠 |
|---|---|---|---|
| Foundry Local SDK | SDK 2.5.0では `foundry_local_sdk`を使用し、 `openai>=2.24.0`でオプションのWebサービスを構成します `Configuration.WebService`。バインドされたURLを読み取る前に、そのサービスを明示的に起動する必要があります。また、HTTP推論ではカタログのエイリアスではなく、解決済みのモデルバリアントIDが必要です。古いコードではレガシーのインポートと固定バージョンを使用していました。サンプル05と/06では404を抑制し、正常終了していました。 | 高 | SDKの移行、依存関係の整合、 `WebService` 構成、明示的な起動、リクエスト失敗の可視化、ルーターパスの修正を実装しました。 [タグ付けされたSDK 2.5.0の構成ソースで](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/src/foundry_local_sdk/configuration.py) コンストラクターを確認しました。先行PRのhead `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c` におけるWindowsでの検証で移行に関する問題を確認しました。 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` で範囲を限定してWindows上で再検証し、ヘルパーとサンプルのフローが修正されたことを確認しました。残るランタイム上の制約についてはフェーズ4を参照してください。 |
| Electronサンプル08 | `electron-builder@28.3.2` はnpmメタデータに存在せず、 `package-lock.json` が欠落しており、READMEの/スクリプトはサンプルディレクトリに存在しないパスを参照しています。 | 高 | 未解決。 `npm ci` ロックファイルがないため続行できません。依存関係のインストールも/ビルドも実行できませんでした。 |
| WorkshopForAgentic | 複数のサンプルで古いMicrosoft Agent Framework APIや旧式のOllamaクライアントパラメーターが使われており、パッケージのバージョンとランタイム要件にも一貫性がありません。 | 高 | 未解決。パッケージのインストールとエンドツーエンドのOllama/DevUIテストは実施できませんでした。 |
| Module01 | 静的レビューにより、古い、またはサポートされていないPyTorchの量子化、DirectML、OpenVINO、TensorRT、Qualcomm、Windows APIのスニペットが見つかりました。 | 中～高 | 未解決。一部の主張についてベンダーのドキュメントにアクセスできませんでした。レビューの根拠と確信度は、ソース監査ノートに記録されています。 |
| Module04 | Olive、OpenVINO、MLX、Qualcomm QNNのレッスンには、非推奨またはサポートされていないコマンド、フラグ、パッケージの追加機能、APIが含まれています。 | 高 | 未解決。最新のドキュメントと依存関係をすべて入手または実行することはできませんでした。 |
| Module05 | Azure ML の例ではサポートされていない `DistillationJob` 構築パターンが使用されていました。ほかの Olive コマンドと構成も確認が必要です。 | 中～高 | Azure ML のサンプルを、文書化された SDK v2 `distillation()` API とモデルのプレースホルダーに置き換えました。ライフサイクルポリシーに照らして正確なオファーを確認できなかったためです。Olive のファインチューニングと auto-opt のコマンドパターンは、 [Olive 0.12.0 CLI のドキュメント](https://microsoft.github.io/Olive/0.12.0/how-to/cli/cli-finetune.html)に合致しています。その他のカスタム構成とデータセットの詳細は未検証です。Azure ジョブも Olive の実行も行っていません。 |
| Module06 | 一部の Agent Framework/MCP の例とトランスポートに関する用語は、引き続き確認が必要です。厳格な非推奨化までの猶予期間を満たすことが確認されたクラウド候補はありません。 | 高 | Foundry Local SDK の例を更新し、DashScope のモデルはプレースホルダーのままにしました。MCP の/バージョンと、Agent Framework に関する残りの主張は引き続き検証が必要です。 |
| リンクとソース | ローカルパスの検証では、Markdown 内部リンク312件と/ノートブックリンク、およびローカル画像パス7件を確認しました。相対リンクの修正後、リンク切れはありませんでした。ネットワーク制限により、見出しフラグメントの検証と、多数の Learn、Hugging Face、Ollama、ベンダー、MCP URL の信頼できる確認は未完了です。 | いいえ/はい | ホストにアクセスできないことから404と推測しないでください。ソースにアクセスできるネットワーク環境から、外部リンクと見出しフラグメントを再確認してください。 |

修正によって、すべてのスニペットやランタイムが最新であることが証明されたわけではありません。以下の表では、クラウドの提供終了に関する確約と、ローカルの/オープンモデルカタログでの提供状況を分けています。提供終了日が記載されていないことは、提供が継続する保証ではありません。

## モデルの一覧とライフサイクル

英語ドキュメント、サンプル、ノートブック、構成を対象に、2026-12-12に一覧を確認しました。8か月後のクラウド利用期限は2027-08-12です。これより前の提供終了日が発表されている、ホスト型の Phi-4 Managed Compute オファーは、新規のクラウドデプロイには推奨しません。その他のクラウドの例では、選定済みモデル ID ではなくデプロイ用プレースホルダーを使用しています。以下に挙げる、実行可能な Foundry Local エイリアスについても、最新のカタログスナップショットを確認しました。カタログに掲載されていることは、そのスナップショットでの提供を示すものであり、8か月間のライフサイクルを保証するものではありません。

| 残っているモデル名、エイリアス、ID | プロバイダーと用途 | 2026-12-12時点の提供状況の根拠 | ライフサイクルと判断 |
|---|---|---|---|
| `Phi-4`, `Phi-4-mini-instruct`, `Phi-4-multimodal-instruct`, `Phi-4-reasoning` | Microsoft Foundry Managed Compute オファー。ローカルの/オープンウェイトモデルファミリーとしても言及 | [Microsoft Foundry の提供終了スケジュール](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)を2026-12-12に確認。レッスンではホスト型オファーとローカルウェイトを区別しています | 4つのホスト型オファーは、期限より前の2027-01-17に提供終了予定と記載されています。この日付はローカルの/オープンウェイトのコピーには適用されません。これらのホスト型オファーを新規クラウドデプロイに選択しないでください。 |
| `your-deployment-name` (以前の `gpt-4` 例を含む)。Foundry プロジェクトのエンドポイントと、OpenAI 互換のリソースエンドポイント | Microsoft Foundry のクラウドの例 | 最新の Foundry プロジェクト/クライアントと OpenAI 互換エンドポイントのガイダンスは、 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)で2026-12-12に確認しました | プレースホルダーのみで、クラウドモデル ID は選択されていません。厳格な非推奨化期限は確認済みですが、2027-08-12まで非推奨にならない条件を満たす正確な GA オファーは確認できませんでした。GitHub Models は2026-07-30に提供終了しました。実行可能な GitHub Models ID は残っていません。 |
| `DASHSCOPE_MODEL` を含む `qwen_dashscope` プロバイダー | Alibaba Cloud Model Studio/Module06 の DashScope の例 | プロバイダー構成は残していますが、具体的なモデル ID はハードコードしていません。詳しくは、 [Alibaba Cloud Model Studio の非推奨化スケジュール](https://www.alibabacloud.com/help/en/model-studio/model-depreciation)を2026-12-12に確認してください | 特定のモデルは検証も選択もしていません。2027-08-12より前に正確なモデルが非推奨化されないことを示す、プロバイダーの明示的なライフサイクル情報が必要です。提供終了日がそれより後というだけでは不十分です。クラウド呼び出しは行っていません。 |
| Foundry Local エイリアス： `qwen3-0.6b`, `qwen3-1.7b`, `phi-4-mini`, `phi-3.5-mini`, `qwen2.5-0.5b`, `qwen2.5-1.5b`, `qwen2.5-7b`, `qwen2.5-14b`, `qwen2.5-coder-0.5b`, `qwen2.5-coder-7b`, `gpt-oss-20b`, `deepseek-r1-7b`, `mistral-7b-v0.2`。解決されたバリアント `qwen3-0.6b-generic-cpu:4` | Microsoft Foundry Local SDK/CLI、ローカル推論の例 | 実行可能なすべてのエイリアスを、 [Foundry Local on Azure Local のカタログスナップショット](https://github.com/Azure-Samples/foundry-local-model-catalog/blob/87fb51b3926b4e5c41520bfbc3419972cf91a228/MODEL_CATALOG.md)内の、アーカイブされていないチャット補完アーティファクトと照合しました。スナップショットの日付は2026-12-09です (219件のエントリ)。Windows SDK 2.5.0 ランタイムでは、独立して51モデルが一覧表示され、 `qwen3-0.6b` に解決されました `qwen3-0.6b-generic-cpu:4`。その他のエイリアスは、そのデスクトップランタイムで個別に照会していません。 | Azure Local のスナップショットで確認できるのはカタログエントリであり、すべてのデバイスでのデスクトップ SDK の利用可能性ではありません。モデルごとの公開された提供終了スケジュールや8か月間の保証は見つかりませんでした。説明文だけに登場する名前には、 `Phi-4`、単独の `deepseek-r1`、および `llama-3.2`; `phi-4-mini-cpu` があります。これは否定例としてのみ登場します。これらは実行可能な Foundry Local エイリアスとして文書化されていません。 |
| Ollama のローカルタグ： `phi4-mini:3.8b`, `phi4-mini:3.8b-fp16`, `phi4-mini:3.8b-q8_0`, `phi4-mini:3.8b-q4_K_M`, `phi3.5:3.8b-mini-instruct-q5_K_M`, `qwen2.5:3b`, `qwen2.5:0.5b-instruct-q5_0`, `qwen2.5:7b-instruct-q4_K_M`, `nomic-embed-text:latest`, `llama3.2:1b-instruct-q4_K_M`, `llama3.2:3b-instruct-q4_K_M`, `codellama:7b-code-q4_K_M`, `codegemma:7b-code-q4_K_M`, `llama3.1:8b-instruct-q4_K_M`, `tinyllama:1.1b-chat-v0.6-q4_K_M`, `qwen3:8b`。説明文中の/例の名前には `phi3`, `gemma3`, `llama3`, `mistral`、および `codellama` | が含まれます。Ollama のローカルモデルは Modules03/～06 と WorkshopForAgentic にあります | 公式の [Ollama タグページ](https://ollama.com/library) を2026-12-12に確認し、TinyLlama の正確なタグを、現在掲載されているタグに修正しました。Linux の検証環境からページを直接取得することはできませんでした。 | Ollama の [モデルのライフサイクルに関するガイダンス](https://docs.ollama.com/cloud/model-lifecycle)を2026-12-12に確認しました。クラウドの提供終了はローカルモデルに影響しないとされ、予定されているクラウドの提供終了は記載されていません。タグごとの提供終了日は公開されていません。現在ライブラリに掲載されていることは、ライフサイクルの保証ではありません。 |
| カスタム Ollama Modelfile 名： `enterprise-assistant`, `enterprise-model`, `production-model`, `phi4-mini-reasoning`, `phi4-mini-coder`, `phi4-mini-fc:3.8b-fp16` | ユーザーが作成したローカル名であり、上流のモデル ID ではありません | 英語の例にあるローカル Modelfile から作成 | ユーザー作成名には上流モデルの提供終了日は適用されません。基盤となるモデルとソースを個別に確認してください。 |
| Hugging Face/のオープンウェイト ID： `microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`, `microsoft/Phi-3.5-mini-instruct`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `Qwen/Qwen2.5-Coder-7B-Instruct`, `Qwen/Qwen2.5-Math-7B-Instruct`, `google/gemma-3-4b-it`, `google/gemma-3n-E2B-it`, `google/gemma-3-8b-it`, `microsoft/bitnet-b1.58-2B-4T`, `meta-llama/Llama-3.2-1B-Instruct`, `meta-llama/Llama-3.2-3B-Instruct`, `meta-llama/Llama-3.1-405B-Instruct`, `deepseek-ai/DeepSeek-V3`, `microsoft/DialoGPT-small`, `microsoft/DialoGPT-medium`, `mlx-community/Mistral-7B-Instruct-v0.3-4bit`, `mistralai/Mistral-7B-Instruct-v0.2`, `mistralai/Mistral-7B-v0.1`, `mlx-community/CodeLlama-7b-Instruct-hf-4bit`, `mlx-community/Phi-3-mini-4k-instruct-4bit`, `qwen/Qwen-7B-Chat`, `vibevoice/VibeVoice-7B`, `sentence-transformers/all-MiniLM-L6-v2`、および `mnist-12` ONNX モデル | Modules02～06、Module08、Workshop、WorkshopForAgentic のローカル/セルフホストまたはブラウザーの例 | リポジトリではこれらの ID を参照しています。公式の [Hugging Face モデルカード](https://huggingface.co/models) と、リンク先の個別カードは、アクセス可能なものについて2026-12-12に確認しました。一部のモデルホストには直接アクセスできませんでした。 | 引用したモデルカードのメタデータには、公開された提供終了日は見つかりませんでした。利用時に提供状況を確認する必要があります。これは8か月間の保証を示すものではありません。 `vibevoice/VibeVoice-7B` は引き続きこのブランチで参照されています。積み上げ PR #230 で、そのラボのパスを公式のものに置き換えます `microsoft/VibeVoice-Realtime-0.5B`. |

ファミリー名としての説明、否定例、またはユーザー指定のカスタム Ollama Modelfile 名としてのみ登場するモデル名は、選択済みデプロイとして扱っていません。クラウドモデルの推論テストは行っておらず、クラウド認証が利用可能かどうかも確認していません。

### クラウドのライフサイクル期限の確認

公式の [Microsoft の提供終了スケジュール](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) では、非推奨化フィールドと提供終了日を区別しています。候補の `gpt-4.1-nano` バージョン `2025-04-14` は [Foundry モデルカタログ](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)で GA と記載されており、 [リージョン別の提供状況表](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) には East US 2 で Global Standard が利用可能と記載されています。そのライフサイクル欄では、非推奨化は **“2027-04-14より前には行われない”** とされ、提供終了日は **2028-04-13**. 提供終了日は期限より後ですが、公開されている最も早い非推奨化日は期限より前です。したがって、この候補では2027-08-12までモデルが非推奨化されないことを証明できません。ユーザーが確認したポリシーに従い、選択しません。デプロイ名と/リソース設定はプレースホルダーのままです。

一方、 [提供終了スケジュール](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) では、 `gpt-oss-120b` バージョン `1` は GA で、提供終了日は2027-09-15と記載されていますが、 [Microsoft Foundry モデルカタログ](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) ではオファーを Preview としています。これらの公式ページでライフサイクルの状態が一致しないため、推奨対象から除外します。

### Foundry Local エイリアスのカタログ照合

2026-12-09の Azure Local カタログスナップショットには、英語ソースの一覧にある、実行可能な13個すべての Foundry Local エイリアスについて、現在の CPU チャット補完アーティファクトが含まれています。このスナップショットはレジストリであり、/Foundry Local on Azure Local のカタログ参照です。すべてのアーティファクトが、すべての Foundry Local SDK 2.5.0 デスクトップデバイスに存在するという保証ではありません。実際のランタイムでの提供状況はハードウェアと/カタログに依存します。

| 実行可能なエイリアス | 掲載されている CPU モデルのバリアント |
|---|---|
| `qwen3-0.6b` | `qwen3-0.6b-generic-cpu:4` |
| `qwen3-1.7b` | `qwen3-1.7b-generic-cpu:2` |
| `phi-4-mini` | `Phi-4-mini-instruct-generic-cpu:5` |
| `phi-3.5-mini` | `Phi-3.5-mini-instruct-generic-cpu:2` |
| `qwen2.5-0.5b` | `qwen2.5-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-1.5b` | `qwen2.5-1.5b-instruct-generic-cpu:4` |
| `qwen2.5-7b` | `qwen2.5-7b-instruct-generic-cpu:4` |
| `qwen2.5-14b` | `qwen2.5-14b-instruct-generic-cpu:4` |
| `qwen2.5-coder-0.5b` | `qwen2.5-coder-0.5b-instruct-generic-cpu:4` |
| `qwen2.5-coder-7b` | `qwen2.5-coder-7b-instruct-generic-cpu:4` |
| `gpt-oss-20b` | `gpt-oss-20b-generic-cpu:1` |
| `deepseek-r1-7b` | `deepseek-r1-distill-qwen-7b-generic-cpu:4` |
| `mistral-7b-v0.2` | `mistralai-Mistral-7B-Instruct-v0-2-generic-cpu:3` |

## フェーズ4：サンプルとノートブックの検証

ステータスは、静的検証と実際のランタイムテストを区別します。 `🔒` は、必要なローカルサービス、資格情報、ハードウェア、またはプラットフォームが原因で、ランタイム検証が阻まれたことを意味します。 `❌` は、文書化されたクリーンインストールでの/ビルドを現在完了できないことを意味します。

Windows でのノートブック実行には、分離プロセスと明示的な環境設定を使用しました。分離インストール後、ノートブック内のパッケージインストールセルはスキップしました。検証ツールは、保存済みの Foundry 設定や既定のモデルキャッシュを変更していません。

| サンプルまたはノートブックのグループ | ステータス | コマンド/根拠と制限事項 |
|---|---|---|
| Module07 のプラットフォーム例 | 🔒 プラットフォーム検証が必要 | このチェックアウトではドキュメントのみで、ビルド対象の Windows プロジェクトは見つかりませんでした。Windows ML の/Phi Silica を Linux 上で実行することはできませんでした。 |
| Module08 サンプル 01 | ✅ 対象を絞った成功・失敗パスに合格。ノートブックは保留中 | 正確な Windows のヘッド上で `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`対象を絞った HTTP 200 推論と、構造化された 404 の処理が正常に終了しました。ノートブックには引き続き、構成済みの HTTP エンドポイントが必要です。 |
| Module08 サンプル 02 | ✅ ソースの既定のストリーミングケースに合格。サンプル全体は保留中 | 正確なソースリビジョン上で `8c8920e222565fbb460c7a77aeffbb75e7e34f65`元のストリーミングパスでは、ソースで追加された `max_tokens=512` スイッチを使用し、 `/no_think` 565文字の表示可能なコンテンツが返されました。 `finish_reason=stop`警告はなく、終了コードは0でした。以前の `f2c75e...` 空の/長さの結果も以下に記録していますが、原因は推測していません。サンプル全体やノートブック全体に合格したとは主張していません。 |
| Module08 サンプル 03 | ✅ ベンチマークの実行が完了 | 正確なヘッド上で要求された Windows チェックにより、 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd` ベンチマークの処理が完了しました。より広範な検出結果やモデルのライフサイクルについては主張していません。 |
| Module08 サンプル 04 | 🔒 パッケージ入手不可による阻害要因 | Chainlit は 2.12.0 に更新されましたが、その `literalai` 依存関係を隔離された検証環境にインストールできませんでした。更新された SDK 統合は、クリーンインストールも実行時チェックも行われていません。 |
| Module08 サンプル 05 | ✅ 対象を絞った成功・失敗経路のテストに合格 | 正確な Windows ヘッドで `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`、対象とした HTTP 200 と構造化された 404 のケースは正常に終了しました。それ以前の 3 回呼び出しによる推論も成功しています。ノートブック全体を実行したとは主張していません。 |
| Module08 サンプル 06 | ✅ 対象を絞った成功・失敗経路のテストに合格。ノートブックは未実施 | 正確な Windows ヘッドで `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`、対象とした HTTP 200 と構造化された 404 のケースは正常に終了しました。ノートブックの分離ガードは、引き続きハーネス上の制約です。 |
| Module08 サンプル 07 | 🔒 パッケージ入手不可による阻害要因 | 要件を SDK 2.5.0 に合わせましたが、検証環境への依存関係のインストールが阻まれたため、直接の API 呼び出し、ストリーミング、SDK 呼び出しはテストしていません。 |
| Module08 サンプル 08 (Electron) | 🔒 未実行。クリーンインストール未検証 | JavaScript SDK 2.0.0/、ランタイム 2.5.0 のガイダンスとコードを更新しました。Node/npm のインストールと実行時チェックは許可されていません。欠落している `package-lock.json` ため、再現可能なクリーンインストールは依然としてできず、Electron ビルダーのマニフェストの問題も未解決です。 |
| Module08 サンプル 09 | ❌ 不完全な agentic_system パッケージが原因でブロック | Windows の `f55fc4844a2d2b516176afbae08904bfebb9746c`では、SDK/の OpenAI インポートには成功しましたが、サンプルは `agentic_system.base_agent`が見つからず停止しました。チェックアウト済みのパッケージには、オーケストレーターがインポートする他のモジュールもありません。これはより広範な実装が必要な問題であり、SDK の不具合としては扱っていません。 |
| Module08 サンプル 10 | ✅ 対象を絞った成功・失敗経路のテストに合格 | 正確な Windows ヘッドで `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`、ツールは HTTP 200 でテキストを返し、構造化された 404 エラーも返しました。どちらのサブプロセスも正常に終了しました。 |
| Workshop Python セッション 01～06 (8 個のスクリプト) | ⚠️ 選択したケースのみ。スクリプト全体の/ノートブックテストは未実施 | では、session01 の標準 `f2c75e...`ストリーミングは 442/503 文字を返し、session05 のリサーチ/最終出力は 25/25 文字、session06 のパイプライン計画/ステップの/最終出力は 236/171 文字で、いずれも/82/175/161/で終わりました。保持モデルを使ったルーターの要約は 131 文字で、 `stop`が表示され、切り捨て警告も表示されました。正確なソースリビジョン `finish_reason=length` では、元のルーター要約経路は、 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`付きで 785 文字を表示し、ソースで追加された `max_tokens=512`では警告なしで終了コード 0 でした。以前の session01 の結果については、推論予算が原因だったことだけが直接測定されています。以前のルーターの長さに関する結果については、原因を推測していません。未キャッシュの経路は呼び出していません。Session02 の RAG 評価 `/no_think`, `finish_reason=stop`推論は/が見つからず引き続きブロックされています。一方、RAGAS 0.4.4 のインストールは成功し、隔離された Python 3.12 環境で `sentence_transformers`および API インポートの互換性が確認されました。 `pip check` Module08 ノートブック |
| 5 件を試行 (⚠️ 静的チェックのみ。更新後ヘッドでの実行なし) | 先行ヘッドで | ヘッドレスで `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`13 個のノートブックを試しましたが、エンドツーエンドで完了したものはありませんでした。最初に発生した失敗は `nbconvert` 、Chainlit、レガシー SDK のインポート、またはテストハーネスのガードによるものでした。ノートブックはその後移行され、構文チェックも済んでいますが、現在のヘッドでの推論や完全な実行は実証されていません。 `BASE_URL`Workshop ノートブック |
| 選択したセルと、session04 の対象を絞ったチェック (⚠️ 選択したセットアップチェックのみ。ノートブック全体の実行なし) | 以前の選択的なセットアップチェックと session04 の修正は、以下に記録されています。正確な Windows ヘッドでは | 、session04 ノートブックの対象を絞ったセットアップと、実際の空でない推論結果を確認しました。ノートブック全体を実行したとは主張していません。Session06 ルーターの未キャッシュのコード `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`分類モデルは、ダウンロードガードにより引き続きブロックされています。/WorkshopForAgentic Act 1 ノートブック |
| 🔒 未実行 (4) | 静的な構文チェックには合格しました。Windows の先行チェックでは最初のコードセルを起動しましたが、依存関係の不足で停止しました。Ollama モデルのダウンロードと現在の Agent Framework の動作は検証していません。 | WorkshopForAgentic Acts 2～3 |
| 🔒 Ollama が必要 | Agent Framework / オーディオランタイム / Python のコンパイルには成功しましたが、ワークフロー、DevUI、音声生成、人間による承認ゲートは実行していません。静的レビューで API の使用方法に互換性がないことが判明しました。 | Modules 03～06 のインラインコード |
| 🔒 未実行 | Markdown のスニペットを静的にレビューしただけです。専用の実行可能なテストハーネスは見つかりませんでした。 | Windows 実行時の証拠 |

### 最初の Windows チェックは、固定された先行 PR ヘッド

で実施しました。環境は Windows、Python `f166b3b64beaa85dedb65a3b9a3702e1fd00e16c`を使用し、Foundry Local SDK **3.13.14**, 、OpenAI SDK **2.5.0**, 、CLI の読み取り専用検査を行いました。 **3.65.0**, CLI のヘルプで確認したのは **0.14.0**. と `model info`, `model download`であり、コマンドの実行ではありません。 `model unload`モックを使用したユーティリティテスト 2 件 **2/その**, 静的バリデーター 8 件 **8/、53 個の Python ファイルに対する AST チェック**, 、17 個のノートブックに対する構文チェック **に合格しました。別途実施したヘッドレス**, では、13 個のノートブックを試しましたが、エンドツーエンドで完了したものはありませんでした。表には上記の阻害要因を記載しています。Foundry Local SDK 2.5.0 のスモークテストでは、プロセス内チャットの **ストリーミングと localhost HTTP チャットの** SSE がエイリアス `nbconvert` で成功し、/に解決されました。593 MB、CPU、非推奨扱いではありません。このランタイムカタログには 51 個のモデルが掲載されていました。/SDK 2.5.0 には `qwen3-0.6b`が必要です。Workshop の古い OpenAI のバージョン固定と、サンプル固有の古い SDK のバージョン固定には互換性がありませんでしたが、現在は整合されています。アプリ、キャッシュ、ログのパスは分離されており、保存済みの Foundry 設定とデフォルトのキャッシュは変更されていません。 `qwen3-0.6b-generic-cpu:4` (PR ヘッド)で別途行った Windows チェックでは、元の Module08 サンプル 01 `openai>=2.24.0`06 の HTTP 200 推論が以前確認されていました。同じ先行ヘッドでは、sample02 がストリーミング HTTP 200 を受け取りました。正確な実行時テスト済みヘッド

では、Module08 サンプル 01 `f55fc4844a2d2b516176afbae08904bfebb9746c` 10 の成功ケースと構造化された 404 ケースが正常に終了し、sample03 のベンチマークも完了しました。Sample02 は HTTP 200 を受け取りましたが、応答文字数は 0 と表示されました。その後の再試行では内容が 247 文字返り、/05/で終了しました。原因は確認されていません。同じヘッドでは、Workshop の session03 のベンチマーク実行、session04 の同一モデルによる制御比較、共有ヘルパーが成功しました。Session01 の標準 `ee9ac9d209f378f97c4fac184750bc6a25f20ccd`ストリーミング、session05 の最終出力、session06 パイプラインの 3 番目の/05/06/最終出力、および保持モデルを使ったルーターの要約は、HTTP 200 にもかかわらず文字数が 0 と表示されました。別の診断では、Workshop session01 の標準応答で、120 個の完了トークンのうち 119 個が推論に使われ、内容は 0 だったことが直接測定されました。ストリーミングされたトークン使用量は取得できませんでした。 `finish_reason=length`Qwen3-0.6B のモデルカード/にはソフトスイッチとして記載されています。この証拠が適用を裏付けるのは session01 のみです。/ソースリビジョン [での範囲を限定した再テストでは、5 つのプロセスを実行し、プロセス障害やタイムアウトなしで HTTP 200 の応答を 11 件受け取りました。Module08 sample02 のストリーミングは、引き続き](https://huggingface.co/Qwen/Qwen3-0.6B) で表示内容が 0 でした。空応答の上限到達警告も表示されました。Workshop session01 の標準 `/no_think` ストリーミングは 442

503 文字の内容を返し、 `f2c75e2583fb8b0d36c9f69ba9246ad3f352c6db` と `finish_reason=length`の両方がソースで指定されたプロンプトに含まれていました。Workshop session05 のリサーチ/最終出力は 25/25 文字でした。session06 のパイプライン計画、ステップ 1～3、最終出力は 236 `finish_reason=stop` 171 文字で、いずれも `/no_think` で終わりました。以前の session05 とパイプラインの空出力は、今回選択したケースでは再現されませんでした。保持モデルを使ったルーターの要約は 131 文字で、/で終わり、切り捨て警告が表示されました。/デモのプレビューには 100 文字が表示されます。/82/175/161/これらは対象を絞ったソースフローのチェックであり、サンプルやノートブック全体の実行ではありません。sample02 やルーターの出力について原因を推測していません。未キャッシュのルーター経路は呼び出していません。session02 の依存関係による阻害要因と、session04 の対象を絞ったノートブックの結果に変更はありません。 `stop`正確なソースリビジョン `length`では、Windows セッションで要求された元ソースのデフォルト経路のみを 2 つ実行し、各フローで HTTP 200 のリクエストを 1 件ずつ送信しました。Module08 sample02 のストリーミングでは (とソースで追加された)スイッチを使用し、表示文字数 565 で返され、

で終了しました。警告は表示されず、終了コードは 0 でした。Workshop session06 のルーターは、 `8c8920e222565fbb460c7a77aeffbb75e7e34f65`にある変更されていないソースプロンプトと、同じくソースで設定されたオプションを使用しました。表示文字数 785 で返され、 `max_tokens=512` デモのプレビューには 100 文字が表示されます。 `/no_think` で終了しました。警告は表示されず、終了コードは 0 でした。ハーネスによるプロンプト `finish_reason=stop`オプションの上書き、追加フロー、再試行、失敗、タイムアウトはありませんでした。この結果は、以前の切り捨ての原因やサンプル・ `__main__.tests[1]`ノートブック全体の成功を示すものではなく、これら 2 つのデフォルト経路を検証するものです。Windows セッションの報告によると、両方のモデルがアンロードされ、両方のマネージャーが閉じられ、所有していたサービスが両方とも停止し、プライベートな Python プロセスは残っていません。アプリケーションの一時的な (ログ)メタデータの状態も削除されました。このセッションではインストール、ダウンロード、ソースや GitHub の変更、保存済み設定や `stop`デフォルトのキャッシュへの変更は行われていません。/Windows での範囲を限定した再検証を/実施し、/を使用したヘルパーの初期化成功を確認しました。Workshop の session01/06 パイプラインでは実際の HTTP 200 推論に成功し、session01 はストリーミングを行いました。Session02 は/が見つからず、引き続きブロックされています。Session06 ルーターの一般的な要約には保持モデルを使用しましたが、選択した未キャッシュの専用モデルはダウンロードガードにより拒否されました。エンドポイントポリシーの直接テスト 7 件に合格しました。

リモート HTTP は拒否、HTTPS は構文上受け入れられ、ループバック HTTP は許可されました。 `e9febb0fe11e78186cc88ca80d44ff93ebb75acc` リモートエンドポイントへのリクエストは行っていません。Module08 sample05 の HTTP 404 は現在、非ゼロで終了します。sample10 の HTTP 200 と構造化された 404 のプローブはどちらも、atexit 例外なしで正常に終了しました。このヘッドで選択した 8 件のノートブックセットアップチェックは、ノートブック全体の実行ではありません。結果は上記に記録されています。正確な現在のヘッド `Configuration.WebService(urls=...)`では、元の session04 のセル 7/03/04/05/15 が `sentence_transformers`を通過し、返されたクライアントをバインドした状態でエンドポイントのセットアップが完了しました。ノートブックの元の (を通した範囲を限定したアサーションでは、保持モデルのバリアントを使用し、HTTP 200、空でない挨拶文、合計 28 トークンが確認されました。この対象を絞った成功は、ノートブック全体の実行を意味するものではなく、残る阻害要因も解消しません。所有するすべてのリソースを停止し、)閉じてアンロードしました。プライベートな Python プロセスは残っていません。一時的な SDK `d51dcacfb0b8af01ca208cfc5aa2dfa316745c22`Jupyter の状態をクリーンアップしました。インストール、モデルのダウンロード、ソースや/9/13/公開情報の変更、保存済み設定や `nbconvert`デフォルトのキャッシュへの変更はありません。 `run()` 追加の検証：/静的 JSON/コードセル構文チェック：17 個のノートブックと通常の Python コードセル 148 個。IPython マジックは AST 解析から除外しました。/: 合格。依存関係のインストールや Electron のテストに代わるものではありません。/: Markdown ファイル 97 件を対象に合格。Workshop のテストスイートは合格しました。

Workshop サンプルの検証に合格

- 変更したサンプルの/ノートブックコードは、Python のコンパイル、ノートブック JSON の解析、変更したコードセルの構文チェックに合格しました。
- `node --check Module08/samples/08/electron.js`正確なソースでの再テスト
- `python Workshop/scripts/lint_markdown_cli.py --verbose`により、ソースで設定された Qwen3 オプションを使用した 2 つのデフォルト経路で、空でないテキストが返ることが確認されました。この結果は、以前の切り捨ての原因や、サンプル・ **12/12**; ノートブックの完了を示すものではありません。 **8/8**. 以前のパッケージ入手不可による阻害要因のため、Workshop の依存関係一式のインストールは引き続き未検証です。Python 3.12 では、RAGAS 0.4.4 とその依存関係のみを対象とした隔離インストールに成功し、/およびサンプルの API インポートプローブにも合格しました。内部のパッケージソースの詳細は記載していません。対象を絞った Windows 環境では、Foundry Local SDK 2.5.0 に
- が必要であることを確認し、要件も現在は整合されています。 `8c8920e222565fbb460c7a77aeffbb75e7e34f65` は利用できません。 `finish_reason=stop` Electron のロックファイルがないため実行できませんでした。/の .NET プロジェクトファイルは見つかりませんでした。
- Linux 環境には `pip check` と `openai>=2.24.0`がありませんでした。Windows では上記の隔離された SDK とノートブックのチェックを実施しました。.NET プロジェクトファイルは見つかりませんでした。Azure CLI がインストールされていなかったため、クラウド認証は検証せず、クラウドテストも実行していません。GPU と NPU の検証は実施できませんでした。 `pip-audit` 2026-12-13 SDK `npm audit --omit=dev` API の更新。設定済みのパッケージインデックスを使用し、Windows 上の Python 3.13.14 と隔離された仮想環境で実施 `dotnet list package --vulnerable`.
- パッケージソースの詳細は記録していません `foundry`, `ollama`パッケージソースの詳細は記録していません `jupyter`/`nbconvert`パッケージソースの詳細は記録していません
- パッケージソースの詳細は記録していません/パッケージソースの詳細は記録していません (パッケージソースの詳細は記録していません):
  - **依存関係の解決:** 更新後のWorkshopセットをインストールし、 `pip check` クリーンな状態で、バイナリのみの依存関係解決がPython 3.11、3.12、3.13で成功しました。サンプル09も同じバージョンで解決しました。サンプル10はPython 3.13でインストールでき、 `pip check` クリーンな状態でしたが、Semantic Kernelの `pybars4` 依存関係がソース配布物のみを公開しているため、異なるバージョン間のドライランはブロックされました。テストインデックスにChainlitの指定バージョン `literalai==0.1.201`がないため、Module08の依存関係解決もブロックされています。指定バージョンはPyPIで公開されています。
  - **使用したOpenAIのバージョン:** テストインデックスで最も新しいOpenAIリリースは3.65.0だったため、APIの形状は最低要件の3.68.0ではなく3.65.0で確認しました。
  - **リポジトリの検査:** Workshopのテストは12/12件合格し、サンプル検証は8/8件合格し、Markdown CLIのlintも合格しました。
  - **RAGASのエンドツーエンド実行:** 移行後のSession 2スクリプトを2回実行し、終了コードは0でした。ノートブックのコードセルも3つのメトリクスすべてを使って実行し、終了コードは0でした。どちらも `FOUNDRY_LOCAL_ENDPOINT` キャッシュ済みの `qwen3.5-0.8b-generic-cpu:3`をホストする隔離されたSDK 2.5.0のWebサービスに対して使用し、既定の `qwen3-0.6b`.
  - **LangChainとSemantic Kernel:** LangChain `create_agent` とSemantic Kernelのチャットおよび `kernel.invoke` 呼び出しは同じエンドポイントに対して成功しました。このモデルが構造化ツール呼び出しを拒否したため、ツール呼び出しの実行は行っていません。
  - **隔離環境:** アプリとログのパスは隔離され、キャッシュ済みモデルファイルに変更はありませんでした。SDKはキャッシュの `foundry.modelinfo.json` メタデータファイルを同じサイズで書き換えましたが、内容は比較していません。

## フェーズ5：セキュリティレビュー

| ID | 領域 | 検出事項 | 深刻度 | CVEまたはCWE | 修正 | 開示経路 |
|---|---|---|---|---|---|---|
| S1 | 制限付きセキュリティの追加調査 | マスキング済みのスキャンで、アクセス可能な履歴内に認証情報パターンと一致する可能性のあるものが見つかりました。有効性と影響は未確認で、詳細は非公開です。 | 高 (暫定；非公開での確認が必要) | 非公開 | 非公開で確認；有効な場合は失効させ、/ローテーションし、履歴の修復を評価してください。公開情報や認証情報の値は含めていません。 | 非公開の報告経路。報告は提出していません。 |
| S2 | ローカルサーバーの公開範囲 | 以前はいくつかのローカルの例で、すべてのネットワークインターフェースにバインドしていました。 | 低 | CWE-668 | ローカルの既定値をループバックに変更しました。クラウドコンテナーの例はコンテナーバインドを維持し、認証済みでアクセス制御されたイングレスを必須としました。 | 公開ドキュメントの修正 |
| S3 | Chainlitの依存関係 | 以前に宣言されていたリリースは、非公開の依存関係アラートの対象でした。詳細は非公開です。 | 高 (アラートの詳細は非公開) | 非公開 | 宣言されたリリースを2.12.0に更新しました。テスト環境でパッケージを入手できないため、クリーンインストールと実行時検証は引き続きブロックされています。 | 公開されている依存関係の更新。アドバイザリの詳細は非公開のまま |
| S4 | RAG評価の依存関係 | [GHSA-95ww-475f-pr4f](https://github.com/advisories/GHSA-95ww-475f-pr4f) では `>=0.2.3, <=0.4.3` が影響を受けるものとして記載されており、修正済みバージョンはありません。 [上流のRAGAS 0.4.4リリースノートでは](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4) CVE-2026-6587の修正が明示されています。 | 低 | CVE-2026-6587 | WorkshopのRAGASを影響範囲外の0.4.4に固定しました。隔離されたPython 3.12のインストールと `pip check` は成功しました。サンプルで使われている従来のメトリックのインポート、 `Dataset`, `ChatOpenAI`および `evaluate` 引数には互換性がありました。評価全体の/モデル推論は実行していません。2026-12-13の追跡対応：サンプルとノートブックは現在 `ragas.metrics.collections` APIを使用しており、フェーズ4にエンドツーエンド実行を記録しています。 | 公開された依存関係の更新 |
| S5 | Workshopのリモートエンドポイント | ループバック以外のHTTPエンドポイントでは、プロンプトと応答が通信暗号化なしで送信される可能性がありました。 | 中 | CWE-319 | ヘルパーはlocalhost/のループバックを除きHTTPSを必須とするようになりました。重点的な単体テストとWindowsのエンドポイントポリシーに関する7件のケースが合格しました。リモートエンドポイントへのリクエストは行っていません。 | このPRで修正済み |

マスキング済みのスキャンでは、6つすべてのローカルrefとスパースな作業ツリーを対象にしました。スキャン時点ではブランチにのみ存在する7件のコミットを対象としていましたが、2,785個のGitオブジェクトが欠落していたため、全履歴のスキャン完了前に停止しました。スパースチェックアウトの対象外および無視された作業ツリーファイルはスキャンしていません。その後の追加変更は、変更ファイルを対象にGitleaksで個別にスキャンし、一致はありませんでした。このチェックアウトはシャローではなく、656件のコミットが `origin/main`から到達可能ですが、これはシークレットスキャンが履歴全体を網羅していることを意味しません。履歴上の検出事項には非公開での確認が必要です。非公開アドバイザリの/報告エンドポイントが利用できなかったため、報告は提出していません。コーディネーターは、Dependabotのアラートとセキュリティ更新、シークレットスキャン、プッシュ保護が有効であることを確認しました。未解決のシークレットスキャンアラートは返されませんでした。別件の非公開依存関係アラートの詳細は非公開のままで、バージョンも変更していません。公開されたRAGASアドバイザリと上流のv0.4.4リリースでの修正はS4に記載しています。すべての依存関係またはサンプルが安全だと主張するものではありません。 `pip-audit`, `npm audit`また、.NETの脆弱性チェックは完了していません。確認したワークフロー群にCodeQLワークフローは見つかりませんでしたが、このPRのCodeQLステータスチェックは合格しました。認証情報の値や場所はここに記載していません。

重点的な読み取り専用コードレビューでS5を特定しました。現在のソース変更ではHTTPS要件を適用しており、回帰テストとWindowsのエンドポイントポリシーに関する7件のケースが合格しました。リモートエンドポイントへのリクエストは行っておらず、最終的な緩和策は独立した再レビューを受けていません。履歴上の一致と不完全な依存関係監査は未解決です。

## フェーズ6：新規検出事項のトリアージ

| ID | モジュールまたはパス | 検出事項 | カテゴリ / ラベル | 深刻度 | 判断 | 関連するissueまたはPR |
|---|---|---|---|---|---|---|
| T1 | 英語ドキュメントとWorkshopノートブック | Foundry Local CLIコマンドが古く、エンドポイントの前提が固定されている | 内容の誤り / `documentation` | 高 | このブランチで修正済み。残っている古いSDK/APIの使用法は重点的な追加対応が必要 | #214はModule06に関連。ほとんどのパスに直接該当するものはなし |
| T2 | Module02と導入部分 | モデル識別子の誤り、サポートされていないモデルに関する主張、出典のない定量的な主張 | 内容の誤り / `documentation` | 中～高 | 修正を適用。確証のない主張には注記を付けるか削除 | 該当なし |
| T3 | Workshop/スクリプト | 検証スクリプトに構文、/インポート、/ステータス、/出力処理の不具合がありました | 壊れたサンプル / `bug` | 中 | このブランチで修正済み。検証ツールは8件合格/8 | 該当なし |
| T4a | Module08のサンプル01～07および09～10 | Foundry Local Python SDKの呼び出しが、宣言された依存関係のバージョンと一貫して一致していない | 壊れたサンプル / `bug` | 高 | 承認済みissueを登録 [#219](https://github.com/microsoft/edgeai-for-beginners/issues/219)；サポート対象バージョンを文書化し、該当サンプルを移行または固定する。 | 直接該当するものはなし； #214は翻訳レポートに関するもの |
| T4b | WorkshopForAgentic Acts 1～3 | Agent FrameworkとOllamaの例で、APIと依存関係に一貫性がない、または古いものが使われている | 壊れたサンプル / `bug` | 高 | 承認済みissueを登録 [#223](https://github.com/microsoft/edgeai-for-beginners/issues/223)；エンドツーエンド対応をうたう前に、パッケージバージョン、API、セットアップ手順を整合させる。 | 該当なし |
| T5 | Module08のサンプル08 | 宣言されたElectron builderのバージョンが無効で、ロックファイルがなく、READMEの/スクリプトパスも欠落している | 壊れたサンプル / `bug` | 高 | 承認済みissueを登録 [#224](https://github.com/microsoft/edgeai-for-beginners/issues/224)；マニフェストと参照先ファイルを修正し、その後インストール、/ビルド、/テストを検証する。 | 該当なし |
| T8 | 依存関係 | 非公開アラートの1件には修正版リリースがなく、パッケージの/アドバイザリの詳細はここでは非公開 | セキュリティ / 非公開 | 低 (アラートのメタデータ) | メンテナー向けの記録。上流の修正がないためバージョンは変更していません。 | 非公開のDependabotアラート |
| T6a | Module01 | プラットフォームと推論の例に、サポートされていない、または古いAPIの使用が含まれる | 内容の誤り / `documentation` | 中～高 | 承認済みissueを登録 [#218](https://github.com/microsoft/edgeai-for-beginners/issues/218)；実行可能なスニペットを公式資料と照合する。 | 該当なし |
| T6b | Module04 | 最適化フレームワークのコマンド、フラグ、パッケージextrasの検証と修正が必要 | 内容の誤り / `documentation` | 高 | 承認済みissueを登録 [#222](https://github.com/microsoft/edgeai-for-beginners/issues/222)；各フレームワークの手順を検証し、サポートされない手順を更新する。 | #210は別件のハードウェアガイド改善 |
| T6c | Module05 | 蒸留およびファインチューニングの例に、サポートされていないAzure MLの/Oliveエントリーポイントまたは未検証の構成が含まれる | 内容の誤り / `documentation` | 中～高 | 承認済みissueを登録 [#220](https://github.com/microsoft/edgeai-for-beginners/issues/220)；Azure MLの呼び出しパターンは修正され、Olive CLIのパターンは公式ドキュメントと照合済みですが、オファーの選択やその他の構成は引き続き検証が必要です。 | 該当なし |
| T6d | Module06 | Agent Framework、関数呼び出し、MCPの例は、APIの/バージョン検証が必要 | 内容の誤り / `documentation` | 高 | 承認済みissueを登録 [#221](https://github.com/microsoft/edgeai-for-beginners/issues/221)；最新の公式資料に照らして、例とトランスポート用語を更新する。 | #214は翻訳レポートに関連し、 #211は別個のMCPリソースを提案 |
| T7 | 制限付きセキュリティ検出事項 | 機密データとの一致の可能性があり、非公開での確認が必要。詳細は非公開 | セキュリティ / 非公開 | 確認待ちのため未割り当て | 非公開での報告が必要。エンドポイントが利用できなかったため報告は提出していません。 | 公開issueなし/PR |

Fleet PR #226、issueに対応 #218はModule01を対象に、インデックス化された抜粋のみでベンダーのドキュメントを確認しました。ハードウェア上での実行は不可能で、いくつかのベンダーサイトにアクセスできず、自動シークレットスキャンとCodeQLも利用できませんでした。追加されたテキストは手動で確認しました。これはハードウェア検証や自動セキュリティ/コードスキャンの網羅性を示すものではありません。その後のheadでは `268fd9f2d00835a165d51783aa0ae7200677db17` 更新されたPython/.NETの前提条件とSDK/CLIの案内を報告していますが、CPUのAPI確認のみです。TensorRT GPU、Apple Metal、Qualcomm/NPUの検証は行っていません。また、条件付きの `opentelemetry-sdk<1.46` Olive 0.13.0のインポートエラーに対する回避策も記載しています。

別のスタックPRから得られた追加証拠は、このPRまたはそのベースの証拠ではありません。Fleet PR [#227](https://github.com/microsoft/edgeai-for-beginners/pull/227) (Module05を対象とし、headでは `6adbac677ed383566eae997e78607048e378336c`) Azure SDKのインポートとオフラインでのジョブ構築、Olive 0.13.0のフラグ、/extras、フェンス付きコードの構文が検証済みと報告しています。クラウドトレーニング、GPUファインチューニング、モデルのダウンロード、ONNX変換は実行していません。蒸留APIは引き続き実験的であり、条件を満たす8か月以内のクラウドモデル非推奨日も確認できていません。Fleet PRは [#228](https://github.com/microsoft/edgeai-for-beginners/pull/228) (Module06を対象とし、) 公式SDKの参照情報、/シグネチャ、Python構文、電卓、/エンタープライズ向けモック、MCP 2.3.0の実際のループバック往復を報告しています。ライブのモデル推論や、専用の自動シークレットスキャン、レビュー、CodeQLスキャンは実行していません。 #214の英語版目次はすでに解決済みです。 #228では、欠けていたフェンスと電卓を修正し、翻訳には手を加えていません。これらの検証は、それぞれ独立したスタックPRにのみ適用されます。

Fleet PR [#229](https://github.com/microsoft/edgeai-for-beginners/pull/229) (Module08の/サンプル/08 Electronを対象とし、headでは `2caa3987571bc1bc328e3ef4f3b76cb20ad3b46d`) 隔離された9件のテスト、既存Nodeでの構文チェック、JSON/パスのチェック、依存関係メタデータの8件のチェックを報告しています。npmの実行、アプリケーションの起動、ロックファイルの生成、Windowsでのインストール、推論、パッケージ化、ライブカタログの検証は行っていません。カタログ/サイトのDNSが利用できなかったため、公開済みSDK 2.5.0のインターフェースのみ確認しました。Fleet PR [#230](https://github.com/microsoft/edgeai-for-beginners/pull/230) (WorkshopForAgenticを対象とし、headでは `58a34022e1bd1cb2d071cac6f2bfadfd80f61485`) パッケージのインストール、APIシグネチャ、コンパイル、ノートブックのモックを使った/承認テスト7件を報告しています。エンドツーエンドのOllama、DevUI、Web検索、音声の各フローや、専用のアドバイザリ、シークレット、レビュー、CodeQLスキャンは実行していません。その後のheadでは `2532c0d06178ed1a6ddbed40e07060a01b948ba3` コミュニティ版VibeVoice-7Bの経路を公式の `microsoft/VibeVoice-Realtime-0.5B` ものに置き換え、2音声のCPUクリップを21.5秒で生成したと報告しています。全編、GPU、/MPS、および音声の免責事項を聞いて確認するテストは未検証です。これらの検証は、それぞれ独立したスタックPRにのみ適用されます。

Fleet PR [#231](https://github.com/microsoft/edgeai-for-beginners/pull/231)、issue #222の5つのModule04ウォークスルーに対応し、対象とする `content-validation/2026-12-12`、Linuxでの成功を報告し/Python 3.12 OpenVINO/NNCFによる合成CPU量子化と圧縮に加え、QNN ONNXの準備と参照推論も報告しています。また、Python 21件、Bash 53件、JSONL 1件の構文チェック、リリース済みwheelでのOliveフラグとMLXパーサーのチェック、GenAI APIの調査も報告しています。ネイティブのllama.cppビルド、完全なモデルのエクスポート/生成、Metal/GPU/NPU/QNN SDKでの実行は行っておらず、重みもダウンロードしていません。Oliveのソースは404を返し、Qualcommからの直接取得にも失敗したため、リリース済みパッケージと公式検索の証拠を使用しました。管理者向けレビュー、CodeQL、シークレットスキャン、アドバイザリーツールは利用できなかったため、ローカルのパターンスキャンを実施し `pip check` ました。これは別個のフリートに関する証拠であり、 #225の検証ではありません。マージもクローズもされていません。

上記の7件の公開issueは、ユーザーがドライラン計画を承認した後に起票されました。いずれも既存のバグ報告テンプレートと既存の `bug` または `documentation` ラベルを使用しています。制限付きのセキュリティ上の検出事項は公開起票していません。

## フェーズ7：コンテンツ更新の範囲

編集では、すべてのレッスンを書き直すのではなく、確認済みで確度の高い修正に重点を置きました。各モジュールのREADMEには、まだ統一された/目標/前提条件/セットアップ/実行/トラブルシューティング/セキュリティ/次のステップの構成が整っておらず、現在のパッケージと互換性のないコードサンプルもいくつか残っています。翻訳は編集していません。 `CHANGELOG.md` このレビューの更新を記録しています。

## フェーズ8：提供を妨げる要因と推奨される次のステップ

- 制限付きスキャンの一致を非公開で確認してください。実際に有効な認証情報であれば、ローテーションし、履歴の修正が必要か評価してください。非公開レポートは提出していません。また、必要なGitオブジェクトを利用できなかったため、スキャンによる全履歴の網羅性は不完全です。
- Module08またはWorkshopのエンドツーエンド互換性を主張する前に、現在のFoundry Local SDKとの不整合を修正してください。
- Electronサンプルの依存関係マニフェストを修正し/ロックファイルと不足している参照先ファイルを整えたうえで、ユニットテストとビルドのチェックを実行してください。
- WorkshopForAgenticを現行のAgent Frameworkに移植し/Ollama APIに対応させ、承認ゲートを含むAct 1～3を実行してください。
- Module01の/04/05/06 APIスニペットを概念例として置き換えるか、未検証であることを明記し、アクセス可能な公式ソースに照らして検証してください。
- 環境を整備したうえでノートブックの実行と依存関係の監査を行い、Windows専用およびGPU/NPUサンプルを対応ハードウェアで検証してください。
- 保守担当者の権限でDependabot、シークレットスキャン、CodeQLの設定を確認し、CodeQLの導入はリポジトリ所有者が方針を決定してから行ってください。
- 別個の非公開依存関係アラートを保守担当者と確認してください。裏付けのある緩和策なしに、その要件を変更しないでください。
- このレポートはレビューPRに添付されています。上記のエンドツーエンド検証と非公開のフォローアップに関する制限は明示されており、保守担当者による対応が必要です。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->