# chat-context-mapping

`chat-context-mapping` · **Chat-to-KB Pipeline** cluster · scope: user · snapshot 2026-07-23

## Context

Stage 1 of the chat-to-KB pipeline: the intake and triage pass that everything downstream depends on.

## Purpose

Inventories exported chats, maps categories, relationships, purpose, direction, resolution state, and sensitive-data risk for chat-to-KB workflows.

## When it fires

Trigger cues: `inventory these chats`, `map our chat exports`, `assess chats for KB`

## Objectives

- Inventory exported Claude chats and normalize them into a consistent record set.
- Map each chat's category, relationships, purpose, direction, and resolution state.
- Flag sensitive-data / PII risk before any content moves toward a published KB.

## Development cycle

**Maturity:** Pipeline-grade — references, executable scripts, and an eval set

Built as stage 1 of a three-stage IT knowledge-base pipeline authored with the chat-context-mapping -> category-taxonomy-packaging -> kb-article-synthesis skills. Ships references, executable scripts, and a JSON eval set. Shared logic (redaction, schemas, id conventions, quality gates) is centralized across the three skills rather than duplicated.

## Outcomes & objectives met

The pipeline produced a 38-article knowledge-base.md spanning 12 categories, plus a companion Claude Project setup package and an it-kb-steward skill.

## Dependencies & relationships

- **Pairs with:** `category-taxonomy-packaging`, `kb-article-synthesis`
- **Governance:** redaction / PII screening

## Supporting files

- **references/** — 8 file(s)
- **scripts/** — 3 file(s)
- **evals/** — 1 file(s)

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
