---
name: russell-knowledge-base
description: >-
  Build and maintain a durable, structured working knowledge base inside a Claude Project — a file
  hierarchy that accumulates real, established knowledge from the project's conversations over time.
  Use this skill WHENEVER the user asks to "update the knowledge base", "capture what we learned", "save
  this to the project", "record this decision", "fold this into our docs", "what does the KB say about",
  or wants conversational developments preserved as persistent project knowledge rather than lost when the
  chat ends. Also use it proactively at the end of a substantive working session to offer to capture new
  decisions, architecture, or procedures. Built for Dalton's Russell Construction projects but works for
  any Claude Project that should retain institutional knowledge across many conversations.
---

# Russell Working Knowledge Base

A working knowledge base (KB) is a versioned file hierarchy that turns ephemeral chat developments into
durable project memory. Each conversation adds, updates, or supersedes entries; an index and changelog keep
the whole thing navigable and auditable. The goal is that a new collaborator — or a future you, six months
on — can read the KB and understand the project's real state, decisions, and rationale without re-reading
every chat.

## Read this first: how persistence actually works

A skill is a set of instructions loaded per session. It does **not** run in the background or write files on
its own between conversations. The KB accumulates because *this workflow runs at the right moments* — not by
magic. There are two environments, and the mechanism differs:

- **Filesystem available (Claude Code, Cowork, or a synced project folder):** This skill reads and writes
  the KB files directly in the project directory. Accumulation is real and incremental — run it at the end
  of substantive sessions and the hierarchy grows.
- **Plain claude.ai chat (no filesystem):** Claude cannot write directly into a Project's knowledge files.
  Instead, this skill *generates* the new/updated files as downloadable artifacts, and the user uploads them
  into the Project's knowledge. The discipline is the same; the last step is a human upload.

Always tell the user which mode you're operating in so the hand-off is clear. Never imply the KB updates
itself autonomously — it updates when this workflow is invoked.

## The canonical hierarchy

Maintain this structure at the KB root (default folder name `_knowledge-base/`):

```
_knowledge-base/
├── INDEX.md            Manifest: every entry, one line each, with type/status/updated/source
├── CHANGELOG.md        Append-only log of KB changes by date
├── glossary.md         Project-specific terms, acronyms, naming conventions
├── decisions/          Decision records — what was decided and WHY (+ alternatives rejected)
├── architecture/       System designs, topologies, data flows, component maps
├── how-to/             Operational procedures and runbooks (repeatable steps)
├── reference/          Stable facts: configs, IDs, specs, file paths, indexes
└── open-questions/     Unresolved items, parking lot, decisions still needed
```

Don't create empty folders preemptively — add a folder the first time it has an entry. `INDEX.md`,
`CHANGELOG.md`, and `glossary.md` exist from the start.

## Entry format

Every entry is a markdown file with YAML frontmatter for provenance and lifecycle. See
`references/templates.md` for the full templates per entry type. The frontmatter is mandatory:

```yaml
---
id: DEC-007                      # type prefix + zero-padded number
title: Copilot Studio as AskRuss agent platform
type: decision                   # decision | architecture | how-to | reference | open-question
status: active                   # active | superseded | resolved | deprecated
source_conversations:            # provenance — where this knowledge was established
  - "Enterprise agent stack with version control (2026-06-01)"
created: 2026-06-29
updated: 2026-06-29
supersedes: null                 # id of an entry this replaces, if any
---
```

## Anti-hallucination discipline (non-negotiable)

This is the heart of the skill. A KB that contains invented knowledge is worse than no KB.

- **Only record what was actually established in conversations.** If it wasn't said, decided, or built, it
  doesn't go in.
- **Tag uncertain claims.** Mark statements as `[stated]` (explicitly established) vs. `[inferred]`
  (a reasonable deduction, flagged as such). Default to leaving inferences out unless they're clearly
  useful and clearly labeled.
- **Provenance is required.** Every entry cites the conversation(s) it came from in `source_conversations`.
  No orphan knowledge.
- **Never synthesize new facts to fill a gap.** A KB entry that says "this is not yet decided" is correct
  and valuable; a confident fabrication is a liability. This mirrors the Tier-3 discipline from the context
  migration work: recognize and restructure existing knowledge, never generate new content.

## Update protocol

Run these steps every time the skill fires. Order matters.

1. **Read `INDEX.md` first.** Never write blind. Understand what already exists before deciding what to do.
   If there's no KB yet, initialize the structure (INDEX, CHANGELOG, glossary).
2. **Gather what's new.** From the current conversation and, if needed, recent project chats
   (`conversation_search` / `recent_chats`), identify knowledge worth persisting: decisions made,
   architecture defined, procedures established, facts confirmed, questions opened or resolved.
3. **Classify each item** by type (decision / architecture / how-to / reference / open-question) and decide
   the action:
   - **Create** — genuinely new knowledge → new entry with the next id in that type.
   - **Update** — an existing entry gained detail → edit in place, bump `updated`, append a one-line note
     to the entry's own history if it's a material change.
   - **Supersede** — a decision was reversed or a design replaced → set the old entry's `status:
     superseded`, point the new entry's `supersedes` at the old id, keep the old one (never delete — the
     audit trail matters).
   - **Resolve** — an open question got answered → move it from `open-questions/` to the right type and set
     `status: resolved`, or mark resolved in place with a pointer to the answering entry.
4. **Update `INDEX.md`.** One line per entry: id, title, type, status, updated date. Keep it sorted by type
   then id. This is the map of the whole KB.
5. **Append to `CHANGELOG.md`.** A dated block listing what was created/updated/superseded this session and
   the source conversation. This is the running history of how the KB evolved.
6. **Update `glossary.md`** if new project-specific terms, acronyms, or naming conventions appeared.
7. **Report and (in chat mode) hand off.** Summarize what changed. In filesystem mode, confirm the writes.
   In claude.ai chat mode, present the changed files for the user to upload into the Project.

## What belongs in the KB — and what doesn't

**Belongs:** decisions and their rationale, architecture and data flows, repeatable procedures, stable
reference facts (configs, IDs, indexes), project terminology, genuinely open questions.

**Doesn't belong:** transient chatter, one-off debugging that led nowhere, raw conversation transcripts,
duplicated content already captured, speculation, or anything not grounded in real project work. Keep the
KB high signal — every entry should earn its place.

## Initializing a new KB

If no KB exists, create `INDEX.md` (with a short header explaining the structure and conventions),
an empty-but-headed `CHANGELOG.md`, and a `glossary.md` seeded with any terms already in play. Then run the
update protocol to populate the first entries from the current conversation. Tell the user the hierarchy is
established and how to keep it growing (invoke this skill at the end of substantive sessions).

## Relationship to the other Russell skills

- `russell-context-retrieval` reads across chats to synthesize a one-time briefing.
- `russell-project-brief` produces a point-in-time status snapshot of one project.
- **This skill** is the durable layer underneath both: it persists the real knowledge so future retrieval
  and briefs start from an accurate, auditable base instead of re-deriving everything from raw chat history.
  A natural pattern: retrieve context → produce a brief → fold the durable parts into the KB.

See `references/templates.md` for per-type entry templates and example INDEX/CHANGELOG formatting.
