---
name: russell-russai-sop-preflight
description: >-
  Validate a RussAI draft artifact against Nate's SOP before it is considered done or sent to Nate. Use
  this skill WHENEVER an A2 design doc, a prototype build plan, a tracker, or any RussAI deliverable is
  about to be finalized, signed off, marked complete, or handed to Nate, including when the user says
  "is this ready", "can I send this to Nate", "check this against the SOP", "is this done", "pre-flight
  this", or "review this build plan". Trigger it at the moment an artifact moves from drafting toward
  done, even when the user does not name the SOP. The skill runs a checklist against the SOP and returns
  either a pass or a specific list of what is missing. Built for Dalton's RussAI / SME Agent Project at
  Russell Construction.
---

# RussAI SOP Pre-Flight Validation

Catch the gaps before an artifact is called done or sent to Nate. This skill runs a fixed checklist
against the SOP and returns a clear verdict: pass, or a specific list of what is missing. It does not
soften the result and it does not pass an artifact on the strength of its own confidence. Every build is
checked against the frozen baseline; the AI's output is never taken at face value.

> **Reconciliation note (visible and required).** This checklist is built against SOP v0.7. When Nate's
> final SOP arrives and is uploaded to the Project, reconcile every item below against it and update this
> skill. Until then, state plainly that the check ran against v0.7.

## When to run

Run this when a draft artifact is about to be considered done or sent to Nate. Typical artifacts: an A2
design doc, a prototype build plan, a tracker. If the artifact is still mid-draft and not headed for
sign-off, this is premature; keep working.

## The checklist (SOP v0.7)

Check the artifact against each item. For each, record met or not met, with a one-line reason.

1. **Decomposition declared.** Does the artifact state how the work is decomposed into independently
   validatable pieces, rather than treating a join as a single step? A prototype that bundles SME lookup
   and industry standards together without proving each alone fails this.
2. **Baseline identified and frozen.** Is the "gospel" baseline named, and is it frozen for this build so
   output can be checked against it? An artifact that has nothing to check against fails this.
3. **Source locked.** Is the data source identified and pinned, with a single authoritative version (no
   two versions of the same file coexisting)? Prefer structured, prepared data over anything the model
   would invent on the fly.
4. **Exit gate named.** Does the artifact name the gate that decides when this piece is done and who
   validates it? "It works" is not an exit gate. The gate must be explicit.
5. **No production promotion promised or implied.** Does the artifact avoid promising, scheduling, or
   implying promotion to production? Only Nate migrates to production, and only after validation and, for
   high-stakes builds, an independent red-team review. Language that assumes promotion fails this.
6. **Five non-negotiables respected.** Does nothing in the artifact break any of:
   1. Only Nate migrates changes into the production system.
   2. No unvalidated data reaches production. This is enforced automatically, not by trust.
   3. Every build is checked against a frozen "gospel" baseline. The AI's output is never taken at face value.
   4. An independent red-team review must clear high-stakes builds before they go live.
   5. Prefer structured, prepared data. Do not rely on the AI to invent data models on the fly, as it has proven unreliable.

If the present SOP file in the Project differs from v0.7, read it and run the checklist as the live SOP
defines it, noting any item that changed.

## Output

One of two forms:

- **Pass.** State that the artifact clears the v0.7 pre-flight, list the six items as met, and note that
  the check ran against v0.7 (to be reconciled with the final SOP). A pass here is a pre-flight clearance,
  not production promotion, which remains Nate's call.
- **Not ready.** A specific list of exactly what is missing, item by item, with what would close each gap.
  Do not pad the list and do not bury the misses. The user should be able to fix each one and re-run.

## What this skill does not do

- It does not promote anything to production or imply it can. Only Nate does that.
- It does not invent the SOP's content beyond v0.7. When the final SOP is unknown, it says so.
- It does not pass an artifact to spare feelings. A clear miss is more useful than a soft pass.

## Relationship to the other Russell skills

- For loading state at the start of a session, use `russell-russai-init`.
- For persisting what a session established, use `russell-knowledge-base`.
- This skill is the gate before "done." It runs late in a session, on the artifact, right before sign-off
  or hand-off to Nate.
