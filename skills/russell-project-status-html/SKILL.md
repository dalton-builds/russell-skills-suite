---
name: russell-project-status-html
description: >-
  Produce a single-project deep status update as a branded, immersive standalone HTML artifact —
  Dalton's preferred format instead of a Word doc, PDF, or slide. Use whenever the user asks to
  "give me an HTML status update", "make a project status page", "turn this into an HTML brief",
  "update the status page for [project]", "prep an HTML leadership snapshot", or wants a current
  single-project status synthesized into a polished scroll/card-based web artifact rather than a
  document. Works whether the input is fresh notes/data or requires pulling together prior Claude
  conversation history on the project (e.g. "catch this up and turn it into a status page" for
  AskRuss, AskIT, Ops Brief, IT Project Control Center, or any other tracked Russell project).
  Do NOT use for multi-project KPI rollups (use operations:status-report), recurring weekly/monthly
  cadence reports, or when the deliverable should be a Word doc, deck, or PDF (use
  russell-project-brief directly, or russell-docx/pptx/pdf).
---

# Russell Project Status HTML

Thin orchestration skill. It does not reimplement status synthesis or HTML design logic — it
calls the four skills below in sequence so a single trigger produces the finished artifact. Those
skills remain canonical; if any of them are updated, this skill inherits the update automatically.

## Sequence

1. **Gather context.**
   - If the user supplies fresh notes/data for the project, use them directly.
   - If the update requires reconstructing prior work ("catch up on X", "where do we stand on Y"),
     invoke the logic in `russell-context-retrieval` first: search past conversations, track
     provenance (what was decided vs. suggested vs. hypothetical), and assemble a synthesized
     project history.
   - Many updates need both — fresh input layered onto reconstructed history. Do this before
     moving to structure.

2. **Structure the status.**
   - Apply `russell-project-brief`'s structure: current state, recent developments, what's
     blocked/pending, next steps, owner/stakeholder context. This is a *single-project deep status*,
     not a multi-project rollup — keep scope to one project per artifact.
   - If refreshing an existing status page, treat it like refreshing an existing brief: preserve
     what's still true, update what's changed, don't re-derive from scratch.

3. **Build the HTML artifact.**
   - Apply `minimal-immersive-html-builder`'s patterns: spatial card grid, scroll reveals, pointer
     tilt, editorial spacing — turn the structured status content into a standalone HTML page
     rather than a plain document.
   - Apply `russell-frontend-design` for aesthetic direction so it doesn't read as a templated
     default — real typographic and layout decisions, not just brand colors dropped in.

4. **Brand layer (mandatory).**
   - Apply `russell-brand-guidelines` — JVR Blue / Aqua palette, Aptos typography, Russell visual
     identity — per the standing rule that any skill producing user-facing web content must apply
     brand guidelines rather than forking them.

5. **Deliver.**
   - Save the finished single-file HTML to `/mnt/user-data/outputs` and present it via
     `present_files`. No separate written summary is needed — the artifact is the deliverable.

## Notes for the calling model

- If a project has no prior Claude conversation history available to the current user (e.g. a
  teammate without access to the original author's chats), say so rather than fabricating history,
  and proceed with whatever fresh input is available.
- If the user asks for a non-HTML format mid-workflow, hand off to `russell-project-brief` or the
  relevant document skill rather than forcing HTML.
- Keep each status page to one project. If asked for several projects at once, produce separate
  artifacts rather than merging them into one page.
