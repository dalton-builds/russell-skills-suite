---
name: russell-xlsx
description: >-
  Create, edit, analyze, and clean spreadsheets (.xlsx, .xlsm, .xltx, .csv, .tsv) for Russell
  Construction work — PSR and budget snapshot comparisons, budget vs. actual variance, AR aging,
  cash-flow projections, commodity-pricing dashboards, vendor comparison matrices, trackers, and
  messy-data cleanup. Use this skill whenever a Russell spreadsheet is the primary input or
  output, including casual references like "the budget xlsx", "compare these two PSR exports", or
  "build a tracker". Enforces zero formula errors, financial color conventions, and RussAI data
  governance on any figures that could reach a decision or production. Do NOT use when the
  deliverable is a Word doc, deck, or PDF.
---

# Russell XLSX — Spreadsheets & Financial Models

Use the base spreadsheet mechanics (openpyxl / formula construction, charting, template
preservation). This skill adds Russell's numeric discipline and governance, because Russell
spreadsheets frequently drive real money and project decisions.

## Output requirements (hard rules)

- **Zero formula errors.** Deliver with no `#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A`, or `#NAME?`.
- **Preserve existing templates exactly.** When updating a Russell template (PSR, budget, tracker),
  match its existing format, fonts, and conventions. Established template conventions override any
  default styling.
- **Financial color conventions:** blue text = hardcoded inputs; black = formulas; green = links
  to other sheets in the same workbook; red = links to external files; yellow fill = key
  assumptions needing attention.
- **Number formatting:** years as text ("2024"), currency `$#,##0` with units in the header
  ("Revenue ($mm)"), zeros shown as "-", percentages `0.0%`.

## Russell workflow patterns

- **PSR / budget snapshot compare:** load prior and current snapshots, compute line-item
  movement, flag possible misses, double-counting, and large swings. Present the diff clearly;
  do not silently overwrite either source. Keep provenance per figure.
- **Commodity-pricing dashboard:** structured inputs, clear assumption cells, chart the trend,
  and prepare an executive-summary tab suitable for SharePoint publishing.
- **Trackers / matrices:** consistent headers, frozen panes, filterable, alternating light row
  fills (Fog Gray acceptable for on-brand output).

## Governance — this matters most for xlsx

Financial and project figures are exactly the "money-grain" and "broad-consumption" cases the
RussAI SOP guards. Therefore:

1. **No unvalidated data reaches a production answer or a leadership decision** presented as
   authoritative (non-negotiable #2). Compute against known-good source data.
2. **Check against the baseline** — the AI's computed result is never taken at face value.
   Reconcile totals to the source ("does this tie out?") and show the check.
3. If the spreadsheet output feeds a RussAI capability, run `russell-russai-sop-preflight` before
   it is considered done, and remember only Nate migrates anything to production.

Flag any financial-reporting, tax, or claims content for professional review — this skill drafts
and computes; it does not give accounting or legal judgment.

---
*Adapted for Russell Construction from Anthropic's `xlsx` skill (source-available; see original
LICENSE terms).*
