---
name: russell-template-builder
description: >-
  Turn a source document (SOP, FAQ, KB article, policy, process guide, meeting recap, spec, or
  similar) plus a short instruction into a repeatably branded, copy-and-paste Russell Construction
  template that others can reuse. Use this skill whenever the user provides a document and wants a
  reusable template built FROM its subject matter — "make a template out of this SOP", "turn this
  FAQ into a reusable format", "build me a fill-in-the-blanks version of this", "standardize this
  process into a template", or "create a copy-paste template for [topic]". The skill reads the
  source, infers the right template structure for that subject, and emits a branded, placeholder-
  driven template plus a filled example. Do NOT use for one-off documents with no reuse intent, or
  for finding existing prompts (use russell-prompt-library).
---

# Russell Template Builder

Convert a real Russell document into a reusable, on-brand template — so the next person doesn't
start from a blank page. The output is a *pattern*, not a copy: the specific content becomes
structure, and structure becomes fill-in-the-blank placeholders.

## Inputs

1. **A source document** — SOP, FAQ, KB article, policy, process guide, meeting recap, scope,
   spec, or any structured Russell document (read it via `russell-pdf` / `russell-docx` mechanics
   as needed).
2. **A short instruction** — what the template is for and who will reuse it (e.g. "a reusable
   change-event process template for PEs", "a standard FAQ format for any new tool rollout").

If the instruction is missing, infer the reuse intent from the document and state your assumption
in one line before building.

## Procedure

1. **Read and classify the source.** Identify its document *type* (procedure, FAQ, policy,
   report, checklist, meeting recap, scope, etc.) and its subject matter. The type determines the
   template skeleton; the subject determines the guidance text.
2. **Extract the reusable skeleton.** Separate what is *structural and repeatable* (section
   headings, ordered steps, roles, decision points, recurring fields) from what is *instance-
   specific* (this project's name, these numbers, this date). Keep the structure; replace the
   specifics.
3. **Insert clear placeholders.** Use bracketed, self-describing tokens:
   `[project_name]`, `[client_name]`, `[office: QC/STL/KC/Springfield]`, `[date]`, `[owner]`,
   `[step_description]`, `[decision_point]`, `[responsible_role]`. Preserve any placeholder style
   already used in Russell templates.
4. **Add inline guidance.** Under each section, a short italic prompt telling the reuser what goes
   there (mirroring how Russell design-doc templates use italic guidance). Guidance is replaceable
   instruction text, visually distinct from real content.
5. **Produce a filled example.** Generate one worked example using the source's own subject, so
   the reuser sees the template both empty and completed.
6. **Emit copy-paste-ready output.** Default to clean Markdown that pastes cleanly into Word,
   Teams, SharePoint, or Claude. If the user wants a formatted file, hand off to `russell-docx`
   (Word template / `.dotx`) or `russell-pptx` (deck template) with full brand application.

## Repeatable branding

Every template carries Russell's identity so reuse stays on-brand:

- **Formatted output:** apply `russell-brand-guidelines` via `russell-docx`/`russell-pptx` — JVR
  Blue headings, Aptos, embedded logo, footer. For a true reusable Word template, deliver a
  `.dotx`.
- **Plain-text/Markdown output:** consistent heading hierarchy and a standard header block
  (Title / Owner / Office / Date / Version) so every template of a given type looks the same.
- **Versioning:** include a version line and a "based on: [source document]" note so templates
  stay traceable.

## Type-specific skeletons (starting points)

- **Procedure / SOP →** Purpose · Scope · Roles · Steps (numbered) · Decision points · Definition
  of done · Owner/version.
- **FAQ →** Audience · grouped Q&A (real anticipated questions) · "Who to ask" · last-updated.
- **Policy →** Purpose · Applies to · Policy statements · Exceptions · Contact · effective date.
- **Meeting recap →** Date/attendees · Executive takeaway · Notes · Action items (owner/status) ·
  follow-ups.
- **Scope / spec →** Objective · In/out of scope · Requirements · Assumptions · Acceptance
  criteria.
- **Report →** Executive summary · sections · data (with source) · risks · next steps.

## Governance

- If the source document is an SOP or process that will be *standardized across offices* or
  packaged into another skill, it must be confirmed authoritative first — do not turn an unvetted
  draft into an official-looking reusable template (mirrors the RussAI rule on vetted sources).
- If the template will hold figures pulled from a Russell system, leave those as placeholders with
  a validation note rather than baking in unverified numbers.
- Preserve any redaction/sensitivity conventions from the source; do not carry client-sensitive or
  PII specifics into a reusable template — they become placeholders.

## Output summary

Close by telling the user: the template type detected, the placeholders they'll need to fill, the
recommended output format, and how to reuse it (copy-paste vs. `.dotx` vs. deck).

---
*Original Russell Construction skill. Composes the adapted `russell-docx`, `russell-pptx`,
`russell-pdf`, and `russell-brand-guidelines` skills; governance sourced from the Russ AI Agent
Stack Build & Implementation SOP v0.7.*
