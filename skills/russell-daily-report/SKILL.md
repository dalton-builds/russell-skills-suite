---
name: russell-daily-report
description: >-
  Generate daily construction reports for Russell projects from field input — Plaud recordings,
  walkthrough notes, superintendent voice memos, photos, or typed fragments. Use this skill
  whenever the user asks to "write the daily report", "turn these site notes into a daily",
  "generate today's construction report", or provides raw jobsite input meant for the daily log.
  Produces the standard Russell daily report structure with weather, manpower, work performed,
  deliveries, issues, and safety observations. Do NOT use for meeting recaps
  (russell-meeting-recap) or punch lists (russell-punch-list).
---

# Russell Daily Construction Report

Turn raw field input into a complete, defensible daily report. Daily reports are the project's
contemporaneous record — they matter most months later, in a dispute, so completeness and
factual wording beat polish.

## Intake

Apply `russell-primitives/field-notes-intake.md`: extract, never invent; mark missing fields
`[missing — confirm]`; preserve original wording for directives received and deficiencies
observed; attribute items to their source.

## Report structure

**Header:** Project · Report # · Date · Author · Weather (conditions, temp, impact on work) ·
Site conditions.
**Manpower:** by trade/subcontractor — company, headcount, hours, area worked. Total at bottom.
**Work performed:** by trade and location, specific ("CMU block at grid line 3–5, second lift"),
past tense, factual.
**Equipment on site / deliveries received.**
**Issues & delays:** what, where, cause *as observed*, who was notified. Factual wording only —
no causation conclusions or fault language (claim-sensitive; see
`russell-primitives/redaction-sensitivity.md`).
**Visitors & inspections:** who, from where, outcome.
**Safety:** observations, toolbox talks held, incidents (facts only, route incidents to the
safety owner — never minimize).
**Photos:** referenced by filename/number with one-line captions.

## Rules

- Anything not in the input does not go in the report. An empty section reads "None reported,"
  which is itself information.
- Weather delays and disruption get precise time bounds when stated ("rain 10:30–13:00, concrete
  pour postponed").
- Consistent voice: factual, past tense, no editorializing.

## Delivery

Markdown by default (pastes into Procore). Formatted Word via `russell-docx` on request.

---
*Original Russell Construction skill (Prompt Library: Daily Construction Report Generator).
Composes field-notes-intake and redaction-sensitivity primitives.*
