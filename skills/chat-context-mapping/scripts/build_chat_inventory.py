#!/usr/bin/env python3
"""Build a heuristic first-pass chat inventory from normalized Markdown chats.

This script is intentionally conservative. It creates draft artifacts for Claude to
review and improve with source-aware judgment.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

SECRET_PATTERNS = [
    re.compile(r"Authorization:\s*Bearer\s+\S+", re.I),
    re.compile(r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*['\"]?[^\s'\"]+"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b(?:10|127)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"),
]

CATEGORY_KEYWORDS = {
    "cybersecurity": ["security", "vulnerability", "incident", "phishing", "siem", "malware", "cve", "alert"],
    "networking": ["dns", "dhcp", "vpn", "firewall", "subnet", "routing", "switch", "connectivity", "latency"],
    "windows-endpoint": ["windows", "registry", "event viewer", "powershell", "gpo", "intune", "endpoint"],
    "identity-access": ["active directory", "entra", "azure ad", "mfa", "sso", "login", "authentication", "permissions"],
    "microsoft-365": ["exchange", "sharepoint", "teams", "onedrive", "microsoft 365", "office 365"],
    "cloud": ["azure", "aws", "gcp", "cloud", "tenant", "subscription", "iam"],
    "programming": ["python", "javascript", "script", "code", "function", "api", "debug", "exception"],
    "documentation": ["kb", "documentation", "article", "runbook", "writeup", "template"],
    "process": ["workflow", "process", "procedure", "checklist", "handoff", "policy"],
    "career-learning": ["intern", "learning", "explain", "study", "career", "interview"],
}

DIRECTION_KEYWORDS = {
    "troubleshooting": ["error", "failed", "not working", "issue", "troubleshoot", "fix", "broken", "cannot", "can't"],
    "implementation": ["build", "create", "write", "configure", "deploy", "install", "setup", "implement"],
    "planning": ["plan", "roadmap", "schedule", "steps", "strategy"],
    "documentation": ["document", "kb", "article", "runbook", "guide"],
    "research": ["research", "compare", "latest", "source", "cite"],
    "review": ["review", "check", "critique", "validate", "audit"],
    "exploratory": ["what is", "how does", "explain", "teach", "understand"],
}

RESOLVED = ["resolved", "fixed", "it works", "worked", "solution", "confirmed", "validated"]
UNRESOLVED = ["still failing", "not fixed", "unresolved", "doesn't work", "does not work", "still broken"]


def read_title_and_body(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    title_match = re.search(r"^#\s+(.+)$", text, re.M)
    title = title_match.group(1).strip() if title_match else path.stem
    return title, text


def detect_direction(text: str) -> str:
    lower = text.lower()
    scores = {label: sum(1 for kw in kws if kw in lower) for label, kws in DIRECTION_KEYWORDS.items()}
    label, score = max(scores.items(), key=lambda item: item[1])
    return label if score else "unknown"


def detect_resolution(text: str) -> str:
    lower = text.lower()
    if any(term in lower for term in UNRESOLVED):
        return "unresolved"
    if any(term in lower for term in RESOLVED):
        return "resolved"
    if "next step" in lower or "follow up" in lower:
        return "partially_resolved"
    if "?" in text and len(text) < 5000:
        return "informational"
    return "unknown"


def detect_categories(text: str) -> list[dict[str, object]]:
    lower = text.lower()
    candidates = []
    for category, keywords in CATEGORY_KEYWORDS.items():
        hits = [kw for kw in keywords if kw in lower]
        if hits:
            confidence = min(0.95, 0.55 + 0.10 * len(hits))
            candidates.append({
                "category": category,
                "confidence": round(confidence, 2),
                "evidence": f"Keyword signals: {', '.join(hits[:5])}",
            })
    if not candidates:
        candidates.append({"category": "needs-review", "confidence": 0.35, "evidence": "No strong keyword signal."})
    return sorted(candidates, key=lambda c: c["confidence"], reverse=True)[:4]


def detect_sensitive_risk(text: str) -> str:
    matches = sum(1 for pattern in SECRET_PATTERNS if pattern.search(text))
    if matches >= 2:
        return "high"
    if matches == 1 or re.search(r"[\w.-]+@[\w.-]+", text):
        return "medium"
    return "low"


def summarize(text: str, limit: int = 450) -> str:
    clean = re.sub(r"```.*?```", "[code block omitted]", text, flags=re.S)
    clean = re.sub(r"\s+", " ", clean).strip()
    clean = re.sub(r"[\w.-]+@[\w.-]+", "<REDACTED_EMAIL>", clean)
    for pattern in SECRET_PATTERNS:
        clean = pattern.sub("<REDACTED_SECRET>", clean)
    return clean[:limit].rstrip() + ("..." if len(clean) > limit else "")


def extract_project_refs(text: str) -> list[str]:
    refs = set()
    for match in re.finditer(r"(?im)^\s*(?:project|proj)\s*[:=-]\s*(.+)$", text):
        refs.add(match.group(1).strip()[:80])
    for match in re.finditer(r"#project[-_a-zA-Z0-9]+", text):
        refs.add(match.group(0))
    return sorted(refs)


def contains_multiple_problems(text: str) -> bool:
    question_count = text.count("?")
    markers = len(re.findall(r"(?i)\b(also|another issue|separate question|second problem|next issue)\b", text))
    return question_count >= 3 or markers >= 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Build heuristic chat inventory artifacts.")
    parser.add_argument("source", help="Directory of normalized Markdown chats")
    parser.add_argument("--output", default="chat-context-output", help="Output directory")
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)

    files = sorted(p for p in source.rglob("*.md") if p.name != "normalization-manifest.json")
    records = []
    categories = defaultdict(list)

    for index, path in enumerate(files, start=1):
        chat_id_match = re.match(r"(CHAT-\d{6})", path.stem)
        chat_id = chat_id_match.group(1) if chat_id_match else f"CHAT-{index:06d}"
        title, text = read_title_and_body(path)
        candidates = detect_categories(text)
        for candidate in candidates:
            categories[candidate["category"]].append(chat_id)
        record = {
            "chat_id": chat_id,
            "source_path": path.as_posix(),
            "source_title": title,
            "created_at": None,
            "modified_at": None,
            "primary_purpose": summarize(text, 180),
            "summary": summarize(text, 450),
            "direction": detect_direction(text),
            "resolution_state": detect_resolution(text),
            "project_refs": extract_project_refs(text),
            "relationship_refs": [],
            "category_candidates": candidates,
            "contains_multiple_problems": contains_multiple_problems(text),
            "sensitive_data_risk": detect_sensitive_risk(text),
            "source_evidence": [{"source_ref": path.as_posix(), "evidence_summary": "Heuristic summary from normalized chat text."}],
        }
        records.append(record)

    (output / "chat-inventory.json").write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")

    md = ["# Chat Inventory", "", f"Total chats: {len(records)}", ""]
    for r in records:
        md.extend([
            f"## {r['chat_id']} - {r['source_title']}",
            "",
            f"- Source: `{r['source_path']}`",
            f"- Direction: `{r['direction']}`",
            f"- Resolution state: `{r['resolution_state']}`",
            f"- Sensitive-data risk: `{r['sensitive_data_risk']}`",
            f"- Contains multiple problems: `{str(r['contains_multiple_problems']).lower()}`",
            f"- Primary purpose: {r['primary_purpose']}",
            "- Category candidates:",
        ])
        for c in r["category_candidates"]:
            md.append(f"  - {c['category']} ({c['confidence']}): {c['evidence']}")
        md.append("")
    (output / "chat-inventory.md").write_text("\n".join(md), encoding="utf-8")

    cat_md = ["# Category Map", ""]
    for i, (category, chat_ids) in enumerate(sorted(categories.items()), start=1):
        cat_md.extend([
            f"## CAT-{i:06d} - {category}",
            "",
            f"Definition: Chats with evidence for `{category}`.",
            "",
            "Inclusion rules:",
            f"- Include chats whose category candidates list `{category}`.",
            "",
            "Exclusion rules:",
            "- Exclude chats where the category appears only as unrelated background context.",
            "",
            "Chats:",
        ])
        cat_md.extend(f"- {chat_id}" for chat_id in sorted(set(chat_ids)))
        cat_md.extend(["", "Confidence: heuristic first pass", ""])
    (output / "category-map.md").write_text("\n".join(cat_md), encoding="utf-8")

    rel_md = ["# Relationship Map", "", "No deterministic relationships were inferred. Review chats for duplicates, continuations, and same-project links.", ""]
    (output / "relationship-map.md").write_text("\n".join(rel_md), encoding="utf-8")

    redacted_count = sum(1 for r in records if r["sensitive_data_risk"] in {"medium", "high"})
    if redacted_count:
        report = ["# Redaction Report", "", f"Chats with medium/high sensitive-data risk: {redacted_count}", "", "Review these records before public reuse.", ""]
        for r in records:
            if r["sensitive_data_risk"] in {"medium", "high"}:
                report.append(f"- {r['chat_id']}: {r['sensitive_data_risk']} risk in `{r['source_path']}`")
        (output / "redaction-report.md").write_text("\n".join(report), encoding="utf-8")

    print(f"Wrote inventory artifacts to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
