# russell-psr-analyzer

`russell-psr-analyzer` · **AEC Field Operations** cluster · scope: user · snapshot 2026-07-23

## Context

The PX-prep workflow: compares PSR/budget snapshots to find movement, misses, and double-counting, and drafts the narrative. Governance-high because it touches financial figures.

## Purpose

Compare Russell PSR (Project Status Report) snapshots and budget exports to identify movement, possible misses, double-counting, and draft the narrative update — the PX-prep workflow. Use this skill whenever the user provides prior and current PSR/budget Excel snapshots and asks to "compare these PSRs", "what moved since last month", "check for double-counting", "prep my PSR narrative", or review budget movement between periods. GOVERNANCE-HIGH: financial figures, baseline reconciliation mandatory. Do NOT use for building new budgets or generic spreadsheet work (russell-xlsx).

## When it fires

Trigger cues: `compare these PSRs`, `what moved since last month`, `check for double-counting`, `prep my PSR narrative`

## Objectives

- Compare prior and current PSR/budget snapshots for period-over-period movement.
- Flag possible misses and double-counting with mandatory baseline reconciliation.
- Draft the PSR narrative update for PX review.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Compare Russell PSR (Project Status Report) snapshots and budget exports to identify movement, possible misses, double-counting, and draft the narrative update — the PX-prep workflow.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-xlsx`, `russell-aec-risk-register`
- **Governance:** governance-HIGH, financial figures, baseline reconciliation mandatory

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
