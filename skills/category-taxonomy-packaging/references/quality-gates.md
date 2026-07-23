# Quality Gates

Run these checks before finalizing artifacts.

## General checks

- Every generated item has a stable ID.
- Every conclusion has source evidence or is marked as uncertain.
- Sensitive values are redacted before user-facing output.
- Raw chat text is paraphrased unless exact wording is necessary and safe.
- Low-confidence records are flagged for review.
- No unresolved item is presented as solved.
- Artifacts are readable as standalone Markdown or JSON.

## Chat inventory checks

- Every input chat is represented exactly once unless a combined export is intentionally split.
- Every chat has at least one category candidate.
- Every chat has a purpose summary and direction label.
- Resolution state is one of the approved values.
- Relationship references point to existing chat IDs.

## Problem package checks

- Every selected chat is accounted for in at least one problem package or in an exclusion note.
- Every problem package has a taxonomy path.
- Every solution has a status: `confirmed`, `likely`, `unresolved`, or `not_applicable`.
- Every step has an action and result when the source supports it.
- Deduplicated packages preserve all source chat IDs.

## KB checks

- Every included problem package maps to a KB article.
- Every KB article has source traceability.
- Articles use consistent headings and reproducible steps.
- Related articles are cross-linked.
- Open items and unresolved problems are separated from confirmed solutions.
- The final `knowledge-base.md` has a table of contents, index, troubleshooting matrix, and source appendix.
