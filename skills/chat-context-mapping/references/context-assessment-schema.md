# Context Assessment Schema

Use this guide to fill `chat-inventory.json` accurately.

## Required fields per chat

- `chat_id`: stable ID.
- `source_path`: original file path.
- `source_title`: title from export or inferred safe title.
- `created_at` / `modified_at`: preserve values when available.
- `primary_purpose`: one-sentence statement of why the chat exists.
- `summary`: concise, redacted, source-supported summary.
- `direction`: one approved direction label.
- `resolution_state`: one approved resolution state.
- `project_refs`: project names or safe placeholders.
- `relationship_refs`: related chats and evidence.
- `category_candidates`: categories with confidence and evidence.
- `contains_multiple_problems`: true when the chat has more than one distinct issue.
- `sensitive_data_risk`: low, medium, or high.
- `source_evidence`: paraphrased evidence references.

## Direction label guidance

- `exploratory`: user is exploring concepts, options, or possibilities.
- `troubleshooting`: user is diagnosing a failure, error, issue, or broken workflow.
- `implementation`: user is building, configuring, scripting, deploying, or changing something.
- `planning`: user is sequencing future work, project design, or task strategy.
- `documentation`: user is drafting or improving repeatable documentation.
- `research`: user is gathering information from sources or comparing facts.
- `review`: user is asking for critique, QA, validation, or improvement.
- `unknown`: not enough evidence.

## Resolution state guidance

- `resolved`: source shows the issue was fixed or a final answer was accepted.
- `partially_resolved`: some progress occurred, but follow-up remains.
- `unresolved`: the issue remains open or no solution is shown.
- `informational`: no concrete problem needed resolution.
- `unknown`: source does not reveal outcome.

## Sensitive-data risk

- `low`: no likely secrets or personal identifiers.
- `medium`: contains internal names, hostnames, paths, tickets, emails, or partial identifiers.
- `high`: contains likely credentials, tokens, keys, private IPs, account IDs, private infrastructure details, or security-sensitive incident details.

## Confidence scoring

Assign category confidence based on evidence:

- `0.90+`: explicit category or repeated technical terms.
- `0.70-0.89`: strong keyword and intent signals.
- `0.50-0.69`: plausible category, limited evidence.
- `<0.50`: weak signal; mark for review.
