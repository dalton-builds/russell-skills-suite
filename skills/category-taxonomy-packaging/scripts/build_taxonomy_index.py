#!/usr/bin/env python3
"""Build taxonomy.md and taxonomy-index.json from problem-packages.json."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path


def load_packages(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return data.get("problem_packages") or data.get("packages") or []
    return []


def insert(tree: dict, path_parts: list[str], problem: dict) -> None:
    node = tree
    for part in path_parts or ["Uncategorized"]:
        node = node.setdefault(part, {})
    node.setdefault("__problems__", []).append({"problem_id": problem.get("problem_id"), "title": problem.get("title")})


def render_tree(node: dict, depth: int = 0) -> list[str]:
    lines: list[str] = []
    for key in sorted(k for k in node if k != "__problems__"):
        lines.append(f"{'  ' * depth}- {key}")
        lines.extend(render_tree(node[key], depth + 1))
    for problem in node.get("__problems__", []):
        lines.append(f"{'  ' * depth}- {problem['problem_id']} - {problem['title']}")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Build taxonomy index from problem packages.")
    parser.add_argument("packages", help="Path to problem-packages.json")
    parser.add_argument("--output-dir", default=".")
    parser.add_argument("--category", default="Selected category")
    args = parser.parse_args()

    packages = load_packages(Path(args.packages).expanduser().resolve())
    output = Path(args.output_dir).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)

    tree: dict = {}
    by_status = defaultdict(list)
    for package in packages:
        insert(tree, package.get("taxonomy_path") or [], package)
        status = ((package.get("solution") or {}).get("status") or "unknown")
        by_status[status].append(package.get("problem_id"))

    (output / "taxonomy-index.json").write_text(json.dumps({"tree": tree, "solution_status": by_status}, indent=2), encoding="utf-8")

    lines = [f"# Taxonomy for {args.category}", "", "## Taxonomy tree", ""]
    lines.extend(render_tree(tree) or ["- No problem packages found."])
    lines.extend(["", "## Solution status counts", ""])
    for status, ids in sorted(by_status.items()):
        lines.append(f"- {status}: {len(ids)}")
    (output / "taxonomy.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote taxonomy artifacts to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
