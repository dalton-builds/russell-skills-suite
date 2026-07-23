# russell-red-team-reviewer

`russell-red-team-reviewer` · **RussAI Governance** cluster · scope: user · snapshot 2026-07-23

## Context

Implements non-negotiable #4: an independent adversarial reviewer that sees only the design doc and the build — never the builder's rationale or a 'tested green' assurance.

## Purpose

Run an independent, adversarial red-team review of a RussAI build, skill, agent, pipeline, or system artifact before it can go live — implementing non-negotiable #4 of the Russ AI Agent Stack SOP. Use this skill whenever the user says "red-team this", "review this build independently", "try to break this", "is this clear for go-live", or when a build tagged money-grain, safety, or broad-consumption reaches gate A6. The reviewer receives ONLY the design document and the build — never the builder's rationale or a "tested green" assurance — and produces a findings report with a clear / not-clear verdict. Do NOT use for SOP checklist compliance (that is russell-russai-sop-preflight) or for general code review.

## When it fires

Trigger cues: `red-team this`, `review this build independently`, `try to break this`, `is this clear for go-live`, `tested green`

## Objectives

- Run an adversarial red-team review of a build, skill, agent, or pipeline.
- Operate blind to the builder's rationale to stay genuinely independent.
- Emit a findings report with a clear / not-clear go-live verdict.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Run an independent, adversarial red-team review of a RussAI build, skill, agent, pipeline, or system artifact before it can go live — implementing non-negotiable #4 of the Russ AI Agent Stack SOP.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-russai-sop-preflight`, `russell-webapp-testing`
- **Governance:** five RussAI non-negotiables, gate A6, independence enforced

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
