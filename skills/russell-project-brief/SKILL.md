---
name: russell-project-brief
description: >-
  Produce or update a living project brief — a structured, leadership-ready status document for a single
  project or initiative. Use this skill WHENEVER the user asks to "update the brief for", "draft a status
  summary for", "where does a project stand", "prep a leadership update on", "write a one-pager on",
  "summarize the status of", or wants a current snapshot of a specific project suitable for a manager,
  collaborator, or stakeholder. Also use it when the user wants to refresh an existing project document
  with recent developments. Distinct from a meeting brief (which spans multiple topics) — this is a deep,
  single-project status artifact. Built for Dalton's Russell Construction projects (AskRuss, AskIT, Ops
  Brief, migrations, infrastructure work) but works for any project with conversational history.
---

# Russell Project Brief

A project brief is a durable, repeatable snapshot of one initiative: where it stands, what was decided and
why, what's blocking it, and what happens next. It's the document you hand a CTO on day one, or attach to
a leadership ask, and it reads as engineering and architecture work — not helpdesk tickets.

## When this fires vs. context retrieval

- Multiple topics, "prep me for a meeting" → use `russell-context-retrieval`.
- One project, "where does X stand" / "update the brief" → **this skill**.

## Step 1 — Gather current state

Unless the conversation already contains everything, run targeted `conversation_search` calls scoped to
the single project (see the query clusters in `russell-context-retrieval` for Russell projects). You are
reconstructing the *latest* state, so pull recent chats and let newer information override older.

If a prior version of the brief exists (the user attached it, or it lives in the project knowledge base),
read it first and treat your job as *updating* it — preserve structure, layer in what changed, mark what's
new.

## Step 2 — Fill the brief structure

Use this schema. Omit a section only if there is genuinely nothing real to put in it; never pad.

1. **Title & one-line descriptor** — what the project is, in a sentence an executive understands.
2. **Executive summary** — 2–4 sentences: the problem, the approach, where it stands now.
3. **Status** — current phase, percent complete (only if grounded in a source), health
   (healthy / needs review / blocked), and the single most important blocker if one exists.
4. **Problem statement** — what business problem this solves, framed in business terms.
5. **Solution / architecture** — the design, the stack, the key technical decisions. Use a component
   table (Component / Technology / Role) where there's a system to describe.
6. **Decisions & rationale** — the meaningful choices made and *why*, including alternatives rejected.
   This section is what signals architect-level thinking; treat it as load-bearing.
7. **Recent developments** — what changed since the last brief or in recent sessions.
8. **Open items** — unresolved questions, dependencies, decisions still needed.
9. **Next steps** — concrete, with owners and rough timing where known.
10. **Stakeholders** — who's involved and their role (owner, approver, collaborator).
11. **Business impact** — optionally framed across Individual / Department / Company / Customer levels,
    matching the development-log format the user maintains.

## Step 3 — Apply discipline

- **Recency wins.** Newer state overrides older across all sections.
- **Decisions need rationale.** "Chose Copilot Studio" is incomplete; "Chose Copilot Studio because it's
  already licensed in the M365 tenant, natively indexes SharePoint, and deploys to Teams with zero added
  infrastructure" is the standard.
- **No invented metrics.** Percent-complete, ticket counts, time savings — only if they came from a real
  source. Otherwise describe qualitatively.
- **Preserve composability framing.** Where a project is designed to slot into a larger system (e.g. AskIT
  under AskRuss), say so — it reflects how the user actually designs.
- **Authoritative, concise voice** per `russell-brand-guidelines`: state the purpose up front, avoid
  hedging, respect the reader's time.

## Step 4 — Output format

- **Default: branded DOCX** when the user wants a deliverable to send, present, or file. Follow the
  `russell-brand-guidelines` skill exactly — JVR Blue headings, Aqua Blue subheadings, Aptos, embedded
  Russell logo, component tables with brand-colored headers, page numbers in the footer. Read the
  `docx` skill before building the file.
- **Markdown** when the user wants something to drop into the knowledge base or a repo, or explicitly asks
  for markdown.
- **Inline** when the user just wants to see the status now and isn't asking for a file.

When in doubt between a file and inline, produce a concise inline brief and offer the branded DOCX:
"I can put this in a branded Word doc for leadership if you'd like."

## Step 5 — Offer to persist

After producing a brief, if the project has an entry in the working knowledge base (or should), offer to
fold the current state into it via the `russell-knowledge-base` skill. A brief is a point-in-time snapshot;
the knowledge base is the durable record. They're complementary.

## What good output looks like

- A stakeholder who has never seen the project understands it fully from the brief alone.
- Every decision has a "because".
- Status is honest — blockers are named, not buried.
- It could be dropped into a board packet or a portfolio without rewriting.
