# Recommendation Schema

Use this schema for every prompt recommendation.

```json
{
  "recommendation_type": "existing_prompt | adapted_prompt | synthesized_secondary_recommendation | new_prompt_idea",
  "rank": 1,
  "confidence": 0.0,
  "prompt_id": "RPL-XXX-000",
  "title": "string",
  "category": "string",
  "platform": "string",
  "roles": [],
  "difficulty": "Beginner | Intermediate | Advanced",
  "time_saved": "string",
  "why_this_matches": "string",
  "best_for": "string",
  "not_best_for": "string",
  "required_inputs": [],
  "output_artifacts": [],
  "capabilities_required": [],
  "risk_flags": [],
  "source_prompt_ids": [],
  "user_action": "Copy this prompt | Use as a starting point | Review before sending | Needs expert review"
}
```

## Confidence behavior

- 0.85–1.00: recommend directly.
- 0.70–0.84: recommend with a short caveat.
- 0.55–0.69: present as a possible fit and include alternatives.
- Under 0.55: ask one clarifying question or show broad categories.

## Accuracy requirements

- Never fabricate prompt records, categories, time-saved values, difficulty, or roles.
- If showing exact prompt text, copy from `prompt_text` exactly.
- If adapting prompt text, clearly label it as adapted.
- Flag connected-tool assumptions.
- Flag professional-review domains.
