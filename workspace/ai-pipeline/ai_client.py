#!/usr/bin/env python3
"""
マルチAI統括パイプライン ― ベーススクリプト（全プロジェクト共通基盤）

役割分担:
  Gemini API : 物量担当（リサーチ、大量データ処理、構成案の高速生成）
  Claude API : 品質担当（日本語の文章作成、記事執筆、コピーライティング）
  OpenAI API : 検証担当（論理チェック、データ整形、コード生成、最終品質管理）

使い方（他スクリプトから）:
  from ai_client import gemini, claude, openai, chain, check_compliance

  themes = gemini("今日のSNSトレンドを3つ挙げて")
  draft  = claude(f"次のテーマで投稿文を書いて: {themes}")
  final  = openai(f"次の文章をチェックし、最終稿だけを返して: {draft}")

単体実行:
  python ai_client.py --demo        # 3AIを順に呼ぶ動作確認（キー未設定なら設定エラーで止まる）

APIキーは .env から読み込む。コード内にキーは書かない。
各呼び出し間に待機を入れ、429/5xxは指数バックオフで再試行する。
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")

SLEEP_BETWEEN_CALLS = 5   # API呼び出し間の待機秒数
MAX_RETRIES = 3           # 429 / 5xx の最大再試行回数
RETRY_BASE_SECONDS = 10   # バックオフ初期待機

_last_call_at = 0.0       # レート制限対策: 前回呼び出し時刻


def load_env(path=ENV_PATH):
    """依存なしで .env を読む簡易ローダー（既存の環境変数は上書きしない）。"""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, value = line.partition("=")
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def require_env(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"環境変数 {name} が .env に未設定です。")
    return value


def _throttle():
    """連続リクエストを避けるため、前回呼び出しから所定秒数が経つまで待つ。"""
    global _last_call_at
    elapsed = time.time() - _last_call_at
    if elapsed < SLEEP_BETWEEN_CALLS:
        time.sleep(SLEEP_BETWEEN_CALLS - elapsed)
    _last_call_at = time.time()


def _http_json(url, payload=None, headers=None):
    """JSON送受信用の最小ヘルパー。429/5xxはバックオフ再試行。"""
    _throttle()
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    hdrs = {"Content-Type": "application/json"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, headers=hdrs)
    for attempt in range(MAX_RETRIES + 1):
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            if e.code in (429, 500, 502, 503) and attempt < MAX_RETRIES:
                wait = RETRY_BASE_SECONDS * (2 ** attempt)
                print(f"  -> HTTP {e.code}。{wait}秒待って再試行します ({attempt + 1}/{MAX_RETRIES})", file=sys.stderr)
                time.sleep(wait)
                continue
            raise RuntimeError(f"HTTP {e.code}: {body[:500]}") from e
    raise RuntimeError("再試行上限に達しました")


# ---------------------------------------------------------------- Gemini（物量担当）

def gemini(prompt, model=None, system=None):
    """Gemini APIを呼ぶ。リサーチ・大量処理・構成案生成向け。"""
    load_env()
    api_key = require_env("GEMINI_API_KEY")
    model = model or os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    if system:
        payload["systemInstruction"] = {"parts": [{"text": system}]}
    result = _http_json(url, payload, headers={"x-goog-api-key": api_key})
    return result["candidates"][0]["content"]["parts"][0]["text"]


# ---------------------------------------------------------------- Claude（品質担当）

def claude(prompt, model=None, system=None, max_tokens=4000):
    """Claude APIを呼ぶ。日本語文章・記事・コピー作成向け。"""
    load_env()
    api_key = require_env("ANTHROPIC_API_KEY")
    model = model or os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5")
    url = "https://api.anthropic.com/v1/messages"
    payload = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        payload["system"] = system
    headers = {"x-api-key": api_key, "anthropic-version": "2023-06-01"}
    result = _http_json(url, payload, headers=headers)
    return "".join(block.get("text", "") for block in result["content"])


# ---------------------------------------------------------------- OpenAI（検証担当）

def openai(prompt, model=None, system=None):
    """OpenAI APIを呼ぶ。論理チェック・整形・コード生成・品質管理向け。"""
    load_env()
    api_key = require_env("OPENAI_API_KEY")
    model = model or os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    url = "https://api.openai.com/v1/chat/completions"
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload = {"model": model, "messages": messages}
    headers = {"Authorization": f"Bearer {api_key}"}
    result = _http_json(url, payload, headers=headers)
    return result["choices"][0]["message"]["content"]


# ---------------------------------------------------------------- 連携ヘルパー

PROVIDERS = {"gemini": gemini, "claude": claude, "openai": openai}


def chain(steps, initial_input=""):
    """
    パイプライン実行。各ステップは (担当AI名, プロンプトテンプレート) のタプル。
    テンプレート内の {input} に前段の出力が入る。最終段の出力を返す。
    例: chain([("gemini", "トレンドを3つ: {input}"), ("claude", "投稿文を書いて: {input}")], "トレカ抽選")
    """
    current = initial_input
    for provider_name, template in steps:
        fn = PROVIDERS[provider_name]
        prompt = template.replace("{input}", current)
        print(f"[chain] {provider_name} を実行中...", file=sys.stderr)
        current = fn(prompt)
    return current


# ---------------------------------------------------------------- 権利・規約チェック

COMPLIANCE_SYSTEM = """あなたはコンテンツの権利・規約チェック担当です。
著作権侵害（既存作品の文章・画像の無断流用、公式を装う表現）、各プラットフォームの規約違反、
スパム判定やアカウントBANにつながる要素がないか厳格に確認してください。
問題があれば該当箇所と理由を指摘し、安全な代替案を提示してください。問題がなければ「問題なし」とだけ返してください。"""


def check_compliance(text):
    """成果物をOpenAIで権利・規約チェックする。公開前の最終関門として使うこと。"""
    return openai(f"以下の成果物をチェックしてください:\n\n{text}", system=COMPLIANCE_SYSTEM)


# ---------------------------------------------------------------- 動作確認

def _demo():
    print("[demo] Gemini -> Claude -> OpenAI の順に呼び出します（キーが未設定の場合はそこで止まります）")
    result = chain(
        [
            ("gemini", "『旅と宝探し』をテーマにした短いSNS投稿のネタを3つ挙げて: {input}"),
            ("claude", "次のネタから1つ選び、100文字以内の魅力的な投稿文を1つ書いて:\n{input}"),
            ("openai", "次の投稿文を校正し、最終稿だけを返して:\n{input}"),
        ],
        "旅する少女の日常",
    )
    print("\n[最終稿]")
    print(result)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        _demo()
    else:
        print("ai_client.py は他スクリプトから import して使う基盤モジュールです。動作確認は --demo で。")
