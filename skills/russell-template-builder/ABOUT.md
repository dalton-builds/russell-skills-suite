# russell-template-builder

`russell-template-builder` · **Output & Document Generation** cluster · scope: user · snapshot 2026-07-23

## Context

Turns a source document plus a short instruction into a reusable, branded, copy-and-paste template others can fill.

## Purpose

Turn a source document (SOP, FAQ, KB article, policy, process guide, meeting recap, spec, or similar) plus a short instruction into a repeatably branded, copy-and-paste Russell Construction template that others can reuse. Use this skill whenever the user provides a document and wants a reusable template built FROM its subject matter — "make a template out of this SOP", "turn this FAQ into a reusable format", "build me a fill-in-the-blanks version of this", "standardize this process into a template", or "create a copy-paste template for [topic]". The skill reads the source, infers the right template structure for that subject, and emits a branded, placeholder- driven template plus a filled example. Do NOT use for one-off documents with no reuse intent, or for finding existing prompts (use russell-prompt-library).

## When it fires

Trigger cues: `make a template out of this SOP`, `turn this FAQ into a reusable format`, `build me a fill-in-the-blanks version of this`, `standardize this process into a template`, `create a copy-paste template for [topic]`

## Objectives

- Infer the right template structure from a source document's subject matter.
- Emit a branded, placeholder-driven template plus a filled example.
- Support reuse across the team, not one-off documents.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Turn a source document (SOP, FAQ, KB article, policy, process guide, meeting recap, spec, or similar) plus a short instruction into a repeatably branded, copy-and-paste Russell Construction template that others can reuse.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-brand-guidelines`, `russell-docx`, `russell-prompt-library`
- **Governance:** brand

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
