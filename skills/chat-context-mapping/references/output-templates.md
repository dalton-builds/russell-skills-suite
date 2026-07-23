# Output Templates for Chat Context Mapping

## `chat-inventory.md`

```markdown
# Chat Inventory

Generated: `<GENERATED_DATE>`
Source folder: `<SOURCE_FOLDER>`

## Summary

- Total chats: `<COUNT>`
- Categories found: `<COUNT>`
- Resolved: `<COUNT>`
- Partially resolved: `<COUNT>`
- Unresolved: `<COUNT>`
- High sensitive-data risk: `<COUNT>`

## Chats

### CHAT-000001 - `<safe title>`

- Source: `<path>`
- Direction: `<label>`
- Resolution state: `<state>`
- Primary purpose: `<purpose>`
- Summary: `<redacted summary>`
- Category candidates:
  - `<category>` (`<confidence>`): `<evidence>`
- Project refs: `<refs or none>`
- Related chats: `<refs or none>`
- Sensitive-data risk: `<low|medium|high>`
- Review notes: `<notes>`
```

## `category-map.md`

```markdown
# Category Map

## CAT-000001 - `<category name>`

Definition: `<definition>`

Inclusion rules:
- `<rule>`

Exclusion rules:
- `<rule>`

Chats:
- CHAT-000001 - `<safe title>`

Related categories:
- CAT-000002 (`<relationship>`)

Confidence: `<score>`
```

## `relationship-map.md`

```markdown
# Relationship Map

## Duplicates

| Source chat | Related chat | Evidence | Confidence |
| --- | --- | --- | --- |
| CHAT-000001 | CHAT-000003 | `<evidence>` | 0.90 |

## Continuations

| Source chat | Related chat | Evidence | Confidence |
| --- | --- | --- | --- |
```

## `redaction-report.md`

```markdown
# Redaction Report

## Summary

- Redactions applied: `<COUNT>`
- Artifacts affected: `<COUNT>`
- Items needing user review: `<COUNT>`

## Findings

| ID | Artifact | Source ref | Placeholder | Meaning preserved | Review needed |
| --- | --- | --- | --- | --- | --- |
| RED-000001 | chat-inventory.md | CHAT-000001 message 4 | `<REDACTED_SECRET>` | yes | no |
```
