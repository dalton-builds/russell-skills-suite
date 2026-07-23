#!/usr/bin/env python3
"""Rebuild normalized prompt data from the source HTML.

This package already includes normalized data. Use this script after replacing
source/AI_Prompt_Library.html with a newer export. For the full normalization logic used at
build time, see build notes in README.md. This lightweight script extracts and prints the raw DATA array.
"""
from __future__ import annotations
import argparse, json, re
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="source/AI_Prompt_Library.html")
    parser.add_argument("--out", default="data/prompts.raw.json")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    html = (root / args.source).read_text(encoding="utf-8")
    m = re.search(r"const DATA\s*=\s*(\[.*?\]);\s*\n\s*function\s+escHtml", html, re.S)
    if not m:
        raise SystemExit("Could not locate const DATA array in source HTML")
    data = json.loads(m.group(1))
    out = root / args.out
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Extracted {len(data)} raw prompt records to {out}")
    print("Note: run the main project build process to regenerate enriched normalized metadata.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
