# KB Review Checklist

Use this checklist to create `kb-review-report.md`.

## Coverage

- Every problem package has a KB article or documented exclusion.
- Every category represented in the selected package set appears in the category index.
- Every unresolved package appears in the unresolved/open items section.

## Accuracy

- Confirmed fixes have validation evidence.
- Likely fixes are labeled as likely.
- Unknown root causes are not guessed.
- Contradictory source material is flagged.

## Reproducibility

- Resolution steps are ordered.
- Commands or configuration values are safe and complete enough to adapt.
- Required prerequisites are listed.
- Verification steps exist or are marked as not documented.

## Safety and privacy

- No raw secrets appear.
- Internal identifiers are redacted unless explicitly approved by the user.
- Redactions preserve troubleshooting meaning.
- Redaction summary is present when needed.

## Markdown quality

- Table of contents is present.
- Article index is present.
- Troubleshooting matrix is present.
- Headings are consistent.
- Related articles are cross-linked.
- Source traceability appendix is present.

## Review report format

```markdown
# KB Review Report

## Summary

- Articles reviewed: `<count>`
- Ready for review: `<count>`
- Needs source check: `<count>`
- Unresolved: `<count>`
- Redaction concerns: `<count>`

## Findings

| Severity | Article | Finding | Recommended action |
| --- | --- | --- | --- |
| high | KB-000001 | `<finding>` | `<action>` |
```
