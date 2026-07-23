# Relationship Mapping Guide

Relationships show how chats connect across projects, duplicate issues, or follow-up work.

## Relationship types

- `duplicate`: same problem and same likely solution.
- `continuation`: later chat continues earlier unresolved or partially resolved work.
- `prerequisite`: one chat establishes context required by another.
- `follow_up`: one chat asks a follow-up question after a prior answer.
- `same_project`: chats belong to the same project but may cover different issues.
- `same_root_cause`: different symptoms share an inferred cause.
- `contradiction`: chats contain conflicting conclusions or instructions.
- `unknown`: possible relationship without enough evidence.

## Evidence requirements

Use a relationship only when at least one evidence signal exists:

- explicit project name or task name,
- same error message or symptom,
- same file, system, host, ticket, or tool,
- a user phrase such as "from earlier", "same issue", or "continue",
- matching timestamps and topic sequence,
- repeated commands or configuration context.

## Relationship confidence

- High: explicit cross-reference or same unique error/system.
- Medium: shared project and similar problem class.
- Low: only broad topic overlap.

Low-confidence relationships should be marked for review rather than treated as fact.

## Relationship map format

Group relationships by type, then list:

- source chat ID
- related chat ID
- relationship type
- evidence summary
- confidence
- review note if needed
