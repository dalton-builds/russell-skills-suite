---
name: russell-it-documentation
description: >-
  Document Russell's pipelines, agents, skills, integrations, and IT systems — producing
  architecture docs, runbooks, data-flow descriptions, and handoff documentation for the RussAI
  stack, n8n workflows, Copilot Studio builds, and internal systems. Use this skill whenever the
  user asks to "document this pipeline", "write up how this agent works", "create a runbook",
  "produce handoff docs for Nate/IT", or a built system needs its documentation artifact. Do NOT
  use for authoring skills themselves (russell-skill-creator) or end-user how-to guides.
---

# Russell IT & Pipeline Documentation

Document systems so someone who didn't build them can operate, debug, and extend them. The
audience test: could Nate or an IT teammate pick this up cold and know what it does, what it
touches, and what to do when it breaks?

## Document from the artifact, not from memory

Read the actual system — SKILL.md files on disk, workflow exports, configs, code — as the source
of truth. Conversation history and recollection are unreliable for system state. If a component
can't be inspected, mark it `[undocumented — inspect source]` rather than describing it from
recall.

## Structure (per system/pipeline)

**Overview:** what it does, for whom, in one paragraph. Status (prototype / validated /
production) and owner.
**Architecture:** components and how they connect — trigger → stages → outputs. A simple diagram
(text/mermaid) beats prose for flow.
**Data flow:** sources in, transformations, destinations out. For each source: validated domain
or not, and the freshness ("as of") behavior. Unvalidated sources are labeled as such —
documentation never launders data status.
**Dependencies:** systems, credentials (named, never valued — no secrets in docs), skills
composed, `depends_on` tables/columns for warehouse-touching builds.
**Runbook:** how to run it, expected outputs, known failure modes and what each one means, and
the escalation path (who to call).
**Change history:** what changed, when, by whom — append-only.

## RussAI stack documentation

For agent-stack components, mirror the SOP's vocabulary: which gate the build has passed (A1–A8),
the baseline used, red-team status, and the standing constraint that **only Nate migrates to
production**. Documentation of a build is an input to its design doc and red-team review — write
it so `russell-red-team-reviewer` can use it, which means claims are verifiable, not assurances.

## Sensitivity

Apply `redaction-sensitivity.md`: no credentials, no client-sensitive data samples in docs;
placeholder real values. Docs shared beyond IT get an audience check first.

## Delivery

Markdown default (lives beside the system); branded Word via `russell-docx` for leadership-facing
architecture summaries.

---
*Original Russell Construction skill (Prompt Library: IT Systems Documentation; stack priority
#3 — pipeline/agent documentation). Composes redaction-sensitivity primitive.*
