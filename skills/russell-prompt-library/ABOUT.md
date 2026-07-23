# russell-prompt-library

`russell-prompt-library` · **Communications & Brand** cluster · scope: user · snapshot 2026-07-23

## Context

A self-contained retrieval skill over Russell's AI Prompt Library — find, recommend, adapt, and safely use prompts by role, category, tool, and output type.

## Purpose

Find, recommend, adapt, and safely use prompts from Russell’s AI Prompt Library by use case, role, category, tool, and output type.

## When it fires

Trigger cues: `find a prompt for`, `recommend a prompt`, `adapt this prompt`

## Objectives

- Search and rank prompts from the AI Prompt Library deterministically.
- Recommend and adapt prompts by use case, role, category, tool, and output type.
- Enforce guardrails and personalization policy on prompt reuse.

## Development cycle

**Maturity:** Pipeline-grade — references, executable scripts, and an eval set

Built 2026-07-02 (v1) from the AI Prompt Library HTML source. Normalized 254 prompt records across 9 domain categories with 1,869 heuristic relationship links, and ships deterministic search, synthesis-suggestion, and data-validation scripts plus starter retrieval/synthesis/safety eval sets. This is the most fully instrumented skill in the suite and carries its own README and BUILD_REPORT.

## Outcomes & objectives met

A working, self-contained prompt-retrieval skill with a validated 254-prompt database and reproducible build report.

## Dependencies & relationships

- **Pairs with:** `prompt-settings-advisor`, `russell-brand-guidelines`
- **Governance:** brand, guardrails, personalization policy

## Supporting files

- **references/** — 8 file(s)
- **scripts/** — 4 file(s)
- **evals/** — 3 file(s)
- **data/** — 8 file(s)
- **source/** — 1 file(s)
- `BUILD_REPORT.md` — ships with the skill
- `README.md` — ships with the skill
- `skill_package_manifest.json` — ships with the skill

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
