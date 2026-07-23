---
name: category-taxonomy-packaging
description: Analyzes a selected chat category, builds taxonomy, extracts problems/issues, deduplicates them, and packages source-traced resolutions for KB creation.
---

# Category Taxonomy Packaging

This skill converts a selected chat category into a taxonomy and source-traced problem packages for KB generation.

## Use when

Use this skill when the user names or defines a category and asks to analyze chats in that category, extract problems, create problem packages, build a taxonomy, deduplicate issues, or prepare source material for KB articles.

## Inputs

Expected inputs are:

- a user-defined category or category ID,
- `chat-inventory.json`,
- `category-map.md`,
- source chat files when deeper evidence is needed.

If the category definition is ambiguous and the available artifacts do not resolve it, state the ambiguity and make a best-effort boundary with review notes.

## Workflow

1. Read the user's category definition and preserve the wording.
2. Load `chat-inventory.json` and `category-map.md`.
3. Identify selected chats using category candidates, inclusion rules, and user overrides.
4. Define inclusion and exclusion rules for the selected category.
5. Build a category-specific taxonomy using `references/taxonomy-design-guide.md`.
6. Step through every selected chat. Load full source chats only when inventory summaries are insufficient.
7. Extract each distinct problem, question, or issue. Split multi-problem chats into separate records.
8. Package each problem using `references/problem-package-schema.md`.
9. Deduplicate only when evidence supports merging. Use `references/deduplication-rules.md`.
10. Preserve contradictions, variants, and unresolved items separately.
11. Apply `references/redaction-rules.md` before writing any problem package or report.
12. Build a taxonomy index with `scripts/build_taxonomy_index.py` when useful.
13. Validate packages with `scripts/validate_problem_packages.py` and `references/quality-gates.md`.

## Outputs

Produce these files unless the user asks for a narrower result:

- `taxonomy.md`
- `problem-packages.json`
- `problem-packages.md`
- `deduplication-report.md`
- `unresolved-items.md`
- `redaction-report.md` when redactions occur

## Packaging rules

Every problem package must include:

- complete problem statement,
- environment and constraints when known,
- symptoms or triggering question,
- steps taken and results,
- failed attempts when useful,
- final solution status,
- validation evidence,
- source traceability,
- confidence score,
- redaction status.

Do not invent root causes, steps, commands, or solutions. Mark unsupported content as unknown, likely, or needing source review.

## Supporting files

- `references/taxonomy-design-guide.md`: taxonomy dimensions and category-specific design rules.
- `references/problem-package-schema.md`: required package fields and examples.
- `references/deduplication-rules.md`: merge/split/relationship rules.
- `references/output-templates.md`: Markdown templates for taxonomy and packages.
- `references/shared-schemas.md`: shared schemas used by all chat-to-KB skills.
- `references/id-conventions.md`: stable ID rules.
- `references/redaction-rules.md`: privacy and secret-handling rules.
- `references/quality-gates.md`: final validation checklist.
