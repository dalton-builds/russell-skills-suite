# Contributing & maintenance

This suite follows the build discipline encoded in
[`skills/russell-skill-creator`](./skills/russell-skill-creator/). Read that skill before authoring
or editing anything here; the notes below summarize it for repo contributors.

## Build discipline

1. **Review current state first.** The `SKILL.md` files are the authoritative record. Read a skill's
   current `SKILL.md` and reference files before expanding it — do not reason about its contents from
   memory.
2. **Approval checkpoint before building.** Propose the skill (name, description, scope, the gap it
   closes, where it sits in the taxonomy) and get explicit approval before writing the full
   implementation.
3. **Non-duplication.** Check any new skill against the existing clusters (see `CATALOG.md`) and flag
   overlap rather than duplicating logic.
4. **Consolidate, don't fork.** Centralize shared logic (redaction, KB schemas, brand rules). If two
   skills need the same rule, point both at one source.

## Writing a good SKILL.md

- The frontmatter `description` is a **trigger, not a summary**. Pack it with the real phrases a
  Russell user would type, the tools they name (Procore, PSR, SharePoint, Copilot Studio, n8n), and
  the office/role names — plus a `Do NOT use for` clause.
- Put the critical path first (progressive disclosure). Keep the body lean; push depth into reference
  files.
- **No secrets, keys, or tokens** in any file. (A private-key-shaped string in
  `references/redaction-rules.md` is an intentional redaction *example*, not a live secret.)

## Brand & governance layering

- Skills producing user-facing documents/decks/web content must apply `russell-brand-guidelines` by
  reference (do not fork it).
- Skills touching data, automation, or production paths must carry the five RussAI non-negotiables
  and Nate-only production migration, and route finished artifacts through
  `russell-russai-sop-preflight` (and `russell-red-team-reviewer` when tagged money-grain, safety, or
  broad-consumption).

## Packaging

One skill per folder, `SKILL.md` at its root, reference/script files alongside. To publish a single
skill to the Claude.ai Skills UI, zip that skill's folder and upload it.

## Keeping the packaging docs in sync

Each skill folder carries two repo-only documents:

- `ABOUT.md` — context, purpose, development cycle, and outcomes & objectives.
- `metadata.yaml` — machine-readable metadata (cluster, triggers, objectives, governance, supporting
  files).

When you change a `SKILL.md`, update these two alongside it. The **Development cycle** and
**Outcomes** sections of `ABOUT.md` are the ones most likely to contain a maintainer template
(`_...to be logged by maintainer_`) — fill those in as real history and results accumulate rather
than inventing them.
