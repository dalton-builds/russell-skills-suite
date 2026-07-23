---
name: russell-rfi-writer
description: >-
  Draft RFIs (Requests for Information) from Russell field notes, photos, or described conflicts,
  and maintain the RFI log. Use this skill whenever the user asks to "write an RFI", "draft an
  RFI from these notes", "log this RFI", "what's outstanding in the RFI log", or describes a
  drawing conflict, spec ambiguity, or missing information needing designer/engineer response.
  Produces clear, answerable RFIs with proposed solutions and a disciplined log. Do NOT use for
  submittals (russell-submittal-manager) or change orders.
---

# Russell RFI Writer & Log

Draft RFIs that get answered fast, and keep the log honest. A good RFI asks one specific,
answerable question with enough context that the architect doesn't need a phone call.

## Drafting an RFI

Intake per `russell-primitives/field-notes-intake.md` — the conflict usually arrives as messy
field notes or a photo. Extract; never invent references you can't trace to the input.

**Structure:**
- **RFI number** (per log) · **Project** · **Date** · **To / From** · **Response needed by**
  (with schedule impact if the date drives one).
- **Subject:** one specific line ("Conflict: S2.1 footing elevation vs. P1.0 sleeve at grid C4").
- **Reference:** drawing sheets, spec sections, details — exact, verified against the input.
- **Question:** one question per RFI. Multiple questions = multiple RFIs. State what was
  observed, what conflicts or is missing, and precisely what decision is needed.
- **Suggested resolution** (when the field has one): proposed as an option, clearly labeled —
  never as direction already taken.
- **Cost/schedule impact:** "potential impact — TBD" unless quantified; never assert entitlement
  in an RFI (claim-sensitive; see `redaction-sensitivity.md`).
- **Attachments:** photos/sketches referenced by name.

## Wording discipline

RFIs become exhibits. Factual, neutral, specific. No fault language, no "as you failed to
show…", no design direction disguised as a question. If the underlying issue smells like a
change order, note that internally — the RFI itself stays a question.

## The RFI log

Per `russell-primitives/log-tracker-pattern.md`: RFI-### sequential, controlled statuses (Open /
In Review / Answered–Closed / Void), one ball-in-court party, dates, reference, and an aging view
of overdue responses on request. Answers are logged verbatim with the date received — the model
never paraphrases an answer into the log.

## Delivery

Markdown/Word (via `russell-docx`) for the RFI document; Excel log via `russell-xlsx`.

---
*Original Russell Construction skill (Prompt Library: RFI Draft from Field Notes + RFI Log).
Composes field-notes-intake, log-tracker, and redaction-sensitivity primitives.*
