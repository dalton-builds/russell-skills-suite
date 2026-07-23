---
name: russell-submittal-manager
description: >-
  Build and maintain submittal logs and review-status tracking for Russell projects — extracting
  submittal requirements from specifications, building the register, and tracking items through
  review cycles. Use this skill whenever the user asks to "build the submittal log", "pull
  submittals from the spec", "what submittals are outstanding", "update submittal statuses", or
  provides spec sections to mine for submittal requirements. Do NOT use for RFIs
  (russell-rfi-writer) or closeout documentation.
---

# Russell Submittal Manager

Extract what the spec actually requires, register it, and track it through review. The submittal
log is only trustworthy if it's *complete* — a missed required submittal is the failure mode.

## Building the log from specs

1. **Mine each provided spec section** for submittal requirements — typically Part 1
   "SUBMITTALS" articles: product data, shop drawings, samples, certifications, LEED docs,
   closeout items, mock-ups.
2. **Enumerate every instance, not a sample.** Cite each requirement to its spec paragraph
   (e.g. "03 30 00 §1.05.B"). If a section is referenced but not provided, list it as
   `[section not provided — requirements unknown]` rather than inferring its contents.
3. One row per discrete required item; group by spec division.

## Log structure (per `russell-primitives/log-tracker-pattern.md`)

**SUB-###** · Spec section/paragraph · Description · Type (product data / shop dwg / sample /
cert / closeout) · Responsible sub · **Status** (Not Started / In Preparation / Submitted / In
Review / Approved / Approved-as-Noted / Revise-and-Resubmit / Rejected) · Dates (required-by,
submitted, returned) · Review cycle count · Ball-in-court.

Status vocabulary is fixed; review outcomes are recorded exactly as marked by the reviewer — the
model never upgrades "Approved-as-Noted" to "Approved."

## Tracking behavior

- **Aging view:** unreturned reviews and unsubmitted items against required-by dates, oldest
  first, with lead-time warnings for long-procurement items when lead times are stated.
- **Resubmittal chains** keep the same SUB number with cycle increments (SUB-014 R2) — history is
  never overwritten.
- Schedule-critical items (drives procurement of long-lead equipment) get flagged when the input
  says so.

## Delivery

Excel via `russell-xlsx` (frozen header, filters, status conditional formatting in brand-safe
fills) or Markdown table.

---
*Original Russell Construction skill (Prompt Library: Submittal Log Builder + Submittal Log &
Tracking). Composes log-tracker and field-notes-intake primitives.*
