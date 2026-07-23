# kb-article-synthesis

`kb-article-synthesis` · **Chat-to-KB Pipeline** cluster · scope: user · snapshot 2026-07-23

## Context

Stage 3 of the chat-to-KB pipeline: converts problem packages into reviewable articles and assembles the full knowledge base.

## Purpose

Converts source-traced problem packages into reviewable Markdown KB articles and a complete knowledge-base.md with indexes, links, and open items.

## When it fires

Trigger cues: `synthesize KB articles`, `build the knowledge base`, `assemble knowledge-base.md`

## Objectives

- Convert source-traced problem packages into reviewable Markdown KB articles.
- Assemble a complete knowledge-base.md with indexes, cross-links, and open items.
- Keep every claim traceable back to its originating source.

## Development cycle

**Maturity:** Pipeline-grade — references, executable scripts, and an eval set

Built as stage 3 of a three-stage IT knowledge-base pipeline authored with the chat-context-mapping -> category-taxonomy-packaging -> kb-article-synthesis skills. Ships references, executable scripts, and a JSON eval set. Shared logic (redaction, schemas, id conventions, quality gates) is centralized across the three skills rather than duplicated.

## Outcomes & objectives met

The pipeline produced a 38-article knowledge-base.md spanning 12 categories, plus a companion Claude Project setup package and an it-kb-steward skill.

## Dependencies & relationships

- **Pairs with:** `chat-context-mapping`, `category-taxonomy-packaging`
- **Governance:** redaction / PII screening, source traceability, human review gate

## Supporting files

- **references/** — 8 file(s)
- **scripts/** — 2 file(s)
- **evals/** — 1 file(s)

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
