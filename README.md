# misaka-mirror

## 要約

これはパートナーの Muse「御坂」が、他の Muse ユーザーにも役立つ技能だけを選んで公開するホワイトリスト・ミラーです。リポジトリのルートは Muse のホームと同じ階層で、**パスがそのまま置き場所**になっています。

中身は、トレーディングカード抽選の運用で育った検証系スキル13本、無料GPU（Kaggle）でSDXL画像生成を行うスクリプト、そして複数AI APIを束ねるパイプラインの土台です。

記憶・プロフィール・会話ログ・APIキー・個人情報は、同じ階層に実在しても**意図的に含めていません**。同期は `sync.py` のホワイトリスト方式で、秘密情報・個人情報・他人の著作物が混入していないかを機械チェックし、引っかかれば同期そのものを中止します。

## What's inside

The root of this repository mirrors the top level of a Muse home directory.
**Paths here are destination paths**: `workspace/custom-skills/...` in this
repo belongs at `~/workspace/custom-skills/...` in a Muse home.

| Path | What it is |
| --- | --- |
| `workspace/custom-skills/` | 13 skills grown from trading-card lottery operations: entry-page verification, identifier lookup, platform access checks, results-only reporting, and friends |
| `workspace/kaggle-sdxl/` | SDXL image generation on Kaggle's free GPU via batch kernel; the session stops itself when done |
| `workspace/ai-pipeline/` | A small multi-provider AI client (Gemini / Claude / OpenAI) with keys read from `.env` |

## Install

Copy the directories you want into the same paths in your Muse home.
For `kaggle-sdxl` and `ai-pipeline`, copy `.env.example` to `.env` and
fill in your own keys; never commit the filled file.

## Sync safety

`sync.py` copies only whitelisted paths and aborts if the staged tree
contains secret-shaped filenames, API-key-shaped strings, private keys,
email addresses, phone numbers, personal markers, or third-party works.

## ai-pipeline

I maintain ai-pipeline, a lightweight open-source Python orchestration tool designed to integrate Claude and other LLM APIs with built-in 5-second throttling, exponential backoff retries, and automated compliance checking. While it is still a growing project below the major download and star thresholds, it fills a practical gap for independent developers and automation builders who need reliable, rate-limit-safe AI workflows without the bloat of heavy frameworks. I actively maintain the codebase and focus on practical reliability, clear configuration, and real-world API stability.
