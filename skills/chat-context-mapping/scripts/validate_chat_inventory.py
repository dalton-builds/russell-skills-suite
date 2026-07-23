#!/usr/bin/env python3
"""Validate chat-inventory.json for required fields and safe summaries."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REQUIRED = {
    "chat_id",
    "source_path",
    "primary_purpose",
    "summary",
    "direction",
    "resolution_state",
    "category_candidates",
    "sensitive_data_risk",
    "source_evidence",
}
VALID_DIRECTIONS = {"exploratory", "troubleshooting", "implementation", "planning", "documentation", "research", "review", "unknown"}
VALID_STATES = {"resolved", "partially_resolved", "unresolved", "informational", "unknown"}
SECRET_HINT = re.compile(r"(?i)(Authorization:\s*Bearer\s+\S+|api[_-]?key\s*[:=]|password\s*[:=]|-----BEGIN .*PRIVATE KEY-----)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate chat inventory JSON.")
    parser.add_argument("inventory", help="Path to chat-inventory.json")
    parser.add_argument("--report", default="chat-inventory-validation-report.md")
    args = parser.parse_args()

    path = Path(args.inventory).expanduser().resolve()
    records = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(records, list):
        errors.append("Inventory must be a JSON list.")
        records = []

    seen = set()
    for i, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            errors.append(f"Record {i} is not an object.")
            continue
        missing = REQUIRED - set(record)
        if missing:
            errors.append(f"{record.get('chat_id', f'record {i}')} missing fields: {sorted(missing)}")
        chat_id = record.get("chat_id")
        if chat_id in seen:
            errors.append(f"Duplicate chat_id: {chat_id}")
        seen.add(chat_id)
        if not re.fullmatch(r"CHAT-\d{6}", str(chat_id)):
            errors.append(f"Invalid chat_id format: {chat_id}")
        if record.get("direction") not in VALID_DIRECTIONS:
            errors.append(f"{chat_id} has invalid direction: {record.get('direction')}")
        if record.get("resolution_state") not in VALID_STATES:
            errors.append(f"{chat_id} has invalid resolution_state: {record.get('resolution_state')}")
        if not record.get("category_candidates"):
            errors.append(f"{chat_id} has no category candidates.")
        if not record.get("source_evidence"):
            errors.append(f"{chat_id} has no source evidence.")
        combined_text = f"{record.get('summary', '')} {record.get('primary_purpose', '')}"
        if SECRET_HINT.search(combined_text):
            errors.append(f"{chat_id} summary appears to contain an unredacted secret pattern.")
        if record.get("sensitive_data_risk") in {"medium", "high"}:
            warnings.append(f"{chat_id} has {record.get('sensitive_data_risk')} sensitive-data risk; review redactions.")

    lines = ["# Chat Inventory Validation Report", "", f"Records checked: {len(records)}", "", "## Errors"]
    lines.extend([f"- {e}" for e in errors] or ["- None"])
    lines.extend(["", "## Warnings"])
    lines.extend([f"- {w}" for w in warnings] or ["- None"])
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Errors: {len(errors)}; warnings: {len(warnings)}; report: {args.report}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
