# 第07章：EdgeAIサンプル

エッジAIは、人工知能とエッジコンピューティングを融合し、クラウド接続に依存せずデバイス上で直接インテリジェントな処理を可能にします。本章では、さまざまなプラットフォームやフレームワークにわたる5つの異なるEdgeAI実装を取り上げ、エッジでAIモデルを実行する柔軟性と威力を紹介します。

## 1. NVIDIA Jetson Orin NanoのEdgeAI

NVIDIA Jetson Orin Nanoは、クレジットカードほどのコンパクトなサイズで最大67 TOPSのAI性能を実現し、手軽に利用できるエッジAIコンピューティングに新たな道を開きます。この強力なエッジAIプラットフォームは、趣味で開発する人、学生、プロの開発者に生成AI開発を広くもたらします。

### 主な特長
- 最大67 TOPSのAI性能を実現し、前世代と比べて1.7倍に向上
- AI処理用の1024基のCUDAコアと最大32基のTensorコア
- 最大周波数1.5 GHzの6コアArm Cortex-A78AE v8.2 64ビットCPU
- 価格はわずか $249で、開発者、学生、メーカーに最も手頃で利用しやすいプラットフォームを提供します

### 用途
Jetson Orin Nanoは、ビジョントランスフォーマー、大規模言語モデル、視覚言語モデルなど、最新の生成AIモデルの実行に優れています。特にGenAIのユースケース向けに設計されており、手のひらサイズのデバイスで複数のLLMを実行できます。一般的な用途には、AI搭載ロボット、スマートドローン、インテリジェントカメラ、自律型エッジデバイスなどがあります。

