---
name: russell-aec-risk-register
description: >-
  Build and maintain project risk registers and risk assessment matrices for Russell projects —
  capturing risks from meetings, field observations, and project reviews into a scored,
  owner-assigned register suitable for leadership and board-prep packages. Use this skill whenever
  the user asks to "build a risk register", "score these risks", "update the risk matrix", "what
  are the top project risks", or raises risks needing structured tracking. Do NOT use for safety
  incident reporting or QC checklists.
---

# Russell AEC Risk Register

Track project risks so leadership sees the real top-N with owners and movement — not a stale list
that gets skimmed. Risks come from meetings (`russell-meeting-recap` flags candidates), field
input, and project reviews.

## Register structure (per `russell-primitives/log-tracker-pattern.md`)

**RISK-###** · Description (specific: cause → event → impact, "Steel fabricator capacity
[cause] may delay sequence 3 delivery [event], pushing enclosure past winter [impact]") ·
Category (schedule / cost / design / procurement / site / contract / resource) ·
**Probability** (1–5) · **Impact** (1–5) · **Score** (P×I) · Owner (one person) ·
Response strategy (avoid / mitigate / transfer / accept) · Mitigation actions + due dates ·
Status (Open / Mitigating / Realized / Retired) · Date raised / last reviewed · Source.

## Scoring discipline

- Scores come from the input or the user — where the user hasn't scored, propose a score with the
  reasoning shown, labeled `proposed`, for the user to confirm. The model's score is never
  silently authoritative.
- The matrix view (5×5 P/I grid) uses brand-safe status colors: Citron Green (low), Fog/Flint
  Gray (medium), Safety Orange (high) — per `russell-brand-guidelines` accent rules.
- **Movement matters:** when updating, show what changed since last review (new / escalated /
  retired), not just the current snapshot.

## Leadership view

On request, produce the board-prep cut: top 5–10 by score, one line each, owner, and the single
next mitigation step — built for the leadership audience (tie to Safety and Client-Centric values
where genuine). Deliver branded via `russell-docx`/`russell-pptx`.

## Sensitivity

Risk registers are client/project-sensitive and often claim-adjacent (`redaction-sensitivity.md`):
contract and dispute risks get factual wording and a legal-review flag before external sharing.
A realized risk that becomes a claim moves to claim-sensitive handling entirely.

## Delivery

Excel register via `russell-xlsx`; matrix + leadership summary via `russell-pptx`/`russell-docx`.

---
*Original Russell Construction skill (Prompt Library cluster: Project Risk Register + Risk
Assessment Matrix + Board Meeting Prep). Composes log-tracker and redaction-sensitivity
primitives.*
