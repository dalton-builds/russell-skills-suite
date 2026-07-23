# NOTICE

## Attribution

Some skills in this suite are adapted from, or wrap, Anthropic's own skills:

- **Adapted from Anthropic's Apache-2.0 skills:** `russell-skill-creator` (from `skill-creator`) and
  `russell-frontend-design` (from `frontend-design`). Their `SKILL.md` files retain the original
  attribution.
- **Wrap Anthropic's public document skills:** `russell-docx`, `russell-pptx`, `russell-xlsx`, and
  `russell-pdf` layer Russell brand and governance conventions over the public `docx` / `pptx` /
  `xlsx` / `pdf` skills.

Where a skill is adapted from Apache-2.0 material, retain that license and attribution when
redistributing.

## Internal content — review before public release

This repository is a snapshot of internal Russell Construction tooling. Several files are
Russell-internal and should be reviewed before any public distribution:

- **Brand assets:** `skills/russell-brand-guidelines/logos/` contains Russell logo PNGs; the brand
  guidelines encode Russell's palette, typography, and tone.
- **Prompt library data:** `skills/russell-prompt-library/` contains the normalized AI Prompt Library
  database (254 prompt records), its source HTML, and a build report.
- **Process & strategy references:** internal-comms strategy, SOP references, KB pipeline schemas,
  and office/role names appear across the communications, governance, and field-ops skills.

**Recommendation:** host this as a **private repository** unless each included file has been cleared
for public release. `russell-brand-guidelines` is also mirrored to the organization-level skill
folder; both copies were identical at snapshot time, and only the `skills/` copy is packaged here.

## Provenance of the packaging docs

The per-skill `ABOUT.md` files contain authored **Development cycle** and **Outcomes** sections only
where the history is genuinely known — the chat-to-KB pipeline, the `russell-project-status-html`
orchestration hand-off, and the `russell-prompt-library` build report. Every other skill carries a
clearly-labelled maintainer template in those sections rather than fabricated history.
