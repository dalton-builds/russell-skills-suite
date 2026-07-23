---
name: russell-punch-list
description: >-
  Organize punch lists from Russell walkthrough notes, Plaud recordings, photos, or inspection
  fragments. Use this skill whenever the user asks to "build the punch list", "organize these
  walkthrough notes", "turn this inspection into punch items", or provides closeout/walkthrough
  input meant to become tracked deficiency items. Produces numbered punch items grouped by
  location and trade with responsible party and status tracking. Do NOT use for daily reports
  (russell-daily-report) or QC checklists.
---

# Russell Punch List Organizer

Convert walkthrough chaos into a trackable punch list. A good punch item is one a subcontractor
can fix without calling to ask what it means.

## Intake

Apply `russell-primitives/field-notes-intake.md`. Walkthrough notes jump between rooms and
trades — triage every fragment into an item before formatting so nothing is dropped. Photos are
evidence: reference each item's photo(s) by filename.

## Item structure (per `russell-primitives/log-tracker-pattern.md`)

**ID** (PL-001, sequential) · **Location** (room/area, plan-grid if stated) · **Trade** ·
**Responsible party** (sub/company — one owner per item) · **Description** (specific and
verifiable: "Touch up drywall scuff, north wall of Rm 214 at light switch", not "fix wall") ·
**Photo ref** · **Status** (Open / In Progress / Ready for Review / Complete–Verified) ·
**Date identified / date due / date verified**.

## Rules

- One deficiency per item — never bundle "paint issues throughout."
- Group the deliverable by location first, then trade (walk-order beats trade-order for
  verification).
- Verification is human: items move to Complete–Verified only when a named person confirms.
  The model never closes an item.
- Vague fragments become items flagged `[clarify with author]` rather than being sharpened by
  guesswork.
- Deficiency wording stays factual (see `redaction-sensitivity.md` — claim-sensitive class).

## Delivery

Markdown table by default; Excel tracker via `russell-xlsx` (frozen header, filters, aging view
of overdue items) on request.

---
*Original Russell Construction skill (Prompt Library: Punch List Organizer from Field Notes).
Composes field-notes-intake, log-tracker, and redaction-sensitivity primitives.*
