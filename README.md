# Russell Skills Suite

A packaged [Claude Code](https://code.claude.com) plugin bundling **44 skills** — 30 purpose-built for **Russell Construction** workflows and 14 general document / productivity skills. Install it once and Claude gains construction-domain expertise: daily reports, RFIs, submittals, punch lists, risk registers, PSR analysis, brand-consistent documents, internal and external comms, and RussAI build governance.

- **Plugin name:** `russell-skills-suite`
- **Skills:** 44 (`skills/<name>/SKILL.md`, auto-discovered)
- **Author:** [@dalton-builds](https://github.com/dalton-builds)

---

## Install

In an interactive Claude Code session, add this repo as a marketplace and install the plugin:

```
/plugin marketplace add dalton-builds/russell-skills-suite
/plugin install russell-skills-suite@russell-skills-suite
```

Then reload so the skills are picked up:

```
/reload-plugins
```

Once installed, Claude automatically discovers and applies the relevant skill based on what you ask — no manual invocation required. You can also ask for one explicitly by name (e.g. *"use the russell-daily-report skill"*).

### Manual install (without the marketplace)

Clone the repo and copy any skill folder into your skills directory:

```bash
git clone https://github.com/dalton-builds/russell-skills-suite.git
# then copy one or more skills into ~/.claude/skills/
cp -r russell-skills-suite/skills/russell-daily-report ~/.claude/skills/
```

---

## What's inside

### Russell Construction skills (30)

| Skill | What it does |
|---|---|
| `russell-aec-risk-register` | Build and maintain scored project risk registers and risk matrices from meetings, field observations, and reviews. |
| `russell-brand-guidelines` | Apply Russell's official colors, typography, and formatting standards to any document, memo, deck, or report. |
| `russell-canvas-design` | Design print-ready visual artwork — infographics, one-pagers, cover art, handouts — as PNG/PDF, on-brand. |
| `russell-context-retrieval` | Reconstruct prior Claude work on a topic into a brief, status summary, catch-up, or handoff. |
| `russell-daily-report` | Generate daily construction reports from field input — Plaud recordings, walkthrough notes, voice memos, photos. |
| `russell-doc-coauthoring` | Co-author substantial documents (SOPs, playbooks, procedures) via a gather → refine → reader-test workflow. |
| `russell-docx` | Create, edit, and analyze Word documents that carry Russell's brand identity automatically. |
| `russell-frontend-design` | Give Russell web UIs and internal tools a distinctive, on-brand visual design. |
| `russell-internal-comms` | Write internal comms — status reports, newsletters, FAQs, all-staff announcements, "One Russell" cross-office messages. |
| `russell-it-documentation` | Document pipelines, agents, skills, integrations, and IT systems — architecture docs, runbooks, handoff docs. |
| `russell-knowledge-base` | Build and maintain a durable, structured knowledge base inside a Claude Project over time. |
| `russell-linkedin-writer` | Write LinkedIn posts in Russell Co.'s brand voice. |
| `russell-mcp-builder` | Design and build high-quality MCP servers connecting Russell's systems and data to Claude. |
| `russell-meeting-recap` | Turn meeting transcripts and jobsite recordings into structured recaps with action items. |
| `russell-pdf` | Read, extract, create, fill, merge, split, and process PDF files in a Russell context. |
| `russell-pptx` | Create, edit, and analyze on-brand PowerPoint decks for training, tool talks, and leadership reviews. |
| `russell-project-brief` | Produce or update a living, leadership-ready project brief for a single project or initiative. |
| `russell-prompt-library` | Find, recommend, adapt, and safely use prompts from Russell's AI Prompt Library. |
| `russell-psr-analyzer` | Compare PSR snapshots and budget exports to surface movement, misses, and double-counting; draft the narrative. |
| `russell-punch-list` | Organize punch lists from walkthrough notes, Plaud recordings, photos, or inspection fragments. |
| `russell-red-team-reviewer` | Run an independent adversarial red-team review of a RussAI build before it goes live. |
| `russell-rfi-writer` | Draft RFIs from field notes, photos, or described conflicts, and maintain the RFI log. |
| `russell-russai-init` | Initialize a RussAI working session by loading state from the scope document. |
| `russell-russai-sop-preflight` | Validate a RussAI draft artifact against the SOP before it's considered done. |
| `russell-skill-creator` | Create, improve, and package custom Claude skills following Russell's build discipline. |
| `russell-submittal-manager` | Build and maintain submittal logs and review-status tracking from specifications. |
| `russell-template-builder` | Turn a source document plus an instruction into a reusable, branded, fill-in-the-blanks template. |
| `russell-web-artifacts` | Build complex interactive web artifacts (React, Tailwind, shadcn/ui) — dashboards, calculators, tools. |
| `russell-webapp-testing` | Test Russell web apps and internal tools with Playwright — UI verification, regression, debugging. |
| `russell-xlsx` | Create, edit, analyze, and clean spreadsheets — PSR comparisons, budget vs. actual, AR aging, trackers. |

### General document & productivity skills (14)

| Skill | What it does |
|---|---|
| `category-taxonomy-packaging` | Analyze a chat category, build a taxonomy, and package source-traced resolutions for KB creation. |
| `chat-context-mapping` | Inventory exported chats and map categories, relationships, purpose, and sensitive-data risk. |
| `consolidate-memory` | Reflective pass over memory files — merge duplicates, fix stale facts, prune the index. |
| `docx` | Create, read, edit, and manipulate Word documents (`.docx` / `.dotx`). |
| `kb-article-synthesis` | Convert source-traced problem packages into reviewable Markdown KB articles and a full knowledge base. |
| `minimal-immersive-html-builder` | Turn notes or structured content into a polished standalone HTML document with immersive card layouts. |
| `pdf` | Read, extract, merge, split, fill, and OCR PDF files. |
| `pptx` | Create, read, edit, and analyze PowerPoint presentations (`.pptx` / `.potx`). |
| `prompt-settings-advisor` | Recommend Claude model, effort, and thinking settings for a prompt, then run it on approval. |
| `relief-engine` | Build award-grade, immersive web experiences using the RELIEF design stack with a quality gate. |
| `schedule` | Create or update scheduled tasks that run automatically on a cron schedule. |
| `setup-cowork` | Guided Cowork setup — install role-matched plugins, connect tools, try a skill. |
| `skill-creator` | Create new skills, and modify, improve, and measure existing skills. |
| `xlsx` | Create, read, edit, and analyze spreadsheets (`.xlsx`, `.csv`, and related formats). |

---

## Repository layout

```
russell-skills-suite/
├── .claude-plugin/
│   ├── plugin.json        # plugin manifest
│   └── marketplace.json   # marketplace entry (enables one-command install)
├── skills/
│   ├── russell-daily-report/
│   │   └── SKILL.md
│   └── … (44 skills total)
├── .gitignore
├── .gitattributes
└── README.md
```

Each skill is a self-contained folder with a `SKILL.md` (YAML frontmatter + instructions) and any supporting `references/`, `scripts/`, `assets/`, or `data/` files it needs.

## Updating

Edit a skill under `skills/`, commit, and push. Consumers re-run `/plugin marketplace update russell-skills-suite` (or reinstall) to pull the latest. Bump `version` in both `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` on meaningful changes.

## License & attribution

The `russell-*` skills are original work by [@dalton-builds](https://github.com/dalton-builds) for Russell Construction and are internal Russell material. Several of the general skills (notably `docx`, `pdf`, `pptx`, `xlsx`, `skill-creator`, `schedule`, `setup-cowork`) are adapted from Anthropic's example/managed skills and remain subject to their original authorship and licensing terms. No blanket license is asserted over the bundle; treat third-party skills under their respective terms.
