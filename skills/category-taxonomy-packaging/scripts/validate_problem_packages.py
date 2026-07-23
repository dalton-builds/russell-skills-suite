#!/usr/bin/env python3
"""Validate problem-packages.json for source traceability and KB readiness."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REQUIRED = {
    "problem_id",
    "title",
    "category_id",
    "taxonomy_path",
    "source_chat_ids",
    "source_evidence",
    "problem_statement",
    "environment",
    "symptoms",
    "root_cause",
    "steps_taken",
    "failed_attempts",
    "solution",
    "prevention_or_followup",
    "related_problem_ids",
    "confidence",
    "redactions_applied",
}
VALID_STATUSES = {"confirmed", "likely", "unresolved", "not_applicable"}
SECRET_HINT = re.compile(r"(?i)(Authorization:\s*Bearer\s+\S+|api[_-]?key\s*[:=]|password\s*[:=]|-----BEGIN .*PRIVATE KEY-----)")


def load_packages(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        if isinstance(data.get("problem_packages"), list):
            return data["problem_packages"]
        if isinstance(data.get("packages"), list):
            return data["packages"]
    if isinstance(data, list):
        return data
    raise ValueError("Problem packages JSON must be a list or object with problem_packages/packages list.")


def walk_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from walk_strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from walk_strings(item)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate problem packages.")
    parser.add_argument("packages", help="Path to problem-packages.json")
    parser.add_argument("--report", default="problem-package-validation-report.md")
    args = parser.parse_args()

    path = Path(args.packages).expanduser().resolve()
    packages = load_packages(path)
    errors: list[str] = []
    warnings: list[str] = []
    seen = set()

    for i, package in enumerate(packages, start=1):
        pid = package.get("problem_id", f"record {i}")
        missing = REQUIRED - set(package)
        if missing:
            errors.append(f"{pid} missing fields: {sorted(missing)}")
        if not re.fullmatch(r"PROB-\d{6}", str(pid)):
            errors.append(f"Invalid problem_id format: {pid}")
        if pid in seen:
            errors.append(f"Duplicate problem_id: {pid}")
        seen.add(pid)
        if not package.get("taxonomy_path"):
            errors.append(f"{pid} has no taxonomy_path.")
        if not package.get("source_chat_ids"):
            errors.append(f"{pid} has no source_chat_ids.")
        if not package.get("source_evidence"):
            errors.append(f"{pid} has no source_evidence.")
        solution = package.get("solution") or {}
        status = solution.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{pid} has invalid solution.status: {status}")
        if status == "confirmed" and not solution.get("validation"):
            warnings.append(f"{pid} is confirmed but has no validation evidence.")
        confidence = package.get("confidence")
        if not isinstance(confidence, (int, float)) or not (0 <= confidence <= 1):
            errors.append(f"{pid} confidence must be a number between 0 and 1.")
        if SECRET_HINT.search("\n".join(walk_strings(package))):
            errors.append(f"{pid} appears to contain an unredacted secret pattern.")
        if status == "unresolved":
            warnings.append(f"{pid} is unresolved; KB synthesis must not present it as solved.")

    lines = ["# Problem Package Validation Report", "", f"Packages checked: {len(packages)}", "", "## Errors"]
    lines.extend([f"- {e}" for e in errors] or ["- None"])
    lines.extend(["", "## Warnings"])
    lines.extend([f"- {w}" for w in warnings] or ["- None"])
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Errors: {len(errors)}; warnings: {len(warnings)}; report: {args.report}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
