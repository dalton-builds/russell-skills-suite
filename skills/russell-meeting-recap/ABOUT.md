# russell-meeting-recap

`russell-meeting-recap` · **AEC Field Operations** cluster · scope: user · snapshot 2026-07-23

## Context

Processes transcripts and jobsite recordings into the Russell recap format.

## Purpose

Process Russell meeting transcripts and jobsite recordings into structured recaps — Teams transcripts, Plaud site-walk recordings, OAC meetings, workshops, and internal meetings. Use this skill whenever the user asks to "recap this meeting", "summarize the transcript", "pull action items from this call", "process my Plaud notes", or provides a transcript/recording output. Produces the Russell recap format: executive takeaway, notes summary, personalized contributions, action-item table with owners and status, and workflow/idea capture. Do NOT use for daily reports (russell-daily-report) or reconstructing past chat history (russell-context-retrieval).

## When it fires

Trigger cues: `recap this meeting`, `summarize the transcript`, `pull action items from this call`, `process my Plaud notes`

## Objectives

- Turn Teams transcripts, Plaud recordings, and OAC/workshop notes into recaps.
- Produce the Russell format: executive takeaway, action-item table, workflow capture.
- Stay distinct from daily reports and chat-history reconstruction.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Process Russell meeting transcripts and jobsite recordings into structured recaps — Teams transcripts, Plaud site-walk recordings, OAC meetings, workshops, and internal meetings.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-daily-report`, `russell-rfi-writer`, `russell-context-retrieval`
- **Governance:** field ops

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
