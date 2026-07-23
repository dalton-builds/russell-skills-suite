---
name: russell-webapp-testing
description: >-
  Test Russell Construction web applications and internal tools with Playwright — UI verification,
  regression checks, and debugging for AskRuss/AskIT front ends, dashboards, and interactive
  artifacts before they reach staff. Use this skill when the user wants to "test this tool",
  "verify the UI works", "write Playwright tests", "check for regressions", or validate a Russell
  web app's behavior. Supports the RussAI validation and red-team stages by proving a tool behaves
  correctly against expected outputs. Do NOT use for building the app (use russell-web-artifacts)
  or for testing data correctness in spreadsheets (use russell-xlsx).
---

# Russell Webapp Testing

Verify Russell web tools behave correctly before staff rely on them. Use the base webapp-testing
mechanics (Python Playwright scripts; the `with_server.py` helper to start servers, wait for
readiness, run automation, and clean up). Apply the Russell testing lens below.

## What to test for Russell tools

- **Functional correctness:** the tool does what its design doc says, across the real user
  workflows (a PM checking status, a leader reviewing a dashboard).
- **Output integrity:** displayed figures match the governed source. A UI test that only checks
  "the page rendered" is not enough for a data-backed Russell tool — assert the *values*.
- **Feedback path:** the in-tool "this looks wrong" path (SOP §9.2) exists and works.
- **Regression:** re-run the approved-output checks after any change, so a fix doesn't silently
  break a validated result.

## Role in RussAI governance

This skill directly supports two non-negotiables:

- **Baseline check (#3):** automated tests are how you prove, repeatably, that the tool's output
  ties out to the gospel baseline rather than merely looking plausible.
- **Red-team support (#4):** the independent reviewer can re-run these tests. Write them so a
  reviewer who has only the design doc and the build can execute and understand them — enumerate
  the cases, don't hand-wave "tested green."

Testing does not promote anything to production — only Nate does that (#1). Passing tests are an
input to the red-team and promotion decision, not a substitute for them.

## Practice

- Keep tests deterministic and self-contained; seed known inputs.
- Capture screenshots on failure for the reviewer.
- Never point tests at production data or live client systems; use prepared test data.

---
*Adapted for Russell Construction from Anthropic's `webapp-testing` skill (Apache 2.0). Governance
sourced from the Russ AI Agent Stack Build & Implementation SOP v0.7.*
