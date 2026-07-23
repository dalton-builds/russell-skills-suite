# Shared Schemas for Chat-to-KB Skills

Use these schemas as the contract between the three skills. Preserve the fields even when values are unknown; use `unknown`, `null`, empty arrays, or low confidence rather than inventing content.

## Artifact flow

1. `chat-context-mapping` produces `chat-inventory.json`, `chat-inventory.md`, `category-map.md`, and `relationship-map.md`.
2. `category-taxonomy-packaging` consumes the inventory/category artifacts and produces `taxonomy.md`, `problem-packages.json`, `problem-packages.md`, `deduplication-report.md`, and `unresolved-items.md`.
3. `kb-article-synthesis` consumes problem packages and produces `knowledge-base.md`, `kb-review-report.md`, and optionally `kb-index.json`.

## Chat record schema

```json
{
  "chat_id": "CHAT-000001",
  "source_path": "exports/example-chat.md",
  "source_title": "string_or_null",
  "created_at": "string_or_null",
  "modified_at": "string_or_null",
  "primary_purpose": "string",
  "summary": "string",
  "direction": "exploratory|troubleshooting|implementation|planning|documentation|research|review|unknown",
  "resolution_state": "resolved|partially_resolved|unresolved|informational|unknown",
  "project_refs": ["string"],
  "relationship_refs": [
    {
      "related_chat_id": "CHAT-000002",
      "relationship_type": "duplicate|continuation|prerequisite|follow_up|same_project|same_root_cause|contradiction|unknown",
      "evidence": "brief paraphrased evidence"
    }
  ],
  "category_candidates": [
    {
      "category": "string",
      "confidence": 0.0,
      "evidence": "brief paraphrased evidence"
    }
  ],
  "contains_multiple_problems": true,
  "sensitive_data_risk": "low|medium|high",
  "source_evidence": [
    {
      "source_ref": "filename, chat id, message index, or line range",
      "evidence_summary": "brief paraphrase"
    }
  ]
}
```

## Category schema

```json
{
  "category_id": "CAT-000001",
  "category_name": "string",
  "definition": "string",
  "inclusion_rules": ["string"],
  "exclusion_rules": ["string"],
  "chat_ids": ["CHAT-000001"],
  "related_categories": [
    {
      "category_id": "CAT-000002",
      "relationship": "overlaps|parent|child|sibling|depends_on|unknown"
    }
  ],
  "confidence": 0.0
}
```

## Problem package schema

```json
{
  "problem_id": "PROB-000001",
  "title": "string",
  "category_id": "CAT-000001",
  "taxonomy_path": ["Domain", "Subdomain", "Problem Class", "Specific Issue"],
  "source_chat_ids": ["CHAT-000001"],
  "source_evidence": [
    {
      "source_ref": "chat/file/message reference",
      "evidence_summary": "brief paraphrase",
      "supports": "problem_statement|step|solution|validation|constraint"
    }
  ],
  "problem_statement": "complete problem statement",
  "environment": {
    "systems": ["string"],
    "tools": ["string"],
    "versions": ["string"],
    "constraints": ["string"]
  },
  "symptoms": ["string"],
  "root_cause": "string_or_unknown",
  "steps_taken": [
    {
      "step_number": 1,
      "action": "string",
      "result": "string",
      "source_ref": "string"
    }
  ],
  "failed_attempts": [
    {
      "attempt": "string",
      "why_it_failed_or_was_rejected": "string_or_unknown"
    }
  ],
  "solution": {
    "status": "confirmed|likely|unresolved|not_applicable",
    "summary": "string",
    "procedure": ["string"],
    "validation": ["string"]
  },
  "prevention_or_followup": ["string"],
  "related_problem_ids": ["PROB-000002"],
  "confidence": 0.0,
  "redactions_applied": true
}
```

## KB article schema

```json
{
  "article_id": "KB-000001",
  "problem_id": "PROB-000001",
  "title": "string",
  "summary": "string",
  "applies_to": ["string"],
  "symptoms": ["string"],
  "cause": "string",
  "resolution": ["string"],
  "verification": ["string"],
  "rollback_or_recovery": ["string"],
  "notes": ["string"],
  "related_articles": ["KB-000002"],
  "source_trace": ["CHAT-000001", "PROB-000001"],
  "confidence": 0.0,
  "review_status": "ready_for_review|needs_source_check|unresolved"
}
```

## Confidence convention

- `0.90-1.00`: directly supported by explicit source evidence.
- `0.70-0.89`: strongly implied by multiple source signals.
- `0.50-0.69`: plausible but should be reviewed.
- `<0.50`: weak evidence; mark as uncertain or unresolved.

## Source trace convention

Prefer references such as `CHAT-000014 message 7`, `networking-chat.md lines 30-52`, or `problem-packages.json PROB-000009`. Do not cite raw sensitive values.
