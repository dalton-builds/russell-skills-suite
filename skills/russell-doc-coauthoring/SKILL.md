---
name: russell-doc-coauthoring
description: >-
  Co-author substantial Russell Construction documents through a structured gather → refine →
  reader-test workflow — SOPs, cross-office playbooks, project engineer playbooks, office
  procedures manuals, employee handbook sections, scopes of work, and standardized process
  documents. Use this skill when the user wants to BUILD a document collaboratively over multiple
  turns ("help me write our change-event SOP", "let's draft the PE playbook", "co-author this
  procedure"), especially when standardizing a process across the QC, STL, KC, and Springfield
  offices. Distinct from russell-project-brief (status snapshots) and russell-docx (final
  formatting). Do NOT use for quick one-shot documents or short emails.
---

# Russell Document Co-Authoring

Build long, important Russell documents *with* the user, in three phases, rather than producing a
one-shot draft. Best fit for SOPs, playbooks, manuals, and standardized processes meant to work
the same way across every office.

## Phase 1 — Gather

Before writing, establish:

- **Purpose and trigger:** what process this documents and when it applies.
- **Authoritative source:** the vetted origin (a Procore guide, an existing SOP, a subject-matter
  expert). Russell rule: a process document is only packageable once its source is confirmed
  authoritative — never standardize an unvetted process as if it were official.
- **Audience and offices:** who follows this, and whether it must hold across QC / STL / KC /
  Springfield or is office-specific.
- **Existing conventions:** match Russell's established SOP/playbook structure if one exists.

Ask only the questions that materially shape the document. Then propose an outline and confirm
before drafting.

## Phase 2 — Refine

Draft section by section. After each substantial section, pause for the user's edits rather than
racing to a full draft. Keep the structure consistent (numbered steps, clear roles,
responsibilities, decision points). Preserve the user's language and terminology — you are
co-authoring, not rewriting their voice.

## Phase 3 — Reader-test

Before calling it done, pressure-test as the intended reader would:

- Could a new project engineer follow this without asking a question?
- Are roles and hand-offs unambiguous (who does what, who signs off)?
- Are there gaps, contradictions, or steps that assume undocumented knowledge?

Surface what's missing rather than papering over it.

## Output & brand

Deliver the final document through `russell-docx` with full brand application (JVR Blue headings,
Aptos, embedded logo, footer page numbers). For a slide-based playbook, use `russell-pptx`.

## Governance

If the process documents anything that touches RussAI builds, production data, or the agent
stack, keep the five non-negotiables intact in the text and route the finished artifact through
`russell-russai-sop-preflight`. Do not let a co-authored doc quietly relax a governance rule.

---
*Adapted for Russell Construction from Anthropic's `doc-coauthoring` skill (Apache 2.0).*
