# russell-webapp-testing

`russell-webapp-testing` · **Web & Immersive Frontend** cluster · scope: user · snapshot 2026-07-23

## Context

Playwright testing for Russell web apps and internal tools before they reach staff — the proof step behind the validation and red-team gates.

## Purpose

Test Russell Construction web applications and internal tools with Playwright — UI verification, regression checks, and debugging for AskRuss/AskIT front ends, dashboards, and interactive artifacts before they reach staff. Use this skill when the user wants to "test this tool", "verify the UI works", "write Playwright tests", "check for regressions", or validate a Russell web app's behavior. Supports the RussAI validation and red-team stages by proving a tool behaves correctly against expected outputs. Do NOT use for building the app (use russell-web-artifacts) or for testing data correctness in spreadsheets (use russell-xlsx).

## When it fires

Trigger cues: `test this tool`, `verify the UI works`, `write Playwright tests`, `check for regressions`

## Objectives

- Verify UI behavior and check for regressions with Playwright.
- Prove a tool behaves correctly against expected outputs before staff use.
- Support the RussAI validation and red-team stages.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Test Russell Construction web applications and internal tools with Playwright — UI verification, regression checks, and debugging for AskRuss/AskIT front ends, dashboards, and interactive artifacts before they reach staff.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-web-artifacts`, `russell-red-team-reviewer`
- **Governance:** validation gate

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
