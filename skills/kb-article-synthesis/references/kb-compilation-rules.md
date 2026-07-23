# KB Compilation Rules

Compile all articles into one reviewable `knowledge-base.md`.

## Required structure

```markdown
# Knowledge Base

Generated: `<GENERATED_DATE>`
Scope: `<scope>`
Audience: `<audience>`
Source: problem packages generated from chat exports

## Table of contents

## Category index

## Article index

## Troubleshooting matrix

## Articles

## Unresolved and open items

## Source traceability appendix

## Redaction summary
```

## Category index

Group articles by primary taxonomy path or category ID. Include counts and unresolved counts.

## Article index

List every article:

| Article ID | Title | Problem ID | Status | Confidence |
| --- | --- | --- | --- | --- |

## Troubleshooting matrix

Create a quick lookup table:

| Symptom | Likely cause | Article | Status |
| --- | --- | --- | --- |

Only list likely causes as confirmed when the source package is confirmed.

## Cross-linking

When articles are related:

- Link by article ID and title.
- Preserve relationship type when known.
- Avoid circular prose; a simple related-articles list is enough.

## Exclusions

If a problem package is excluded, record:

- problem ID,
- reason for exclusion,
- source trace,
- recommended next action.

## Redaction summary

Summarize placeholders used and affected articles. Never include raw sensitive values.
