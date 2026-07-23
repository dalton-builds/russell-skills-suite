#!/usr/bin/env python3
"""Compile problem packages into a draft Markdown knowledge base."""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path


def load_packages(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return data.get("problem_packages") or data.get("packages") or []
    return []


def slug(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "article"


def safe_list(items) -> list[str]:
    if not items:
        return ["Not documented in source material."]
    return [str(item) for item in items]


def article_id(index: int) -> str:
    return f"KB-{index:06d}"


def render_list(items) -> list[str]:
    return [f"- {item}" for item in safe_list(items)]


def render_article(kb_id: str, package: dict, related_map: dict[str, str]) -> str:
    solution = package.get("solution") or {}
    env = package.get("environment") or {}
    status = solution.get("status", "unknown")
    review_status = "unresolved" if status == "unresolved" else "ready_for_review"
    if status == "likely" or package.get("confidence", 0) < 0.7:
        review_status = "needs_source_check"

    lines = [
        f"## {kb_id} - {package.get('title', 'Untitled article')}",
        "",
        f"**Problem package:** {package.get('problem_id')}  ",
        f"**Review status:** {review_status}  ",
        f"**Confidence:** {package.get('confidence', 'unknown')}  ",
        f"**Source trace:** {', '.join(package.get('source_chat_ids', []))}, {package.get('problem_id')}",
        "",
        "### Summary",
        "",
        package.get("problem_statement", "No problem statement documented."),
        "",
        "### Applies to",
        "",
    ]
    applies = []
    for key in ("systems", "tools", "versions"):
        applies.extend(env.get(key) or [])
    lines.extend(render_list(applies))
    lines.extend(["", "### Symptoms", ""])
    lines.extend(render_list(package.get("symptoms")))
    lines.extend(["", "### Environment", ""])
    lines.extend([
        f"- Systems: {', '.join(safe_list(env.get('systems')))}",
        f"- Tools: {', '.join(safe_list(env.get('tools')))}",
        f"- Versions: {', '.join(safe_list(env.get('versions')))}",
        f"- Constraints: {', '.join(safe_list(env.get('constraints')))}",
    ])
    lines.extend(["", "### Cause", "", package.get("root_cause") or "Unknown from source material.", "", "### Resolution", ""])
    if status == "unresolved":
        lines.append("> No confirmed resolution was present in the source material. Use the follow-up steps below for investigation.")
    elif solution.get("procedure"):
        for i, step in enumerate(solution.get("procedure"), start=1):
            lines.append(f"{i}. {step}")
    else:
        lines.append(solution.get("summary") or "No procedure documented in source material.")
    lines.extend(["", "### Verification", ""])
    lines.extend(render_list(solution.get("validation")))
    lines.extend(["", "### Rollback or recovery", "", "- Not documented in source material.", "", "### Prevention or follow-up", ""])
    lines.extend(render_list(package.get("prevention_or_followup")))
    lines.extend(["", "### Related articles", ""])
    related = []
    for pid in package.get("related_problem_ids") or []:
        if pid in related_map:
            related.append(f"{related_map[pid]} for {pid}")
    lines.extend(render_list(related))
    lines.extend(["", "### Notes", ""])
    if status == "likely":
        lines.append("- Solution is likely but not confirmed by source validation.")
    elif status == "unresolved":
        lines.append("- Keep this article in the unresolved/open items section until validated.")
    else:
        lines.append("- Review source trace before publishing outside the intended audience.")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build knowledge-base.md from problem packages.")
    parser.add_argument("packages", help="Path to problem-packages.json")
    parser.add_argument("--output", default="knowledge-base.md")
    parser.add_argument("--index", default="kb-index.json")
    parser.add_argument("--scope", default="Selected chat category")
    parser.add_argument("--audience", default="User review")
    args = parser.parse_args()

    packages = load_packages(Path(args.packages).expanduser().resolve())
    kb_ids = {pkg.get("problem_id"): article_id(i) for i, pkg in enumerate(packages, start=1)}
    category_counts = defaultdict(int)
    unresolved = []

    for pkg in packages:
        key = " > ".join(pkg.get("taxonomy_path") or [pkg.get("category_id", "Uncategorized")])
        category_counts[key] += 1
        if (pkg.get("solution") or {}).get("status") == "unresolved":
            unresolved.append(pkg)

    lines = [
        "# Knowledge Base",
        "",
        "Generated: `<GENERATED_DATE>`",
        f"Scope: {args.scope}",
        f"Audience: {args.audience}",
        "Source: problem packages generated from chat exports",
        "",
        "## Table of contents",
        "",
        "- [Category index](#category-index)",
        "- [Article index](#article-index)",
        "- [Troubleshooting matrix](#troubleshooting-matrix)",
        "- [Articles](#articles)",
        "- [Unresolved and open items](#unresolved-and-open-items)",
        "- [Source traceability appendix](#source-traceability-appendix)",
        "- [Redaction summary](#redaction-summary)",
        "",
        "## Category index",
        "",
    ]
    for category, count in sorted(category_counts.items()):
        lines.append(f"- {category}: {count} article(s)")
    lines.extend(["", "## Article index", "", "| Article ID | Title | Problem ID | Status | Confidence |", "| --- | --- | --- | --- | --- |"])
    for pkg in packages:
        status = (pkg.get("solution") or {}).get("status", "unknown")
        lines.append(f"| {kb_ids[pkg.get('problem_id')]} | {pkg.get('title', 'Untitled')} | {pkg.get('problem_id')} | {status} | {pkg.get('confidence', 'unknown')} |")
    lines.extend(["", "## Troubleshooting matrix", "", "| Symptom | Cause | Article | Status |", "| --- | --- | --- | --- |"])
    for pkg in packages:
        symptom = (pkg.get("symptoms") or ["Not documented"])[0]
        cause = pkg.get("root_cause") or "Unknown"
        status = (pkg.get("solution") or {}).get("status", "unknown")
        lines.append(f"| {symptom} | {cause} | {kb_ids[pkg.get('problem_id')]} | {status} |")
    lines.extend(["", "## Articles", ""])
    for pkg in packages:
        lines.append(render_article(kb_ids[pkg.get("problem_id")], pkg, kb_ids))
        lines.append("")
    lines.extend(["", "## Unresolved and open items", ""])
    if unresolved:
        for pkg in unresolved:
            lines.append(f"- {kb_ids[pkg.get('problem_id')]} / {pkg.get('problem_id')}: {pkg.get('title')}")
    else:
        lines.append("- None documented in the provided problem packages.")
    lines.extend(["", "## Source traceability appendix", ""])
    for pkg in packages:
        lines.append(f"- {kb_ids[pkg.get('problem_id')]}: {pkg.get('problem_id')} from {', '.join(pkg.get('source_chat_ids', []))}")
    lines.extend(["", "## Redaction summary", "", "- Review problem package `redactions_applied` fields and any separate `redaction-report.md` before publishing.", ""])

    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    index = [{"article_id": kb_ids[p.get("problem_id")], "problem_id": p.get("problem_id"), "title": p.get("title")} for p in packages]
    Path(args.index).write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"Wrote {args.output} and {args.index}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
