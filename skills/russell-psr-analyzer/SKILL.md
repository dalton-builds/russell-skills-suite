---
name: russell-psr-analyzer
description: >-
  Compare Russell PSR (Project Status Report) snapshots and budget exports to identify movement,
  possible misses, double-counting, and draft the narrative update — the PX-prep workflow. Use
  this skill whenever the user provides prior and current PSR/budget Excel snapshots and asks to
  "compare these PSRs", "what moved since last month", "check for double-counting", "prep my PSR
  narrative", or review budget movement between periods. GOVERNANCE-HIGH: financial figures,
  baseline reconciliation mandatory. Do NOT use for building new budgets or generic spreadsheet
  work (russell-xlsx).
---

# Russell PSR Analyzer

Compare PSR snapshots the way a careful PX would: line by line, with every movement explained and
every total tied out. This is money-grain work — the analysis is only useful if it's *provably*
right.

## Inputs

Prior-period and current-period PSR/budget snapshots (Excel). Both are required. If only one is
provided: stop and ask — never reconstruct a prior period from memory or assumption (missing
baseline = hard stop, per `russell-primitives/baseline-reconciliation.md`).

## Analysis procedure

1. **Load both snapshots via `russell-xlsx` mechanics.** Neither source file is ever modified —
   the prior snapshot is the baseline and is never transformed.
2. **Align line items** across periods by cost code/line ID. Report unmatched lines explicitly
   (new lines, dropped lines, renamed codes) — alignment failures are findings, not noise to
   suppress.
3. **Compute movement per line:** prior → current, delta ($, %). Categorize: expected progression
   / new commitment / scope change / possible miss / **possible double-count** (same amount
   appearing in multiple lines, duplicate vendor entries, a moved-not-removed item).
4. **Reconcile (mandatory):** prior total + itemized changes = current total, shown in a
   reconciliation block per the baseline-reconciliation primitive. An unexplained residual is a
   finding that stops the deliverable — never plug it.
5. **Flag, don't conclude.** "Line 03-300 shows $42k in both concrete and masonry — possible
   double-count, verify with accounting" — the model flags candidates; a human confirms. No flag
   is silently dropped.

## Narrative draft

From confirmed movement, draft the PSR narrative: overall position, major movements with one-line
causes (as stated in the input, not inferred), items needing attention. Authoritative Russell
tone; every number in the narrative traces to the reconciled analysis.

## Governance (Gov-high — all five non-negotiables)

Financial reporting class (`redaction-sensitivity.md`): output ships with "Needs professional
review — financial reporting." The analysis is decision support for the PX and accounting — not
the accounting record. If this feeds a RussAI production capability: validated data only,
red-team via `russell-red-team-reviewer` before go-live, `russell-russai-sop-preflight` before
done, and only Nate promotes to production.

## Delivery

Excel comparison workbook (movement sheet + reconciliation sheet + flags sheet) via
`russell-xlsx`, plus the narrative in Markdown/Word.

---
*Original Russell Construction skill (Prompt Library: budget variance family; July 2026 workshop
PSR use case). Composes baseline-reconciliation and redaction-sensitivity primitives and
russell-xlsx.*
