# Output Templates for Category Taxonomy Packaging

## `taxonomy.md`

```markdown
# Taxonomy for `<USER_CATEGORY>`

## Category definition

User wording: `<exact category phrase>`

Inclusion rules:
- `<rule>`

Exclusion rules:
- `<rule>`

## Taxonomy tree

- Domain
  - Platform/System
    - Intent Type
      - Problem Class
        - Specific Issue
          - PROB-000001 - `<title>`

## Boundary notes

- `<ambiguous or reviewed category boundary>`
```

## `problem-packages.md`

```markdown
# Problem Packages

## PROB-000001 - `<title>`

- Category: CAT-000001
- Taxonomy path: `Domain > Platform > Intent > Problem Class > Specific Issue`
- Source chats: CHAT-000001
- Confidence: 0.90
- Solution status: confirmed
- Redactions applied: yes

### Problem statement

`<complete problem statement>`

### Environment

- Systems: `<systems>`
- Tools: `<tools>`
- Versions: `<versions>`
- Constraints: `<constraints>`

### Symptoms

- `<symptom>`

### Steps taken

1. `<action>` -> `<result>` (`<source_ref>`)

### Failed attempts

- `<attempt>`: `<why failed>`

### Solution

`<summary>`

Procedure:
1. `<step>`

Validation:
- `<validation>`

### Source evidence

- `<source_ref>`: `<paraphrased evidence>`
```

## `deduplication-report.md`

```markdown
# Deduplication Report

| Decision | Canonical ID | Compared IDs | Evidence | Confidence | Notes |
| --- | --- | --- | --- | --- | --- |
| merge | PROB-000001 | PROB-000004 | `<evidence>` | 0.92 | `<note>` |
```

## `unresolved-items.md`

```markdown
# Unresolved Items

## PROB-000003 - `<title>`

- Source chats: CHAT-000007
- Why unresolved: `<reason>`
- Needed evidence or next step: `<next step>`
- KB handling: include as unresolved article / exclude / review
```
