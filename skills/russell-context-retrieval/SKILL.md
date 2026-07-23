---
name: russell-context-retrieval
description: >-
  Pull together everything from past Claude conversations on a topic and synthesize it into a usable
  deliverable — a meeting brief, status summary, catch-up, or handoff. Use this skill WHENEVER the user
  asks to "pull context on", "catch me up on", "what have we done on/about", "summarize our work on",
  "prep me for a meeting about", "where do we stand on", "remind me about", or references a project,
  person, or topic as if Claude should already know the shared history (e.g. "the AskRuss project", "my
  meeting with Nate", "the Ops Brief work"). Trigger it even when the user does not explicitly say
  "search" — the cue is that answering well requires reconstructing prior work rather than answering from
  scratch. Built for Dalton's work at Russell Construction (AskRuss, AskIT, Weekly Ops Brief, enterprise
  AI, migrations) but works for any recurring topic.
---

# Russell Context Retrieval

Turn scattered prior conversations into one coherent, current, well-structured briefing. This is the
workflow that produces a meeting prep doc or status catch-up in a single pass instead of forcing the user
to re-explain context Claude has already discussed with them.

## Core discipline: search before you synthesize

Memory summaries in context are partial and lag recent work. **Never answer a "what have we done on X"
question from memory alone.** Always run conversation searches first, even when you think you already know
the answer — recent sessions are exactly the ones most likely to be missing from your context, and they
are usually the ones that matter most for a meeting happening today.

## Step 1 — Identify the topic and the deliverable

Before searching, pin down two things:

1. **The topic surface.** What is the user actually asking about? Decompose broad topics into facets —
   "AskRuss" is really *architecture + SME discovery + GitHub governance + sub-agents + approval status*.
   A single search on the umbrella term will return shallow results for all of them.
2. **The deliverable.** What does the output need to be? Common cases:
   - **Meeting brief** → an interactive visual document (see Output formats) with agenda, status, open questions.
   - **Status catch-up** → conversational synthesis in chat, structured but not a file.
   - **Handoff doc** → branded document a collaborator can read cold.
   - **Portfolio / log entry** → see the `russell-project-brief` skill instead.

   If the deliverable is ambiguous, infer the most likely one from context (a named meeting → meeting brief)
   and state your assumption rather than stopping to ask.

## Step 2 — Run a decomposed parallel search

Issue several `conversation_search` calls in one batch, one per facet. Rules that make this effective:

- **3–8 queries for a normal topic, more for a broad one.** Each query targets a distinct facet.
- **Use content nouns, not meta-words.** Search `AskRuss escalation matrix routing`, not
  "what we discussed about AskRuss". The tool is a text match against what was actually said.
- **Keep each query 2–5 words.** Distinctive terms only.
- **Add temporal anchoring with `recent_chats`** when the user says "lately", "recently", "this week", or
  when you need to know the *latest* state of something that has evolved.
- **Search for named people and named artifacts as their own queries** — "Nate AI meeting",
  "Sean enterprise AI", "data analyst service principal". Conversations with specific collaborators often
  hold decisions that topic searches miss.

For Russell topics specifically, these query clusters tend to pay off:

| Topic | Facet queries to run |
|---|---|
| AskRuss / RussAI | `AskRuss architecture routing`, `AskRuss SME discovery departments`, `AskRuss GitHub service principal`, `enterprise agent stack Copilot Studio`, `AskRuss leadership approval` |
| AskIT | `AskIT helpdesk chatbot spam`, `helpdesk ticket analysis pandas`, `AskIT Phase 1 build spec`, `AskIT Copilot Studio escalation` |
| Weekly Ops Brief | `Weekly Operations Brief OneNote`, `CDP watcher Node.js Chrome`, `Page Versions SharePoint scoping`, `Ops Brief VP Operations` |
| Platform / migration | `ChatGPT Enterprise Claude migration`, `Import Memory context migration`, `automation platform n8n evaluation` |
| Org / strategy | `Technology Innovation department`, `The Forge naming`, `engineering portfolio development log` |

## Step 3 — Synthesize with conflict and recency handling

Results arrive as snippets — reference material, not text to quote back. When assembling:

- **Most recent wins on conflicts.** If an older chat says a project is "in planning" and a newer one says
  "Phase 1 spec complete", the newer state is canonical. Note the trajectory if it's relevant.
- **Deduplicate ruthlessly.** The same project recurs across many chats; state each fact once.
- **Separate established fact from open question.** Decisions that were made vs. things still unresolved.
- **Track status honestly.** Use the same vocabulary the user uses for their projects: complete,
  in progress, awaiting approval, blocked, planning. Give percent-complete only if it appeared in a source.
- **Do not invent.** If a facet returns nothing, say the prior conversations don't cover it rather than
  filling the gap. A clearly-flagged gap is more useful than a confident guess before a meeting.

## Step 4 — Deliver in the right format

### Meeting brief (default for "prep me for my meeting about X")
Produce an interactive visual document using the visualization tool. Structure:
- Header with meeting title, date, attendees, topic tags.
- Status cards for each major workstream (name, % complete, status badge).
- A numbered discussion agenda.
- A deep-dive section per major topic (what's built, tech stack, decisions, significance).
- An open-questions / key-asks section.
- Editable notes areas for live capture.

Apply Russell brand colors (JVR Blue `#13377C`, Aqua Blue `#00ABC8`, accents per the
`russell-brand-guidelines` skill — read it for the full palette and rules).

### Status catch-up (default for "catch me up on X")
Conversational synthesis in chat. Lead with current state in one or two sentences, then recent
developments, then open items and next steps. Prose, not a wall of bullets. No file.

### Handoff doc (for "write something I can hand to <person>")
A branded document (see `russell-brand-guidelines`). Assume the reader has no prior context.

## What good output looks like

- The user reads it and thinks "yes, that's exactly where things stand" — no corrections needed.
- Nothing in it surprises them as wrong or stale.
- Every open question is one they'd actually want raised.
- It is grounded entirely in real prior work, with gaps flagged rather than papered over.

## Relationship to the other Russell skills

- For producing or updating a single project's living status document, use `russell-project-brief`.
- For persisting what you learn into a durable project knowledge base, use `russell-knowledge-base`.
- This skill is the *read and synthesize* step; the other two are *write and maintain* steps. They compose:
  retrieve context here, then offer to fold any newly-surfaced knowledge into the knowledge base.
