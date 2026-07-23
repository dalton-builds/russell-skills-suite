# prompt-settings-advisor

`prompt-settings-advisor` · **Engineering & Meta-Tooling** cluster · scope: user · snapshot 2026-07-23

## Context

A meta helper that recommends how to run a prompt before running it — model, effort, and thinking — with an approval checkpoint.

## Purpose

Recommend Claude model, effort, and thinking for a prompt; pause for approval, then run the saved prompt when the user says proceed.

## When it fires

Trigger cues: `what settings for this prompt`, `recommend model and effort`, `how should I run this`

## Objectives

- Recommend Claude model, effort level, and thinking mode for a given prompt.
- Pause for explicit approval before executing.
- Run the saved prompt once the user says proceed.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Recommend Claude model, effort, and thinking for a prompt; pause for approval, then run the saved prompt when the user says proceed.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-prompt-library`, `russell-skill-creator`
- **Governance:** approval checkpoint

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
