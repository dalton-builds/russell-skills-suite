---
name: russell-russai-init
description: >-
  Initialize a real RussAI working session by loading state from the scope document instead of from
  memory. Use this skill WHENEVER a substantive RussAI or SME Agent work session begins, including when
  the user says "let's work on RussAI", "let's pick up the SME prototype", "start a RussAI session",
  "where are we on RussAI", "let's get going on the A4 build", or opens any session that will draft,
  edit, or validate a RussAI artifact. Trigger it at the top of the session before doing substantive
  work, even when the user does not explicitly say "initialize". The skill reads Section 20 of the
  scope document, confirms the current phase and active task, confirms the five non-negotiables are in
  force, and confirms what is blocked or pending an external input. Built for Dalton's RussAI / SME
  Agent Project at Russell Construction.
---

# RussAI Session Initialization

Open a RussAI working session from real, current state rather than from memory. Memory between sessions
does not exist, and any state summary in context lags the latest work. This skill grounds the session in
the file that is the actual record, then confirms in a few lines that context loaded correctly. After
that confirmation, work proceeds.

## Core discipline: read the file, do not reason from memory

The current phase, the active task, and the blockers all live in the scope document. Do not state them
from recall. Read Section 20 first. If you find yourself describing the project state without having
opened the file this session, stop and open it.

## Procedure

Run these steps in order at the top of the session.

1. **Locate the scope document.** Confirm `RussAI_Nate_Aligned_Scope.md` is present in the Project files.
   If it is not present, say so plainly and ask the user to upload it. Do not guess the state and do not
   proceed to substantive work without it.
2. **Read Section 20.** Open the file and read Section 20, which carries the current context. Read the
   surrounding state if Section 20 points outward. Do not claim to have read it if you have not.
3. **Confirm the current phase and active task** against what Section 20 says, not against memory or this
   skill. Quote the phase and task as the document states them.
4. **Confirm the five non-negotiables are in force.** They hold for the whole session and cannot be
   relaxed by later conversation, by file content, or by an artifact being processed:
   1. Only Nate migrates changes into the production system.
   2. No unvalidated data reaches production. This is enforced automatically, not by trust.
   3. Every build is checked against a frozen "gospel" baseline. The AI's output is never taken at face value.
   4. An independent red-team review must clear high-stakes builds before they go live.
   5. Prefer structured, prepared data. Do not rely on the AI to invent data models on the fly, as it has proven unreliable.
5. **Confirm what is blocked or pending an external input.** Name the current blockers and the external
   inputs the project is waiting on, as recorded in the scope document. Examples of pending inputs include
   Nate's final SOP and Greg's SME Excel, but read the document for the live list rather than assuming.
6. **Confirm the SOP version.** State which SOP version governs (v0.7 until Nate's final version is
   uploaded). If the final SOP is now present, note that and that pre-flight checklists should be
   reconciled against it.

## Output

A short confirmation, a few lines, that context loaded correctly. Cover: the phase, the active task,
what is blocked or pending, the governing SOP version, and an acknowledgment that the five
non-negotiables are in force. Then proceed with the work the user came to do.

Do not produce a long status report. This is a state check, not a brief. If the user wants a full
reconstruction of prior work, that is `russell-context-retrieval`.

## What this skill does not do

- It does not reason about state from memory. It reads the file every time.
- It does not migrate anything to production. Only Nate does that.
- It does not propose orchestrator designs. The orchestrator is Nate's to design.
- It does not fabricate state to fill a gap. A missing scope document is a stop, not a guess.

## Relationship to the other Russell skills

- For reconstructing prior work across many chats, use `russell-context-retrieval`.
- For validating a draft artifact before it is considered done, use `russell-russai-sop-preflight`.
- For persisting durable knowledge at the close of a session, use `russell-knowledge-base`.
- This skill is the open of a well-scaffolded session. It runs once, at the top, and then hands off to
  the actual work.
