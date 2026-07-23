# category-taxonomy-packaging

`category-taxonomy-packaging` · **Chat-to-KB Pipeline** cluster · scope: user · snapshot 2026-07-23

## Context

Stage 2 of the chat-to-KB pipeline: turns one selected chat category into a deduplicated, source-traced problem package.

## Purpose

Analyzes a selected chat category, builds taxonomy, extracts problems/issues, deduplicates them, and packages source-traced resolutions for KB creation.

## When it fires

Trigger cues: `build taxonomy for this category`, `package these problems`, `dedupe these issues`

## Objectives

- Build a taxonomy for a selected chat category.
- Extract problems/issues and deduplicate them against each other.
- Package source-traced resolutions ready for KB article synthesis.

## Development cycle

**Maturity:** Pipeline-grade — references, executable scripts, and an eval set

Built as stage 2 of a three-stage IT knowledge-base pipeline authored with the chat-context-mapping -> category-taxonomy-packaging -> kb-article-synthesis skills. Ships references, executable scripts, and a JSON eval set. Shared logic (redaction, schemas, id conventions, quality gates) is centralized across the three skills rather than duplicated.

## Outcomes & objectives met

The pipeline produced a 38-article knowledge-base.md spanning 12 categories, plus a companion Claude Project setup package and an it-kb-steward skill.

## Dependencies & relationships

- **Pairs with:** `chat-context-mapping`, `kb-article-synthesis`
- **Governance:** redaction / PII screening, source traceability

## Supporting files

- **references/** — 8 file(s)
- **scripts/** — 2 file(s)
- **evals/** — 1 file(s)

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
