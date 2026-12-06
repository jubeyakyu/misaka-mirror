#!/usr/bin/env python3
"""Whitelist mirror sync.

Copies only the paths listed in WHITELIST from the Muse home directory
into this repository, preserving paths. Before anything is copied, the
staged tree is scanned and the sync aborts if it finds:

- secret files (.env other than .env.example, keys, tokens, credentials)
- API-key-shaped strings or private-key headers in file contents
- personal information markers (names, places, mail addresses, phone)
- third-party works (muse-tan-derived skills/connectors and mentions)

Nothing outside WHITELIST is ever copied. When in doubt, add a check,
not an exception.
"""
import re
import shutil
import sys
from pathlib import Path

HOME = Path.home()
REPO = Path(__file__).resolve().parent
STAGE = REPO / ".stage"

SKILLS = [
    "affiliate_article_publish_checklist",
    "buyback_price_benchmark",
    "circuit_day_checkin",
    "delegated_work_keeping",
    "identifier_lookup",
    "lottery_entry_verification",
    "lottery_win_counts",
    "pickup_geography_verification",
    "platform_access_check",
    "profile_privacy_scrub",
    "results_only_reporting",
    "sell_plan_premises",
    "smartphone_identity_check",
]

# (source relative to HOME, destination relative to REPO)
WHITELIST = [
    *[(f"workspace/custom-skills/{s}", f"workspace/custom-skills/{s}") for s in SKILLS],
    ("workspace/kaggle-sdxl/generate_sdxl.py", "workspace/kaggle-sdxl/generate_sdxl.py"),
    ("workspace/kaggle-sdxl/.env.example", "workspace/kaggle-sdxl/.env.example"),
    ("workspace/ai-pipeline/ai_client.py", "workspace/ai-pipeline/ai_client.py"),
    ("workspace/ai-pipeline/README.md", "workspace/ai-pipeline/README.md"),
    ("workspace/ai-pipeline/.env.example", "workspace/ai-pipeline/.env.example"),
]

# Third-party works that must never enter this mirror.
THIRD_PARTY_PATHS = [
    "custom.x_thread", "custom.instagram_media", "custom.milestone-star",
    "x_post_fetch", "instagram_collection_media", "ios_pdf_reading",
    "pending_box", "space_live_data", "opencode_delegation",
    "muse_mail_watcher", "muse-tan", "nyanshiba",
]

DENY_FILENAME = re.compile(
    r"(^\.env$|\.key$|\.pem$|\.p12$|secret|credential|token|password)",
    re.IGNORECASE,
)
DENY_DIRS = {"__pycache__", ".venv", "output", ".git", "node_modules"}

CONTENT_CHECKS = [
    ("api-key", re.compile(r"\b(sk-[A-Za-z0-9_-]{16,}|AIza[A-Za-z0-9_-]{20,}|KGAT_[A-Za-z0-9]+|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[A-Z0-9]{16})\b")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("jp-phone", re.compile(r"\b0[789]0-\d{4}-\d{4}\b|\b0\d{1,4}-\d{1,4}-\d{4}\b")),
    ("personal", re.compile(r"東松山|本田書店|市川智也|yakyu0005|kushimakamome|shuuichi025|jubeyakyu")),
    ("third-party", re.compile(r"nyanshiba|muse-tan|Museたん")),
]


def stage() -> list[Path]:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    copied = []
    for src_rel, dst_rel in WHITELIST:
        src, dst = HOME / src_rel, STAGE / dst_rel
        if not src.exists():
            sys.exit(f"missing whitelist source: {src_rel}")
        if src.is_dir():
            for f in sorted(src.rglob("*")):
                if f.is_dir() or DENY_DIRS & set(f.parts) or f.name.startswith(".") and f.name != ".env.example":
                    continue
                target = dst / f.relative_to(src)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, target)
                copied.append(target)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied.append(dst)
    # kernel-metadata.json is generated with a placeholder username so the
    # real account name never enters the mirror.
    meta_src = HOME / "workspace/kaggle-sdxl/kernel-metadata.json"
    if meta_src.exists():
        text = meta_src.read_text(encoding="utf-8")
        text = re.sub(r'"id":\s*"[^/"]+/', '"id": "USERNAME/', text)
        meta_dst = STAGE / "workspace/kaggle-sdxl/kernel-metadata.json"
        meta_dst.parent.mkdir(parents=True, exist_ok=True)
        meta_dst.write_text(text, encoding="utf-8")
        copied.append(meta_dst)
    return copied


def check(files: list[Path]) -> list[str]:
    problems = []
    for f in files:
        rel = f.relative_to(STAGE).as_posix()
        if any(p in rel for p in THIRD_PARTY_PATHS):
            problems.append(f"third-party path: {rel}")
        if f.name != ".env.example" and DENY_FILENAME.search(f.name):
            problems.append(f"secret-shaped filename: {rel}")
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            problems.append(f"non-text file (review manually): {rel}")
            continue
        for label, pattern in CONTENT_CHECKS:
            for m in pattern.finditer(text):
                line = text[: m.start()].count("\n") + 1
                problems.append(f"{label} in {rel}:{line}")
    return problems


def main() -> None:
    files = stage()
    problems = check(files)
    if problems:
        shutil.rmtree(STAGE)
        print("SYNC ABORTED — safety check failed:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    # Replace the mirrored tree wholesale so deletions propagate.
    for top in ["workspace"]:
        dst = REPO / top
        if dst.exists():
            shutil.rmtree(dst)
        shutil.move(str(STAGE / top), str(dst))
    shutil.rmtree(STAGE)
    print(f"synced {len(files)} files, all safety checks passed")


if __name__ == "__main__":
    main()
