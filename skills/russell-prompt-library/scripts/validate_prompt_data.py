#!/usr/bin/env python3
"""Validate Russell Prompt Library skill data."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "data" / "prompts.normalized.json"
MANIFEST = ROOT / "data" / "prompt_manifest.json"
REQUIRED = ["prompt_id", "title", "domain_category", "platform_category", "roles", "difficulty", "time_saved", "what_youll_get", "prompt_text"]


def main() -> int:
    prompts = json.loads(PROMPTS.read_text(encoding="utf-8"))
    ids = [p.get("prompt_id") for p in prompts]
    titles = [p.get("title") for p in prompts]
    problems = []
    for i, p in enumerate(prompts, 1):
        missing = [k for k in REQUIRED if not p.get(k)]
        if missing:
            problems.append(f"Record {i} missing {missing}")
    dup_ids = [k for k,v in Counter(ids).items() if v > 1]
    if dup_ids:
        problems.append(f"Duplicate prompt IDs: {dup_ids}")
    empty_prompts = [p.get("prompt_id") for p in prompts if not str(p.get("prompt_text", "")).strip()]
    if empty_prompts:
        problems.append(f"Empty prompt_text: {empty_prompts[:10]}")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("normalized_prompt_count") != len(prompts):
        problems.append("Manifest prompt count does not match data count")
    title_dupes = {k:v for k,v in Counter(titles).items() if v > 1}
    report = {
        "prompt_count": len(prompts),
        "duplicate_title_count": len(title_dupes),
        "duplicate_titles": title_dupes,
        "professional_review_required_count": sum(1 for p in prompts if p.get("professional_review_required")),
        "freshness_required_count": sum(1 for p in prompts if p.get("freshness_required")),
        "problems": problems,
        "status": "pass" if not problems else "fail",
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if not problems else 1

if __name__ == "__main__":
    raise SystemExit(main())
