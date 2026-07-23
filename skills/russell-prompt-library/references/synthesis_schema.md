# Synthesis Schema

Synthesis is secondary-only. It supplements existing library recommendations and must never replace them.

## Decision schema

```json
{
  "allowed": true,
  "reason": "The user’s need spans multiple compatible existing prompts.",
  "synthesis_type": "combine_and_adapt | workflow_bundle | role_customization | tool_translation_or_bridge | risk_hardened_variant | executive_summary_variant",
  "source_prompt_ids": [],
  "source_compatibility_score": 0.0,
  "risk_level": "R0_low | R1_business | R2_sensitive_data | R3_professional_review",
  "freshness_required": false,
  "review_required": false,
  "excluded_source_prompts": []
}
```

## Output schema

```json
{
  "type": "synthesized_secondary_recommendation",
  "generated_title": "string",
  "status": "generated_secondary_recommendation_not_library_approved",
  "source_prompt_ids": [],
  "source_prompt_titles": [],
  "intended_roles": [],
  "target_platform": "string",
  "difficulty": "Beginner | Intermediate | Advanced",
  "estimated_time_saved": "string",
  "when_to_use": "string",
  "required_inputs": [],
  "generated_prompt_text": "string",
  "quality_checks": [],
  "risk_flags": [],
  "review_required": true,
  "why_it_was_synthesized": "string"
}
```

## Prompt synthesis formula

```text
[Role / perspective]
+ [User’s business objective]
+ [Relevant source context]
+ [Inputs required]
+ [Step-by-step task instructions]
+ [Output artifact format]
+ [Quality criteria]
+ [Risk / review flags]
+ [Save/export instructions if applicable]
```

## Must-have label

Always include:

```text
This is a synthesized secondary recommendation, not an approved prompt currently in the library.
```

## Block synthesis when

- The user requested only exact existing prompts.
- The source prompts conflict materially.
- The result would require unverified current facts.
- The result would imply unavailable tool access.
- The result would increase legal, tax, HR, safety, building-code, financial-reporting, or claims risk without review flags.
