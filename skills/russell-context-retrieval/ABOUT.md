# russell-context-retrieval

`russell-context-retrieval` · **Living Knowledge & Context** cluster · scope: user · snapshot 2026-07-23

## Context

The reconstruction engine of the suite: rebuilds prior Claude work on a topic and synthesizes it into a usable deliverable. Several other skills call it rather than re-deriving history.

## Purpose

Pull together everything from past Claude conversations on a topic and synthesize it into a usable deliverable — a meeting brief, status summary, catch-up, or handoff. Use this skill WHENEVER the user asks to "pull context on", "catch me up on", "what have we done on/about", "summarize our work on", "prep me for a meeting about", "where do we stand on", "remind me about", or references a project, person, or topic as if Claude should already know the shared history (e.g. "the AskRuss project", "my meeting with Nate", "the Ops Brief work"). Trigger it even when the user does not explicitly say "search" — the cue is that answering well requires reconstructing prior work rather than answering from scratch. Built for Dalton's work at Russell Construction (AskRuss, AskIT, Weekly Ops Brief, enterprise AI, migrations) but works for any recurring topic.

## When it fires

Trigger cues: `pull context on`, `catch me up on`, `what have we done on/about`, `summarize our work on`, `prep me for a meeting about`, `where do we stand on`, `remind me about`, `the AskRuss project`, `my meeting with Nate`, `the Ops Brief work`, `search`

## Objectives

- Reconstruct prior conversational work on a project, person, or topic.
- Synthesize it into a brief, status summary, catch-up, or handoff.
- Trigger on shared-history cues even when the user does not say 'search'.

## Development cycle

**Maturity:** Single-file instruction skill

Developed as part of the ongoing RussAI / AskRuss skills push and is the retrieval foundation the project-status-html orchestration skill builds on.

## Outcomes & objectives met

**Intended outcome:** Pull together everything from past Claude conversations on a topic and synthesize it into a usable deliverable — a meeting brief, status summary, catch-up, or handoff.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-project-brief`, `russell-project-status-html`, `russell-knowledge-base`
- **Governance:** none

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