<strong>詳細を見る</strong>: [NVIDIAのJetson Orin Nano SuperComputer：EdgeAIの次なる大きな一歩](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. .NET MAUIとONNX Runtime GenAIによるモバイルアプリケーションのEdgeAI

このソリューションでは、生成AIと大規模言語モデルの統合方法を紹介します (LLM) .NET MAUIを使用してクロスプラットフォームのモバイルアプリケーションに (マルチプラットフォームアプリUI) そしてONNX Runtime GenAIを組み合わせます。このアプローチにより、.NET開発者はAndroidおよびiOSデバイス上でネイティブに動作する、高度なAI搭載モバイルアプリケーションを構築できます。

### 主な特長
- .NET MAUIフレームワークを基盤とし、AndroidとiOSの両方のアプリケーションで単一のコードベースを使用
- ONNX Runtime GenAIを統合し、生成AIモデルをモバイルデバイス上で直接実行
- CPU、GPU、専用のモバイルAIプロセッサなど、モバイルデバイスに適した各種ハードウェアアクセラレーターをサポート
- ONNX Runtimeを通じて、iOSのCoreMLやAndroidのNNAPIなど、プラットフォーム固有の最適化を利用
- 前処理と後処理、推論、ロジット処理、検索とサンプリング、KVキャッシュ管理を含む生成AIの一連の処理を実装

### 開発上のメリット
この.NET MAUIのアプローチにより、開発者は既存のC# および.NETのスキルを活用して、クロスプラットフォームのAIアプリケーションを構築できます。ONNX Runtime GenAIフレームワークは、Llama、Mistral、Phi、Gemmaなど、多数のモデルアーキテクチャをサポートしています。最適化されたARM64カーネルがINT4量子化行列乗算を高速化し、使い慣れた.NET開発環境を維持しながら、モバイルハードウェア上で効率的な性能を実現します。

### ユースケース
.NETテクノロジを使ってAI搭載モバイルアプリケーションを構築したい開発者に最適なソリューションです。インテリジェントなチャットボット、画像認識アプリ、言語翻訳ツール、パーソナライズされたレコメンデーションシステムなどを、プライバシーとオフライン対応を強化しながら、すべてデバイス上で実行できます。

<strong>詳細を見る</strong>: [.NET MAUI ONNX Runtime GenAIの例](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. Small Language Models Engineを使ったAzure上のEdgeAI

MicrosoftのAzureベースのEdgeAIソリューションは、小規模言語モデルの展開に重点を置いています (SLM) をクラウドとエッジのハイブリッド環境で効率よく実行できます。このアプローチは、クラウド規模のAIサービスとエッジ展開の要件との隔たりを埋めます。

### アーキテクチャ上の利点
- Azure AIサービスとのシームレスな統合
- SLM、/LLM、マルチモーダルモデルをONNX Runtimeでデバイス上およびクラウド上で実行
- エンタープライズ規模の展開に最適化
- 継続的なモデル更新と管理をサポート

### ユースケース
Azure EdgeAIの実装は、クラウド管理機能を備えたエンタープライズレベルのAI展開が必要なシナリオに適しています。インテリジェントな文書処理、リアルタイム分析、クラウドとエッジの両方のコンピューティングリソースを活用するハイブリッドAIワークフローなどが含まれます。

<strong>詳細を見る</strong>: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. Windows MLによるEdgeAI](./windowdeveloper.md)

Windows MLは、高性能なデバイス上モデル推論と簡素化された展開に最適化された、Microsoftの最先端ランタイムです。Windows AI Foundryの基盤として、開発者はPCハードウェアのあらゆる機能を活用するAI搭載Windowsアプリケーションを作成できます。

### プラットフォームの機能
- バージョン24H2を実行するすべてのWindows 11 PCで動作 (ビルド26100) 以降
- NPUやGPUを搭載していないPCを含め、すべてのx64およびARM64 PCハードウェアで動作
- 開発者が独自のモデルを持ち込み、CPU、GPU、NPUにまたがるAMD、Intel、NVIDIA、Qualcommなど、シリコンパートナーのエコシステム全体に効率よく展開できる
- インフラストラクチャAPIを活用することで、開発者は異なるシリコンを対象にアプリを複数ビルドする必要がなくなります

### 開発者にとっての利点
Windows MLはハードウェアと実行プロバイダーを抽象化するため、コードの作成に専念できます。さらに、Windows MLは最新のNPU、GPU、CPUがリリースされると自動的に更新され、それらをサポートします。このプラットフォームは、多様なWindowsハードウェアエコシステム全体でAIを開発するための統合フレームワークを提供します。

<strong>詳細を見る</strong>: 
- [Windows MLの概要](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI開発ガイド](./windowdeveloper.md) - Windows Edge AI開発の包括的なガイド

## [5. Foundry LocalアプリケーションによるEdgeAI](./foundrylocal.md)

Foundry Localを使うと、WindowsおよびMacの開発者は、ローカルリソースを使用して.NETで検索拡張生成を構築できます (RAG) アプリケーションを開発し、ローカル言語モデルとセマンティック検索機能を組み合わせられます。このアプローチでは、ローカルインフラストラクチャだけで動作するプライバシー重視のAIソリューションを実現します。

### 技術アーキテクチャ
- Phi言語モデル、ローカル埋め込み、Semantic Kernelを組み合わせてRAGシナリオを構築
- 埋め込みをベクトルとして使用 (配列) として表される浮動小数点値で、コンテンツとその意味を表現
- Semantic Kernelが主要なオーケストレーターとして機能し、PhiとSmart Componentsを統合してシームレスなRAGパイプラインを構築
- SQLiteやQdrantなどのローカルベクトルデータベースをサポート

### 導入のメリット
RAG（検索拡張生成）とは、「情報を検索してプロンプトに加える」ことを少し難しく言ったものです。このローカル実装により、データのプライバシーを確保しつつ、独自のナレッジベースに基づいたインテリジェントな応答を提供できます。データ主権とオフライン動作が求められるエンタープライズシナリオで、特に有用なアプローチです。

<strong>詳細を見る</strong>: 
- [Foundry Local](./foundrylocal.md)
- [Foundry LocalのRAGサンプル](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Localは、ONNX Runtimeを基盤とするOpenAI互換のRESTサーバーを提供し、Windows上でモデルをローカル実行します。以下は、検証済みの要約です。詳細については公式ドキュメントを参照してください。

- はじめに： https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- アーキテクチャ： https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLIリファレンス： https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- このリポジトリのWindows完全ガイド： [foundrylocal.md](./foundrylocal.md)

Windowsでインストールまたはアップグレードする (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLIのカテゴリを確認する：
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

モデルを実行し、動的エンドポイントを確認する：
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windows Foundry Local v2.5.0の例では、 `qwen3-0.6b` がCLIエイリアスです。モデルとバリアントの提供状況は対象デバイスによって異なる場合があります。カタログの詳細は [Foundry Localガイド](./foundrylocal.md) を参照してください。

モデル一覧を確認する簡単なRESTテスト (statusのPORTを置き換える):
```cmd
curl -s http://localhost:PORT/v1/models
```

ヒント：
- SDKの統合： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- 独自のモデルを持ち込む (コンパイル): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI開発リソース

Windowsプラットフォームを対象とする開発者向けに、Windows EdgeAIエコシステム全体を網羅した包括的なガイドを用意しました。このリソースでは、Windows AI Foundryについて、API、ツール、WindowsでのEdgeAI開発に関するベストプラクティスを含め、詳しく説明します。

### Windows AI Foundryプラットフォーム
Windows AI Foundryプラットフォームは、WindowsデバイスでのエッジAI開発に特化した包括的なツールとAPIのスイートを提供します。NPUアクセラレーション対応ハードウェアの専用サポート、Windows MLとの統合、プラットフォーム固有の最適化手法などが含まれます。

<strong>包括的なガイド</strong>: [Windows EdgeAI開発ガイド](./windowdeveloper.md)

このガイドでは、以下を取り上げます。
- Windows AI Foundryプラットフォームの概要とコンポーネント
- NPUハードウェアで効率的に推論するためのPhi Silica API
- 画像処理とOCRのためのコンピュータービジョンAPI
- Windows MLランタイムの統合と最適化
- ローカル開発とテストのためのFoundry Local CLI
- Windowsデバイス向けハードウェア最適化の戦略
- 実践的な実装例とベストプラクティス

### [エッジAI開発のためのAI Toolkit](./aitoolkit.md)
Visual Studio Codeを使用する開発者向けに、AI Toolkit拡張機能は、エッジAIアプリケーションの構築、テスト、展開に特化した包括的な開発環境を提供します。このツールキットにより、VS Code内でエッジAI開発のワークフロー全体を効率化できます。

<strong>開発ガイド</strong>: [エッジAI開発のためのAI Toolkit](./aitoolkit.md)

AI Toolkitガイドでは、以下を取り上げます。
- エッジ展開に向けたモデルの検索と選択
- ローカルでのテストと最適化のワークフロー
- エッジモデルのためのONNXとOllamaの統合
- モデルの変換と量子化の手法
- エッジシナリオ向けのエージェント開発
- パフォーマンスの評価と監視
- 展開の準備とベストプラクティス

## 結論

これら5つのEdgeAI実装は、現在利用できるエッジAIソリューションの成熟度と多様性を示しています。Jetson Orin Nanoのようなハードウェアアクセラレーション対応エッジデバイスから、ONNX Runtime GenAIやWindows MLのようなソフトウェアフレームワークまで、開発者はインテリジェントなアプリケーションをエッジに展開するための、かつてない選択肢を得ています。 

これらすべてのプラットフォームに共通するのは、AI機能を幅広く利用できるようにすることです。これにより、さまざまなスキルレベルや用途の開発者が、高度な機械学習を活用できるようになります。モバイルアプリケーション、デスクトップソフトウェア、組み込みシステムのいずれを構築する場合でも、これらのEdgeAIソリューションは、エッジ上で効率的かつプライベートに動作する次世代のインテリジェントアプリケーションの基盤となります。

各プラットフォームにはそれぞれ独自の利点があります。Jetson Orin Nanoはハードウェアアクセラレーションによるエッジコンピューティング、ONNX Runtime GenAIはクロスプラットフォームのモバイル開発、Azure EdgeAIはエンタープライズ向けのクラウドとエッジの統合、Windows MLはWindowsネイティブアプリケーション、Foundry Localはプライバシーを重視したRAG実装に適しています。これらを合わせることで、EdgeAI開発の包括的なエコシステムが形成されます。

[次へ：AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->