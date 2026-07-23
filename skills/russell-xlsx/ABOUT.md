# russell-xlsx

`russell-xlsx` · **Output & Document Generation** cluster · scope: user · snapshot 2026-07-23

## Context

Spreadsheet work for finance and operations — PSR/budget comparisons, AR aging, cash-flow, dashboards, trackers, and messy-data cleanup — under data governance.

## Purpose

Create, edit, analyze, and clean spreadsheets (.xlsx, .xlsm, .xltx, .csv, .tsv) for Russell Construction work — PSR and budget snapshot comparisons, budget vs. actual variance, AR aging, cash-flow projections, commodity-pricing dashboards, vendor comparison matrices, trackers, and messy-data cleanup. Use this skill whenever a Russell spreadsheet is the primary input or output, including casual references like "the budget xlsx", "compare these two PSR exports", or "build a tracker". Enforces zero formula errors, financial color conventions, and RussAI data governance on any figures that could reach a decision or production. Do NOT use when the deliverable is a Word doc, deck, or PDF.

## When it fires

Trigger cues: `the budget xlsx`, `compare these two PSR exports`, `build a tracker`

## Objectives

- Create, edit, analyze, and clean .xlsx/.xlsm/.xltx/.csv/.tsv files.
- Enforce zero formula errors and financial color conventions.
- Apply RussAI data governance to any figure that could reach a decision.

## Development cycle

**Maturity:** Single-file instruction skill

Wraps the public xlsx skill with Russell brand + governance layering.

## Outcomes & objectives met

**Intended outcome:** Create, edit, analyze, and clean spreadsheets (.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-brand-guidelines`, `russell-psr-analyzer`
- **Governance:** brand, data governance, zero-formula-error

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
