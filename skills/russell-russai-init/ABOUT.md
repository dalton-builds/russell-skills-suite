# russell-russai-init

`russell-russai-init` · **RussAI Governance** cluster · scope: user · snapshot 2026-07-23

## Context

The session-opener for RussAI work: loads real state from the scope document instead of trusting memory.

## Purpose

Initialize a real RussAI working session by loading state from the scope document instead of from memory. Use this skill WHENEVER a substantive RussAI or SME Agent work session begins, including when the user says "let's work on RussAI", "let's pick up the SME prototype", "start a RussAI session", "where are we on RussAI", "let's get going on the A4 build", or opens any session that will draft, edit, or validate a RussAI artifact. Trigger it at the top of the session before doing substantive work, even when the user does not explicitly say "initialize". The skill reads Section 20 of the scope document, confirms the current phase and active task, confirms the five non-negotiables are in force, and confirms what is blocked or pending an external input. Built for Dalton's RussAI / SME Agent Project at Russell Construction.

## When it fires

Trigger cues: `let's work on RussAI`, `let's pick up the SME prototype`, `start a RussAI session`, `where are we on RussAI`, `let's get going on the A4 build`, `initialize`

## Objectives

- Load RussAI session state from Section 20 of the scope document.
- Confirm current phase, active task, and what is blocked or pending external input.
- Confirm the five non-negotiables are in force before substantive work begins.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Initialize a real RussAI working session by loading state from the scope document instead of from memory.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-russai-sop-preflight`, `russell-red-team-reviewer`
- **Governance:** five RussAI non-negotiables

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
