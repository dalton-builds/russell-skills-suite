# Russell Skills Suite

A packaged snapshot of the custom Claude Skills suite built for Russell Construction, structured as an installable [Claude Code](https://code.claude.com) plugin. **45 skills total**: **37 curated** across **8 clusters** (each ships `SKILL.md` + `ABOUT.md` + `metadata.yaml`), plus **8 general document / productivity skills**.

- **Plugin name:** `russell-skills-suite`
- **Suite snapshot:** 2026-07-23
- **Author:** [@dalton-builds](https://github.com/dalton-builds)

> ⚠️ **Internal material.** Several skills contain Russell-internal content (brand assets/logos, the internal-comms strategy, and the AI Prompt Library database). See [`NOTICE.md`](./NOTICE.md) — treat as an internal repository unless every file has been cleared for public release.

---

## Install (Claude Code)

Add this repo as a marketplace and install the plugin:

```
/plugin marketplace add dalton-builds/russell-skills-suite
/plugin install russell-skills-suite@russell-skills-suite
/reload-plugins
```

Skills auto-discover from `skills/<name>/SKILL.md` — Claude applies the relevant one based on what you ask.

### Manual install / Claude.ai

- **Claude Code:** copy a skill folder into `~/.claude/skills/<skill-name>/`.
- **Claude.ai:** zip an individual skill folder (the one containing `SKILL.md`) and upload it where custom skills are enabled for your account or organization. Each folder is self-contained and independently re-uploadable.

---

## What's inside

### The curated suite — 37 skills across 8 clusters

| Cluster | Skills | What it covers |
|---|---|---|
| **Chat-to-KB Pipeline** | 3 | A three-stage pipeline that turns exported Claude chats into a reviewable knowledge base. |
| **Living Knowledge & Context** | 3 | Reconstruct and preserve project knowledge over time, durable inside a Claude Project. |
| **RussAI Governance** | 3 | The guardrail layer: session state, SOP pre-flight, and independent red-team review. |
| **Communications & Brand** | 4 | The single source of Russell's voice and visual identity, plus the writing skills that consume it. |
| **Engineering & Meta-Tooling** | 4 | Recommend run settings, author other skills, stand up MCP servers, document what gets built. |
| **Output & Document Generation** | 7 | Branded generation across Word, PowerPoint, Excel, PDF, print graphics, templates, co-authoring. |
| **Web & Immersive Frontend** | 6 | Design direction, immersive HTML, award-grade motion, React artifacts, status pages, Playwright testing. |
| **AEC Field Operations** | 7 | Field input → standard Russell artifacts: dailies, punch lists, RFIs, submittals, risk registers, PSR narratives, recaps. |

See [`CATALOG.md`](./CATALOG.md) for the full annotated index with per-skill summaries and maturity, and [`suite-metadata.yaml`](./suite-metadata.yaml) for the machine-readable manifest.

### General skills — 8

Bundled alongside the curated suite (not part of the 8-cluster taxonomy, and without the `ABOUT.md`/`metadata.yaml` packaging docs):

`docx` · `pdf` · `pptx` · `xlsx` · `skill-creator` · `schedule` · `setup-cowork` · `consolidate-memory`

The curated suite ships brand- and governance-wrapped equivalents for several of these — [`russell-docx`](./skills/russell-docx/), [`russell-pdf`](./skills/russell-pdf/), [`russell-pptx`](./skills/russell-pptx/), [`russell-xlsx`](./skills/russell-xlsx/), and [`russell-skill-creator`](./skills/russell-skill-creator/) — which apply Russell brand and data-governance conventions on top. The raw versions are retained here for general use.

---

## Repository layout

```
russell-skills-suite/
├── .claude-plugin/
│   ├── plugin.json        # plugin manifest (installable via Claude Code)
│   └── marketplace.json   # marketplace entry for one-command install
├── CATALOG.md             # every curated skill, grouped by cluster
├── CONTRIBUTING.md        # build discipline for authoring / maintaining skills
├── NOTICE.md              # attribution + privacy/IP note
├── suite-metadata.yaml    # machine-readable manifest of the curated suite
├── README.md              # this file
└── skills/
    └── <skill-name>/
        ├── SKILL.md       # the skill itself (authoritative)
        ├── ABOUT.md       # context, dev cycle, outcomes  (curated skills only)
        ├── metadata.yaml  # machine-readable metadata      (curated skills only)
        └── …              # references/, scripts/, templates/, data/, logos/, etc.
```

## How this suite is governed

Three governance layers, inherited from Russell's build discipline:

- **Brand layering.** Any skill producing user-facing documents, decks, or web content applies [`russell-brand-guidelines`](./skills/russell-brand-guidelines/) *by reference* — it is never forked.
- **RussAI non-negotiables.** Any skill touching data, automation, or a production path carries the five RussAI non-negotiables and Nate-only production migration, and routes finished artifacts through [`russell-russai-sop-preflight`](./skills/russell-russai-sop-preflight/) and, when warranted, [`russell-red-team-reviewer`](./skills/russell-red-team-reviewer/).
- **Redaction.** The chat-to-KB pipeline centralizes redaction/PII rules so sensitive data is screened before any content reaches a published knowledge base.

## Maintaining the suite

See [`CONTRIBUTING.md`](./CONTRIBUTING.md). In short: review current state first, get approval before building, check the cluster taxonomy for overlap, consolidate rather than fork shared logic, keep no secrets in any file, and re-package one-skill-per-folder. When you change a `SKILL.md`, update its `ABOUT.md` and `metadata.yaml` alongside it.

## License & attribution

The `russell-*` skills are original work by [@dalton-builds](https://github.com/dalton-builds) for Russell Construction and are internal Russell material. Some skills are adapted from, or wrap, Anthropic's own skills — `russell-skill-creator` and `russell-frontend-design` are adapted from Anthropic's Apache-2.0 skills (retain that license and attribution when redistributing), and `russell-docx` / `russell-pptx` / `russell-xlsx` / `russell-pdf` wrap the public `docx` / `pptx` / `xlsx` / `pdf` skills. See [`NOTICE.md`](./NOTICE.md). No blanket license is asserted over the bundle; treat third-party skills under their respective terms.
