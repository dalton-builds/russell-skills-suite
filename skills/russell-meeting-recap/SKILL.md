---
name: russell-meeting-recap
description: >-
  Process Russell meeting transcripts and jobsite recordings into structured recaps — Teams
  transcripts, Plaud site-walk recordings, OAC meetings, workshops, and internal meetings. Use
  this skill whenever the user asks to "recap this meeting", "summarize the transcript", "pull
  action items from this call", "process my Plaud notes", or provides a transcript/recording
  output. Produces the Russell recap format: executive takeaway, notes summary, personalized
  contributions, action-item table with owners and status, and workflow/idea capture. Do NOT use
  for daily reports (russell-daily-report) or reconstructing past chat history
  (russell-context-retrieval).
---

# Russell Meeting Recap & Jobsite Notes

Turn a transcript or recording into the Russell recap format — modeled on the AI Workshop recap
standard. Covers both conference-room meetings and jobsite walk-throughs (absorbed jobsite-notes
scope).

## Intake

Apply `russell-primitives/field-notes-intake.md`: attribute statements to speakers; preserve
wording for commitments and directions given; mark unclear attributions `[unclear — confirm]`
rather than guessing who said what. Distinguish decisions (made) from ideas (floated) from
hypotheticals — never promote a brainstorm to a commitment.

## Recap structure (the Russell standard)

**Header:** Meeting name · date · source (transcript/recording) · prepared for.
**Executive takeaway:** 2–3 sentences — what the meeting was really about and what changed.
**Meeting notes summary:** bulleted, attributed by name, in discussion order, substantive points
only.
**[Requester]'s contributions & commitments:** what the requesting user said, offered, and
committed to — recaps are personalized to their reader.
**Action items table:** Action · Details · Owner(s) · Status (Open / Pending [dependency] /
Done). Every action has exactly one accountable owner; "the group" is not an owner.
**Workflows & ideas raised:** table of workflow · what was discussed · people · potential value /
next step — this feeds the idea pipeline, so capture even early-stage items, labeled as
exploratory.

## Jobsite mode

For site-walk recordings, add: location context per item (tie notes to areas/rooms when stated),
observed conditions vs. direction given (kept distinct), and items that should spawn punch-list
entries or RFIs — flagged as candidates and handed to `russell-punch-list` /
`russell-rfi-writer`, not auto-created.

## Sensitivity

Apply `russell-primitives/redaction-sensitivity.md`. Personnel, claim-adjacent, or client-pricing
discussion gets factual treatment and a review flag before distribution beyond attendees.

## Delivery

Markdown default; branded Word/PDF via `russell-docx` for distribution.

---
*Original Russell Construction skill (Prompt Library: meeting recap family; July 2026 AI Workshop
recap as the format standard). Composes field-notes-intake and redaction-sensitivity primitives.*
