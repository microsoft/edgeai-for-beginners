# セッション6 サンプル：モデルをツールとして使用する

このサンプルでは、ユーザープロンプトに基づいてモデルを選択し、Foundry LocalのOpenAI互換エンドポイントを呼び出す、最小限のルーターとツールレジストリを実装します。

## ファイル
- `router.py`: シンプルなレジストリとヒューリスティックによるルーティング、エンドポイントの検出とヘルスチェック。

## 実行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## メモ
- ルーターは、設定された各カタログモデルを読み込み、そのバリアントIDを解決し、オプションのSDK Webサービスを起動して、それらのIDを使用してリクエストをルーティングします。
- 環境変数で設定します：
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## 参考資料
- Foundry Local (学ぶ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- 推論SDKと統合する： https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->