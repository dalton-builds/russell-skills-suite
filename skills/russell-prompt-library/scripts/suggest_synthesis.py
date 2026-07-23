#!/usr/bin/env python3
"""Suggest secondary synthesis candidates for Russell Prompt Library results.

This script does not generate the synthesized prompt text. It identifies compatible source prompts and
returns a structured synthesis plan for Claude to use after existing library prompts are shown.
"""
from __future__ import annotations
import argparse
import json
import re
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "prompts.normalized.json"
REL_PATH = ROOT / "data" / "prompt_relationships.json"

STOPWORDS = set("""a an and are as at be by for from in into is it my of on or our that the this to with your you we i if any all using use create read write draft give make save include includes based need needs want help prompt prompts find me about""".split())


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def tokenize(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(t) > 1 and t not in STOPWORDS}


def compatibility(a: Dict[str, Any], b: Dict[str, Any], query_tokens: set[str]) -> Tuple[float, List[str]]:
    reasons: List[str] = []
    score = 0.0
    if a["prompt_id"] == b["prompt_id"]:
        return -1.0, []
    if set(a.get("roles", [])) & set(b.get("roles", [])):
        score += 0.18
        reasons.append("role overlap")
    if a.get("domain_category") == b.get("domain_category"):
        score += 0.22
        reasons.append("same domain category")
    if set(a.get("output_types", [])) & set(b.get("output_types", [])):
        score += 0.18
        reasons.append("compatible output type")
    if a.get("platform_category") == b.get("platform_category"):
        score += 0.12
        reasons.append("same platform fit")
    if query_tokens:
        atok = tokenize(a.get("title", "") + " " + a.get("what_youll_get", "") + " " + " ".join(a.get("tags", [])))
        btok = tokenize(b.get("title", "") + " " + b.get("what_youll_get", "") + " " + " ".join(b.get("tags", [])))
        if atok & query_tokens:
            score += 0.10
        if btok & query_tokens:
            score += 0.10
        if atok & btok:
            score += min(0.15, len(atok & btok) / 20)
            reasons.append("topic overlap")
    # Penalize risky mixing unless the risks are aligned.
    arisks = set(a.get("risk_flags", []))
    brisks = set(b.get("risk_flags", []))
    if arisks or brisks:
        if arisks & brisks:
            score += 0.04
            reasons.append("aligned review flags")
        else:
            score -= 0.08
            reasons.append("mixed risk domains; review carefully")
    # Penalize conflicting platform-specific prompts.
    if a.get("platform_category") != b.get("platform_category") and a.get("domain_category") == "Tool-Specific Guidance" and b.get("domain_category") == "Tool-Specific Guidance":
        score -= 0.25
        reasons.append("different platform-specific guidance")
    return max(0.0, min(1.0, score)), reasons


def synthesis_type(a: Dict[str, Any], b: Dict[str, Any]) -> str:
    outs = set(a.get("output_types", [])) | set(b.get("output_types", []))
    titles = (a.get("title", "") + " " + b.get("title", "")).lower()
    if "workflow" in titles or "onboarding" in titles or "sequence" in titles or len(outs) > 2:
        return "workflow_bundle"
    if a.get("platform_category") != b.get("platform_category"):
        return "tool_translation_or_bridge"
    if a.get("professional_review_required") or b.get("professional_review_required"):
        return "risk_hardened_variant"
    return "combine_and_adapt"


def main() -> int:
    parser = argparse.ArgumentParser(description="Suggest secondary synthesis candidates")
    parser.add_argument("--query", required=True)
    parser.add_argument("--source-ids", default="", help="Comma-separated prompt IDs already recommended by search")
    parser.add_argument("--top-k", type=int, default=3)
    args = parser.parse_args()

    prompts = load_json(DATA_PATH, [])
    by_id = {p["prompt_id"]: p for p in prompts}
    query_tokens = tokenize(args.query)
    source_ids = [s.strip() for s in args.source_ids.split(",") if s.strip()]
    if source_ids:
        base_prompts = [by_id[s] for s in source_ids if s in by_id]
    else:
        # fallback: use high text-overlap prompts from the whole library
        scored = []
        for p in prompts:
            ptok = tokenize(p.get("title", "") + " " + p.get("what_youll_get", "") + " " + " ".join(p.get("tags", [])))
            score = len(ptok & query_tokens)
            if score:
                scored.append((score, p))
        base_prompts = [p for _, p in sorted(scored, key=lambda x: x[0], reverse=True)[:8]]

    candidates = []
    for a, b in combinations(base_prompts, 2):
        score, reasons = compatibility(a, b, query_tokens)
        if score < 0.35:
            continue
        risks = sorted(set(a.get("risk_flags", [])) | set(b.get("risk_flags", [])))
        capabilities = sorted(set(a.get("capabilities_required", [])) | set(b.get("capabilities_required", [])))
        candidates.append({
            "synthesis_type": synthesis_type(a, b),
            "compatibility_score": round(score, 4),
            "source_prompt_ids": [a["prompt_id"], b["prompt_id"]],
            "source_prompt_titles": [a["title"], b["title"]],
            "why_synthesize": "; ".join(dict.fromkeys(reasons)) or "compatible source prompts",
            "risk_flags": risks,
            "capabilities_required": capabilities,
            "label_required": "Synthesized secondary recommendation — not an approved library prompt",
        })
    candidates.sort(key=lambda c: c["compatibility_score"], reverse=True)
    print(json.dumps({"query": args.query, "candidate_count": min(len(candidates), args.top_k), "candidates": candidates[:args.top_k]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
