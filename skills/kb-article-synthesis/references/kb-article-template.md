# KB Article Template

Use this template for each article. Keep headings consistent so the compiled KB is easy to scan.

```markdown
## KB-000001 - `<Article Title>`

**Problem package:** PROB-000001  
**Review status:** ready_for_review | needs_source_check | unresolved  
**Confidence:** 0.90  
**Source trace:** CHAT-000001, PROB-000001

### Summary

`<Brief explanation of the issue and outcome.>`

### Applies to

- `<system/tool/platform>`

### Symptoms

- `<observable symptom>`

### Environment

- Systems: `<systems>`
- Tools: `<tools>`
- Versions: `<versions>`
- Constraints: `<constraints>`

### Cause

`<Confirmed cause, likely cause, unknown, or not applicable.>`

### Resolution

1. `<reproducible step>`
2. `<reproducible step>`

For unresolved items, replace this with:

> No confirmed resolution was present in the source material. Use the follow-up steps below for investigation.

### Verification

- `<how to confirm the fix worked>`

### Rollback or recovery

- `<safe rollback/recovery step, or Not documented in source material.>`

### Prevention or follow-up

- `<preventive action or next step>`

### Related articles

- KB-000002 - `<title>`

### Notes

- `<safe caveat, limitation, or source review note>`
```

## Review status rules

- `ready_for_review`: article is source-traced and does not need raw chat review before user review.
- `needs_source_check`: article has ambiguity, low confidence, or missing source support.
- `unresolved`: problem package has no confirmed solution.
