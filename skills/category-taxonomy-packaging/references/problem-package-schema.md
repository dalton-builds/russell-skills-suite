# Problem Package Schema

A problem package is the evidence-backed bridge between raw chats and KB articles.

## Required fields

Use the schema from `references/shared-schemas.md`. Required top-level fields:

- `problem_id`
- `title`
- `category_id`
- `taxonomy_path`
- `source_chat_ids`
- `source_evidence`
- `problem_statement`
- `environment`
- `symptoms`
- `root_cause`
- `steps_taken`
- `failed_attempts`
- `solution`
- `prevention_or_followup`
- `related_problem_ids`
- `confidence`
- `redactions_applied`

## Extraction guidance

### Problem statement

Write a complete problem statement that includes:

- what the user was trying to accomplish,
- what failed or what was unclear,
- relevant scope or constraints,
- the impact when known.

### Environment

Capture known systems, tools, versions, and constraints. Use empty arrays when unknown rather than guessing.

### Steps taken

Preserve the sequence of actions from the chat. Use paraphrased steps unless commands are essential and safe. Include results for each step when supported.

### Failed attempts

Include failed attempts when they prevent future wasted work or clarify why the final solution was chosen.

### Solution status

Use:

- `confirmed`: source shows the solution worked or was validated.
- `likely`: source strongly implies a solution but lacks final confirmation.
- `unresolved`: source shows no working solution.
- `not_applicable`: the item was informational or conceptual.

### Validation

Validation can include:

- user confirmation,
- command output summary,
- successful login/test/deployment,
- absence of error after fix,
- explicit source note that the answer solved the issue.

Do not convert a likely solution into a confirmed solution without evidence.

## Example package skeleton

```json
{
  "problem_id": "PROB-000001",
  "title": "VPN login fails after password change",
  "category_id": "CAT-000002",
  "taxonomy_path": ["Networking", "VPN", "Troubleshooting", "Authentication", "Password change"],
  "source_chat_ids": ["CHAT-000014"],
  "source_evidence": [
    {
      "source_ref": "CHAT-000014 message 3",
      "evidence_summary": "User reported VPN authentication failure after changing account password.",
      "supports": "problem_statement"
    }
  ],
  "problem_statement": "The user could not authenticate to VPN after an account password change.",
  "environment": {
    "systems": ["VPN", "identity provider"],
    "tools": [],
    "versions": [],
    "constraints": ["Specific hostnames and account identifiers redacted."]
  },
  "symptoms": ["VPN authentication failed after password change."],
  "root_cause": "unknown",
  "steps_taken": [],
  "failed_attempts": [],
  "solution": {
    "status": "unresolved",
    "summary": "No confirmed solution in source chat.",
    "procedure": [],
    "validation": []
  },
  "prevention_or_followup": ["Review identity provider and VPN credential sync logs."],
  "related_problem_ids": [],
  "confidence": 0.78,
  "redactions_applied": true
}
```
