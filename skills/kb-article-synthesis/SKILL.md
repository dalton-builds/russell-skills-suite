---
name: kb-article-synthesis
description: Converts source-traced problem packages into reviewable Markdown KB articles and a complete knowledge-base.md with indexes, links, and open items.
---

# KB Article Synthesis

This skill turns validated problem packages into reviewable technical KB documentation.

## Use when

Use this skill when the user asks to create KB articles, transform problem packages into documentation, compile a Markdown knowledge base, generate troubleshooting articles, produce a runbook-style KB, or prepare a reviewable `knowledge-base.md`.

## Inputs

Expected inputs are:

- `problem-packages.json` or `problem-packages.md`,
- `taxonomy.md` when available,
- `deduplication-report.md` and `unresolved-items.md` when available.

Use problem packages as the primary source. Return to raw chats only when a package is ambiguous, incomplete, contradictory, or missing required evidence.

## Workflow

1. Load problem packages and confirm each has source traceability.
2. Validate packages with `scripts/validate_knowledge_base.py` when a draft KB exists, or review with `references/quality-gates.md` before writing.
3. Create one KB article per problem package unless the user explicitly requests merging.
4. Use `references/kb-article-template.md` and `references/kb-style-guide.md` for article structure and language.
5. Do not present unresolved or likely solutions as confirmed fixes.
6. Apply `references/redaction-rules.md` before writing article text.
7. Cross-link related articles using problem and article IDs.
8. Compile `knowledge-base.md` using `references/kb-compilation-rules.md`.
9. Use `scripts/build_knowledge_base.py` when deterministic compilation from JSON is useful, then refine the Markdown if needed.
10. Produce `kb-review-report.md` using `references/review-checklist.md`.

## Required `knowledge-base.md` sections

- title
- generated date placeholder, not a hardcoded date
- scope
- table of contents
- category index
- article index
- troubleshooting matrix
- all KB articles
- unresolved/open items
- source traceability appendix
- redaction summary

## Article rules

Each article must include:

- title,
- summary,
- applies to,
- symptoms,
- environment,
- cause,
- resolution,
- verification,
- rollback or recovery when relevant,
- prevention or follow-up,
- related articles,
- source trace,
- confidence and review status.

## Supporting files

- `references/kb-article-template.md`: article structure.
- `references/kb-style-guide.md`: wording and formatting standards.
- `references/kb-compilation-rules.md`: full knowledge base assembly rules.
- `references/review-checklist.md`: final review report checklist.
- `references/shared-schemas.md`: shared schemas used by all chat-to-KB skills.
- `references/id-conventions.md`: stable ID rules.
- `references/redaction-rules.md`: privacy and secret-handling rules.
- `references/quality-gates.md`: final validation checklist.
