---
name: russell-skill-creator
description: >-
  Create, improve, and package custom Claude skills for Russell Construction following Dalton's
  established build discipline. Use this skill whenever a new Russell skill is being designed,
  an existing SKILL.md is being expanded or optimized, or a finished skill needs packaging for
  the Skills UI. Triggers on "build a skill", "create a skill for", "improve this skill",
  "optimize the description", or "package this for upload". Enforces the approval checkpoint
  before building, the six-cluster taxonomy, non-duplication against the existing stack,
  brand/governance layering, and ZIP-for-Skills-UI packaging. Do NOT use for running an existing
  skill — only for authoring and maintaining them.
---

# Russell Skill Creator

Author and maintain Russell's custom skill stack with the discipline Dalton already uses. This
wraps the general skill-authoring mechanics with Russell-specific conventions.

## Build discipline (required)

1. **Review current state first.** Before expanding an existing skill, read its current SKILL.md
   and any reference files. The SKILL.md files are the authoritative record — do not reason about
   a skill's contents from memory.
2. **Approval checkpoint before building.** Propose the skill (name, description, scope, what gap
   it closes, where it sits in the taxonomy) and get explicit approval before writing the full
   implementation. Skill creation is a guardrailed workflow.
3. **Non-duplication.** Check the new skill against the existing stack and flag overlap rather
   than duplicating logic. Known clusters:
   - Chat-to-KB: `chat-context-mapping`, `category-taxonomy-packaging`, `kb-article-synthesis`
   - Living knowledge/context: `russell-knowledge-base`, `russell-context-retrieval`,
     `russell-project-brief`
   - RussAI governance: `russell-russai-init`, `russell-russai-sop-preflight`
   - Communications/brand: `russell-brand-guidelines`, `russell-linkedin-writer`,
     `russell-prompt-library`, `russell-internal-comms`
   - Engineering meta-tooling: `prompt-settings-advisor`, `russell-skill-creator`
   - Output/presentation: `russell-docx`, `russell-pptx`, `russell-xlsx`, `russell-pdf`,
     `russell-template-builder`, and the frontend/design skills
4. **Consolidate, don't fork.** Centralize shared logic (e.g. redaction, KB concepts). If two
   skills need the same rule, point both at one source rather than copying it.

## Writing a good SKILL.md

- **Frontmatter description is a trigger, not a summary.** Pack it with the real phrases a Russell
  user would type, the tools they name (Procore, PSR, SharePoint, Copilot Studio, n8n), and the
  office and role names — so the skill actually fires. Include a "Do NOT use for" clause.
- Put the critical path first (progressive disclosure). Keep the body under ~5k tokens; push depth
  into reference files.
- No secrets, keys, or tokens in the file.

## Brand & governance layering

- Any skill that produces user-facing documents, decks, or web content must apply
  `russell-brand-guidelines` (reference it; do not fork it).
- Any skill that touches data, automation, or production paths must carry the five RussAI
  non-negotiables and Nate-only production migration, and route finished artifacts through
  `russell-russai-sop-preflight`.

## Packaging (Dalton's workflow)

Finalize the skill folder, then package it as a ZIP for re-upload through the Skills UI. One skill
per folder, `SKILL.md` at its root, reference/script files alongside.

---
*Adapted for Russell Construction from Anthropic's `skill-creator` skill (Apache 2.0).*
