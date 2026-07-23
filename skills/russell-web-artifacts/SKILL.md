---
name: russell-web-artifacts
description: >-
  Build complex, multi-component interactive web artifacts for Russell Construction using modern
  frontend tech (React, Tailwind, shadcn/ui) — dashboards, calculators, interactive trackers,
  internal tools, AskRuss/AskIT front ends, and prompt-library or triage interfaces. Use this
  skill when the deliverable is a rich interactive claude.ai artifact with multiple components,
  state, and UI logic — beyond a single static page. Triggers on "build an interactive tool",
  "make a dashboard", "build a React artifact", or extending an existing Russell artifact. Pairs
  with russell-frontend-design (aesthetic direction) and minimal-immersive-html-builder (static
  immersive pages). Do NOT use for simple static HTML or document formatting.
---

# Russell Web Artifacts

Build elaborate interactive artifacts for Russell using React, Tailwind, and shadcn/ui. Use the
base web-artifacts mechanics for component structure and tooling; apply Russell brand and
governance below.

## Design direction

Take aesthetic direction from `russell-frontend-design` and the brand anchors: JVR Blue
`#13377C`, Aqua Blue `#00ABC8`, Aptos-compatible type, disciplined accent use. Build the tool to
do one job well for a specific Russell user.

## Technical constraints (claude.ai artifacts)

- **No browser storage.** `localStorage` / `sessionStorage` are unsupported in claude.ai
  artifacts — hold state in React (`useState`/`useReducer`) only. If persistence is genuinely
  needed, use the artifact persistent-storage API, not browser storage.
- Single-file artifact; CSS/JS inline. Import hooks from `react`; Tailwind core utilities only.
- If the artifact calls the Anthropic API (an "AI-powered artifact"), follow `russell-claude-api`
  for model choice and the API pattern — never hardcode a key.

## Russell tool patterns

- **Dashboards:** governed data in, clear KPIs, brand-colored charts, a visible data-as-of note.
- **Calculators / estimators:** show the inputs and the math; never hide how a number was
  derived.
- **Triage / prompt interfaces:** mirror the `russell-prompt-library` behavior — recommend
  existing library prompts first, label synthesized suggestions clearly.

## Governance (required for any data-backed tool)

A Russell interactive tool is a *surface*, and the five RussAI non-negotiables still apply to
what it shows:

1. Only Nate migrates anything to the production stack.
2. No unvalidated data is presented as authoritative — enforced, not trusted.
3. Displayed results are checked against a baseline, never taken at face value.
4. High-stakes tools (money-grain, safety, broad consumption) clear an independent red-team
   review first.
5. Prefer structured, prepared data; don't have the tool invent a data model on the fly.

Expose an in-artifact "this looks wrong" feedback path for anything staff will act on (SOP §9.2),
and run finished data-backed tools through `russell-russai-sop-preflight`.

---
*Adapted for Russell Construction from Anthropic's `web-artifacts-builder` skill (Apache 2.0).*
