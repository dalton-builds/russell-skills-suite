#!/usr/bin/env python3
"""Search Russell AI Prompt Library.

Deterministic stdlib-only search for the russell-prompt-library Claude Skill.
Returns JSON by default so Claude can reliably parse results.
"""
from __future__ import annotations
import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "prompts.normalized.json"
CATEGORY_ALIASES = ROOT / "data" / "category_aliases.json"
ROLE_ALIASES = ROOT / "data" / "role_aliases.json"
TOOL_ALIASES = ROOT / "data" / "tool_aliases.json"

STOPWORDS = set("""a an and are as at be by for from have in into is it my of on or our please that the then this to with without your you we i if any all over under each through using use create read write draft give make save include includes including based need needs want help prompt prompts find for me about the""".split())

FIELD_WEIGHTS = {
    "title": 4.0,
    "what_youll_get": 3.0,
    "tags": 2.2,
    "output_types": 1.8,
    "domain_category": 1.5,
    "prompt_text": 1.0,
    "roles": 1.0,
}

OUTPUT_ALIASES = {
    "excel": "spreadsheet", "xlsx": "spreadsheet", "workbook": "spreadsheet", "tracker": "spreadsheet", "dashboard": "spreadsheet",
    "email": "email", "reply": "email", "newsletter": "email",
    "report": "report", "summary": "report", "brief": "report", "memo": "report",
    "slides": "presentation", "deck": "presentation", "powerpoint": "presentation", "presentation": "presentation",
    "checklist": "checklist", "log": "checklist", "register": "checklist",
    "sop": "policy", "policy": "policy", "procedure": "policy",
    "proposal": "proposal", "rfp": "proposal", "sow": "proposal",
    "rfi": "construction_document", "submittal": "construction_document", "change order": "construction_document",
}


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def tokenize(text: str) -> List[str]:
    return [t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(t) > 1 and t not in STOPWORDS]


def normalize_phrase(value: str, aliases: Dict[str, str]) -> str:
    if not value:
        return ""
    raw = value.strip()
    low = raw.lower()
    if low in aliases:
        return aliases[low]
    # exact case-insensitive alias fallback
    for k, v in aliases.items():
        if low == k.lower() or low == v.lower():
            return v
    return raw


def text_for_field(prompt: Dict[str, Any], field: str) -> str:
    value = prompt.get(field, "")
    if isinstance(value, list):
        return " ".join(str(v) for v in value)
    return str(value or "")


def token_score(query_tokens: List[str], field_text: str) -> float:
    if not query_tokens:
        return 0.0
    field_lower = (field_text or "").lower()
    field_tokens = set(tokenize(field_text))
    if not field_tokens and not field_lower:
        return 0.0
    score = 0.0
    for token in query_tokens:
        if token in field_tokens:
            score += 1.0
        elif token in field_lower:
            score += 0.65
        else:
            # simple singular/plural stemming
            stem = token[:-1] if token.endswith("s") else token
            if stem and stem in field_tokens:
                score += 0.75
    return score / max(1, len(query_tokens))


def phrase_bonus(query: str, prompt: Dict[str, Any]) -> float:
    q = (query or "").lower().strip()
    if not q:
        return 0.0
    title = prompt.get("title", "").lower()
    what = prompt.get("what_youll_get", "").lower()
    if q == title:
        return 0.18
    if q in title:
        return 0.12
    if q in what:
        return 0.08
    return 0.0


def filter_match(prompt: Dict[str, Any], category: str, role: str, tool: str, difficulty: str, output_type: str) -> Tuple[bool, List[str], float]:
    reasons: List[str] = []
    boost = 0.0

    if category:
        cat_ok = category.lower() in {prompt.get("domain_category", "").lower(), prompt.get("original_category", "").lower(), prompt.get("platform_category", "").lower()}
        if not cat_ok:
            return False, reasons, boost
        reasons.append(f"category match: {category}")
        boost += 0.16

    if role:
        roles = [r.lower() for r in prompt.get("roles", [])]
        if role.lower() not in roles:
            # Do not hard reject if role unknown-like; just no boost.
            return False, reasons, boost
        reasons.append(f"role match: {role}")
        boost += 0.10

    if tool:
        tool_vals = [prompt.get("platform_category", "")] + prompt.get("recommended_tools", [])
        if tool.lower() not in [t.lower() for t in tool_vals]:
            return False, reasons, boost
        reasons.append(f"tool fit: {tool}")
        boost += 0.08

    if difficulty:
        if prompt.get("difficulty", "").lower() != difficulty.lower():
            return False, reasons, boost
        reasons.append(f"difficulty match: {difficulty}")
        boost += 0.04

    if output_type:
        output_vals = [o.lower() for o in prompt.get("output_types", [])]
        if output_type.lower() not in output_vals:
            return False, reasons, boost
        reasons.append(f"output match: {output_type}")
        boost += 0.08

    return True, reasons, boost


