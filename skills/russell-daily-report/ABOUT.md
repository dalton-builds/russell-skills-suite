# russell-daily-report

`russell-daily-report` · **AEC Field Operations** cluster · scope: user · snapshot 2026-07-23

## Context

Turns raw field input into the standard Russell daily construction report.

## Purpose

Generate daily construction reports for Russell projects from field input — Plaud recordings, walkthrough notes, superintendent voice memos, photos, or typed fragments. Use this skill whenever the user asks to "write the daily report", "turn these site notes into a daily", "generate today's construction report", or provides raw jobsite input meant for the daily log. Produces the standard Russell daily report structure with weather, manpower, work performed, deliveries, issues, and safety observations. Do NOT use for meeting recaps (russell-meeting-recap) or punch lists (russell-punch-list).

## When it fires

Trigger cues: `write the daily report`, `turn these site notes into a daily`, `generate today's construction report`

## Objectives

- Generate daily reports from Plaud recordings, notes, voice memos, or photos.
- Produce the standard structure: weather, manpower, work, deliveries, issues, safety.
- Stay distinct from meeting recaps and punch lists.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Generate daily construction reports for Russell projects from field input — Plaud recordings, walkthrough notes, superintendent voice memos, photos, or typed fragments.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-meeting-recap`, `russell-punch-list`
- **Governance:** field ops

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
