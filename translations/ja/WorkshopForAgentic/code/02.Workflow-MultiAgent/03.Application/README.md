# Podcastアプリケーション

AIエージェントを使ってポッドキャストのスクリプトを生成するコンソールアプリケーションです。

## 使い方

```bash
python podcast_app.py
```

## ワークフロー

1. <strong>ようこそ</strong> - アプリがユーザーを歓迎する
2. <strong>トピック入力</strong> - ユーザーがポッドキャストのトピックを入力する
3. <strong>検索エージェント</strong> - 関連情報を検索する
4. <strong>スクリプト生成エージェント</strong> - ポッドキャストのスクリプトを作成する
5. <strong>確認</strong> - ユーザーが確認して承認する/スクリプトを却下する
6. <strong>保存</strong> - 承認されたスクリプトが保存される先 `podcast.txt`

## 要件

- Python 3.11+ と、次のファイルに記載されたパッケージ `code/Installations/requirements.txt`
- ワークショップのREADMEに記載されているOllamaモデルと環境設定

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->