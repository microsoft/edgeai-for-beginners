# セッション5のサンプル：マルチエージェントのオーケストレーション

このサンプルでは、Foundry Local の OpenAI 互換エンドポイントを使用した、コーディネーターと専門家のパターンを示します。

## 実行 (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK は既定の `qwen3-0.6b` モデルをダウンロードして読み込み、その後、オプションの HTTP サービスを起動します。

## トラブルシューティング
- VS Code で `import specialists` が未解決として検出される環境 `coordinator.py`では、モジュールとして実行し、インタープリターの参照先が `Module08/.venv`:
	- 実行： `python -m samples.05.agents.coordinator`
	- インタープリターを選択： `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## 参考資料
- Foundry Local (学ぶ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Azure AI Agents の概要： https://learn.microsoft.com/azure/ai-services/agents/overview
- 関数呼び出しのサンプル (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->