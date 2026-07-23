# russell-project-status-html

`russell-project-status-html` · **Web & Immersive Frontend** cluster · scope: user · snapshot 2026-07-23

## Context

Dalton's preferred single-project status format: a branded, immersive standalone HTML artifact instead of a Word doc, PDF, or slide.

## Purpose

Produce a single-project deep status update as a branded, immersive standalone HTML artifact — Dalton's preferred format instead of a Word doc, PDF, or slide. Use whenever the user asks to "give me an HTML status update", "make a project status page", "turn this into an HTML brief", "update the status page for [project]", "prep an HTML leadership snapshot", or wants a current single-project status synthesized into a polished scroll/card-based web artifact rather than a document. Works whether the input is fresh notes/data or requires pulling together prior Claude conversation history on the project (e.g. "catch this up and turn it into a status page" for AskRuss, AskIT, Ops Brief, IT Project Control Center, or any other tracked Russell project). Do NOT use for multi-project KPI rollups (use operations:status-report), recurring weekly/monthly cadence reports, or when the deliverable should be a Word doc, deck, or PDF (use russell-project-brief directly, or russell-docx/pptx/pdf).

## When it fires

Trigger cues: `give me an HTML status update`, `make a project status page`, `turn this into an HTML brief`, `update the status page for [project]`, `prep an HTML leadership snapshot`, `catch this up and turn it into a status page`

## Objectives

- Produce a single-project deep status update as an immersive HTML artifact.
- Pull together prior Claude conversation history when the input isn't fresh.
- Deliver a polished scroll/card status page rather than a document.

## Development cycle

**Maturity:** Single-file instruction skill

Recently packaged as an orchestration skill: it composes context retrieval, status structuring, and immersive HTML output into a single callable skill without forking the source skills' logic. Built to transfer a status-report workflow to a teammate.

## Outcomes & objectives met

A one-call status workflow that a teammate can run, replacing a multi-skill hand-off.

## Dependencies & relationships

- **Pairs with:** `russell-context-retrieval`, `russell-project-brief`, `minimal-immersive-html-builder`
- **Governance:** brand

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
