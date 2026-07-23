#!/usr/bin/env python3
"""Validate a compiled knowledge-base.md for structure, traceability, and secret leakage."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REQUIRED_HEADINGS = [
    "# Knowledge Base",
    "## Table of contents",
    "## Category index",
    "## Article index",
    "## Troubleshooting matrix",
    "## Articles",
    "## Unresolved and open items",
    "## Source traceability appendix",
    "## Redaction summary",
]
SECRET_HINT = re.compile(r"(?i)(Authorization:\s*Bearer\s+\S+|api[_-]?key\s*[:=]|password\s*[:=]|-----BEGIN .*PRIVATE KEY-----)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate knowledge-base.md.")
    parser.add_argument("knowledge_base", help="Path to knowledge-base.md")
    parser.add_argument("--packages", help="Optional problem-packages.json for coverage check")
    parser.add_argument("--report", default="kb-review-report.md")
    args = parser.parse_args()

    text = Path(args.knowledge_base).read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    warnings: list[str] = []

    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            errors.append(f"Missing required heading: {heading}")
    if SECRET_HINT.search(text):
        errors.append("Knowledge base appears to contain an unredacted secret pattern.")
    if "Source trace:" not in text and "## Source traceability appendix" not in text:
        errors.append("Knowledge base lacks source traceability.")
    if "Generated: `<GENERATED_DATE>`" not in text:
        warnings.append("Generated date placeholder is missing or hardcoded.")

    package_count = None
    article_count = len(re.findall(r"^## KB-\d{6}\s+-", text, flags=re.M))
    if args.packages:
        data = json.loads(Path(args.packages).read_text(encoding="utf-8"))
        if isinstance(data, dict):
            packages = data.get("problem_packages") or data.get("packages") or []
        else:
            packages = data
        package_count = len(packages)
        if article_count < package_count:
            errors.append(f"Article count ({article_count}) is less than package count ({package_count}).")

    lines = ["# KB Review Report", "", "## Summary", ""]
    lines.extend([
        f"- Articles detected: {article_count}",
        f"- Problem packages expected: {package_count if package_count is not None else 'not checked'}",
        f"- Errors: {len(errors)}",
        f"- Warnings: {len(warnings)}",
        "",
        "## Errors",
    ])
    lines.extend([f"- {e}" for e in errors] or ["- None"])
    lines.extend(["", "## Warnings"])
    lines.extend([f"- {w}" for w in warnings] or ["- None"])
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Errors: {len(errors)}; warnings: {len(warnings)}; report: {args.report}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
