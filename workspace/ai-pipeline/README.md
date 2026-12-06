# マルチAI統括パイプライン ― 共通基盤

全プロジェクト共通の「3AI呼び出し基盤」です。
個別プロジェクト（Threads運用など）は、この基盤を import して使います。

## 構成

| ファイル | 内容 |
|---|---|
| `ai_client.py` | 3AI（Gemini / Claude / OpenAI）の呼び出し、連携（chain）、権利・規約チェック（check_compliance） |
| `.env` | APIキー格納（各自が記入。コードには直書きしない） |
| `.env.example` | .env のテンプレート（キーの発行先コメント付き） |

## 役割分担

- **Gemini** = 物量担当: リサーチ、大量データ処理、構成案の高速生成（無料枠・低コスト枠）
- **Claude** = 品質担当: 日本語の高度な文章作成、記事執筆、キャラクターなりきり、コピー
- **OpenAI** = 検証担当: 論理チェック、データ整形、コード生成、最終品質管理

## 使い方

```python
from ai_client import gemini, claude, openai, chain, check_compliance

# 単体呼び出し
text = gemini("今日のトレンドを3つ")

# 連携（前段の出力が次段の {input} に入る）
final = chain([
    ("gemini", "テーマを3つ挙げて: {input}"),
    ("claude", "投稿文を書いて:\n{input}"),
    ("openai", "最終稿だけを返して:\n{input}"),
], "最初の入力")

# 公開前の権利・規約チェック
verdict = check_compliance(final)
```

動作確認: `python ai_client.py --demo`

## 安全設計

- APIキーは `.env` からのみ読み込む（コード内直書きなし）
- 呼び出し間スロットル（5秒）＋ 429/5xx は指数バックオフで最大3回再試行
- 公開物は `check_compliance` を最終関門にする（著作権・規約違反 = 最大の損失として扱う）
