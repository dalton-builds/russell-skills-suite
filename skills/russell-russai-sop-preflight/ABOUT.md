# russell-russai-sop-preflight

`russell-russai-sop-preflight` · **RussAI Governance** cluster · scope: user · snapshot 2026-07-23

## Context

The gate that runs before any RussAI artifact is marked done or handed to Nate.

## Purpose

Validate a RussAI draft artifact against Nate's SOP before it is considered done or sent to Nate. Use this skill WHENEVER an A2 design doc, a prototype build plan, a tracker, or any RussAI deliverable is about to be finalized, signed off, marked complete, or handed to Nate, including when the user says "is this ready", "can I send this to Nate", "check this against the SOP", "is this done", "pre-flight this", or "review this build plan". Trigger it at the moment an artifact moves from drafting toward done, even when the user does not name the SOP. The skill runs a checklist against the SOP and returns either a pass or a specific list of what is missing. Built for Dalton's RussAI / SME Agent Project at Russell Construction.

## When it fires

Trigger cues: `is this ready`, `can I send this to Nate`, `check this against the SOP`, `is this done`, `pre-flight this`, `review this build plan`

## Objectives

- Validate a RussAI draft artifact against Nate's SOP.
- Return either a clean pass or a specific list of what is missing.
- Fire at the moment an artifact moves from drafting toward done.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Validate a RussAI draft artifact against Nate's SOP before it is considered done or sent to Nate.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-russai-init`, `russell-red-team-reviewer`
- **Governance:** five RussAI non-negotiables, Nate sign-off

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