def score_prompt(query: str, prompt: Dict[str, Any], filter_reasons: List[str], filter_boost: float) -> Tuple[float, List[str]]:
    q_tokens = tokenize(query)
    weighted_sum = 0.0
    weight_total = 0.0
    field_matches: List[Tuple[str, float]] = []
    for field, weight in FIELD_WEIGHTS.items():
        s = token_score(q_tokens, text_for_field(prompt, field))
        weighted_sum += weight * s
        weight_total += weight
        if s >= 0.33:
            field_matches.append((field, s))
    base = weighted_sum / max(1.0, weight_total)
    score = min(1.0, base + filter_boost + phrase_bonus(query, prompt))
    # Slightly penalize risky prompts if query doesn't imply a risky domain, to avoid over-recommending legal/finance/safety prompts.
    risk_terms = {"contract", "tax", "finance", "financial", "safety", "osha", "code", "claim", "legal", "hr", "payroll", "permit", "change", "order"}
    if prompt.get("professional_review_required") and not (set(q_tokens) & risk_terms):
        score = max(0.0, score - 0.03)
    reasons = list(filter_reasons)
    for field, s in sorted(field_matches, key=lambda x: x[1], reverse=True)[:3]:
        reasons.append(f"{field} text match")
    if not reasons and score > 0:
        reasons.append("general text similarity")
    return score, reasons


def match_tier(score: float) -> str:
    if score >= 0.78:
        return "strong"
    if score >= 0.58:
        return "good"
    if score >= 0.38:
        return "possible"
    return "weak"


def main() -> int:
    parser = argparse.ArgumentParser(description="Search Russell AI Prompt Library")
    parser.add_argument("--query", required=True, help="User use case or natural language search query")
    parser.add_argument("--category", default="", help="Domain category or alias")
    parser.add_argument("--role", default="", help="Role or alias")
    parser.add_argument("--tool", default="", help="Target platform/tool or alias")
    parser.add_argument("--difficulty", default="", choices=["", "Beginner", "Intermediate", "Advanced"], help="Difficulty filter")
    parser.add_argument("--output-type", default="", help="Output type or alias, such as email, report, spreadsheet, deck")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--include-full-prompt", action="store_true", help="Include full prompt text in JSON output")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()

    prompts = load_json(DATA_PATH, [])
    cat_aliases = load_json(CATEGORY_ALIASES, {})
    role_aliases = load_json(ROLE_ALIASES, {})
    tool_aliases = load_json(TOOL_ALIASES, {})

    category = normalize_phrase(args.category, cat_aliases)
    role = normalize_phrase(args.role, role_aliases)
    tool = normalize_phrase(args.tool, tool_aliases)
    output_type = normalize_phrase(args.output_type, OUTPUT_ALIASES)

    scored = []
    for prompt in prompts:
        ok, reasons, boost = filter_match(prompt, category, role, tool, args.difficulty, output_type)
        if not ok:
            continue
        score, why = score_prompt(args.query, prompt, reasons, boost)
        if score <= 0.05:
            continue
        result = {
            "prompt_id": prompt["prompt_id"],
            "title": prompt["title"],
            "score": round(score, 4),
            "match_tier": match_tier(score),
            "domain_category": prompt["domain_category"],
            "platform_category": prompt["platform_category"],
            "recommended_tools": prompt.get("recommended_tools", []),
            "roles": prompt.get("roles", []),
            "difficulty": prompt.get("difficulty"),
            "time_saved": prompt.get("time_saved"),
            "what_youll_get": prompt.get("what_youll_get"),
            "output_types": prompt.get("output_types", []),
            "input_requirements": prompt.get("input_requirements", []),
            "capabilities_required": prompt.get("capabilities_required", []),
            "risk_flags": prompt.get("risk_flags", []),
            "freshness_required": prompt.get("freshness_required", False),
            "professional_review_required": prompt.get("professional_review_required", False),
            "why": "; ".join(dict.fromkeys(why)),
        }
        if args.include_full_prompt:
            result["prompt_text"] = prompt.get("prompt_text", "")
        else:
            preview = prompt.get("prompt_text", "")[:300]
            result["prompt_preview"] = preview + ("..." if len(prompt.get("prompt_text", "")) > 300 else "")
        scored.append(result)

    scored.sort(key=lambda r: r["score"], reverse=True)
    results = scored[: max(1, args.top_k)]
    response = {
        "query": args.query,
        "filters_applied": {
            "category": category,
            "role": role,
            "tool": tool,
            "difficulty": args.difficulty,
            "output_type": output_type,
        },
        "result_count": len(results),
        "results": results,
        "followup_options": [
            "Show the full best-match prompt",
            "Customize the best prompt for my situation",
            "Show all recommended prompts",
            "Find more like these",
            "Build a workflow from these prompts",
        ],
    }

    if args.format == "json":
        print(json.dumps(response, indent=2, ensure_ascii=False))
    else:
        print(f"Found {len(results)} result(s) for: {args.query}\n")
        for i, r in enumerate(results, 1):
            print(f"{i}. {r['title']} ({r['prompt_id']})")
            print(f"   Score: {r['score']} | Tier: {r['match_tier']}")
            print(f"   Category: {r['domain_category']} | Tool: {r['platform_category']}")
            print(f"   Why: {r['why']}")
            if r.get("risk_flags"):
                print(f"   Watch-outs: {', '.join(r['risk_flags'])}")
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
