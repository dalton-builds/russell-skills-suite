# Catalog — Russell Claude Skills

37 skills across 8 clusters. Snapshot 2026-07-23. Each row links to the skill
folder; open its `ABOUT.md` for context, dev cycle, and outcomes, or `SKILL.md` for the instructions.

## Chat-to-KB Pipeline

A three-stage pipeline that turns exported Claude chats into a reviewable knowledge base. Each stage hands a source-traced artifact to the next; redaction/PII handling is centralized rather than forked.

| Skill | Summary | Maturity |
|---|---|---|
| [`category-taxonomy-packaging`](./skills/category-taxonomy-packaging/) | Stage 2 of the chat-to-KB pipeline: turns one selected chat category into a deduplicated, source-traced problem package. | Pipeline-grade |
| [`chat-context-mapping`](./skills/chat-context-mapping/) | Stage 1 of the chat-to-KB pipeline: the intake and triage pass that everything downstream depends on. | Pipeline-grade |
| [`kb-article-synthesis`](./skills/kb-article-synthesis/) | Stage 3 of the chat-to-KB pipeline: converts problem packages into reviewable articles and assembles the full knowledge base. | Pipeline-grade |

## Living Knowledge & Context

Skills that reconstruct and preserve project knowledge over time — pulling prior conversational work forward and keeping it durable inside a Claude Project.

| Skill | Summary | Maturity |
|---|---|---|
| [`russell-context-retrieval`](./skills/russell-context-retrieval/) | The reconstruction engine of the suite: rebuilds prior Claude work on a topic and synthesizes it into a usable deliverable. Several other skills call it rather than re-deriving... | Single-file instruction skill |
| [`russell-knowledge-base`](./skills/russell-knowledge-base/) | The durable, long-lived counterpart to the chat-to-KB pipeline: a growing file hierarchy inside a Claude Project that retains institutional knowledge across many sessions. | Documented |
| [`russell-project-brief`](./skills/russell-project-brief/) | Produces a deep single-project leadership status document — distinct from a multi-topic meeting brief. | Single-file instruction skill |

## RussAI Governance

The guardrail layer for the RussAI / SME Agent program: session state, SOP pre-flight, and independent red-team review. These enforce the five non-negotiables and Nate-only production migration.

| Skill | Summary | Maturity |
|---|---|---|
| [`russell-red-team-reviewer`](./skills/russell-red-team-reviewer/) | Implements non-negotiable #4: an independent adversarial reviewer that sees only the design doc and the build — never the builder's rationale or a 'tested green' assurance. | Single-file instruction skill |
| [`russell-russai-init`](./skills/russell-russai-init/) | The session-opener for RussAI work: loads real state from the scope document instead of trusting memory. | Single-file instruction skill |
| [`russell-russai-sop-preflight`](./skills/russell-russai-sop-preflight/) | The gate that runs before any RussAI artifact is marked done or handed to Nate. | Single-file instruction skill |

## Communications & Brand

The single source of Russell's voice and visual identity, plus the writing skills that consume it. Brand truth lives in one skill; the others reference it rather than copying it.

| Skill | Summary | Maturity |
|---|---|---|
| [`russell-brand-guidelines`](./skills/russell-brand-guidelines/) | The single source of Russell's visual identity. Every document, deck, sheet, PDF, and web skill references this rather than restating brand rules — the anchor of the whole outpu... | Asset-backed single-file skill |
| [`russell-internal-comms`](./skills/russell-internal-comms/) | The internal voice: all-staff and cross-office communications grounded in Russell's 2026 Internal Communications Strategy and six core values. | Single-file instruction skill |
| [`russell-linkedin-writer`](./skills/russell-linkedin-writer/) | The external voice: LinkedIn posts in Russell Co.'s brand voice across every post type. | Evaluated single-file skill |
| [`russell-prompt-library`](./skills/russell-prompt-library/) | A self-contained retrieval skill over Russell's AI Prompt Library — find, recommend, adapt, and safely use prompts by role, category, tool, and output type. | Pipeline-grade |

## Engineering & Meta-Tooling

Skills that build and operate the stack itself — recommending run settings, authoring other skills, standing up MCP servers, and documenting what gets built.

| Skill | Summary | Maturity |
|---|---|---|
| [`prompt-settings-advisor`](./skills/prompt-settings-advisor/) | A meta helper that recommends how to run a prompt before running it — model, effort, and thinking — with an approval checkpoint. | Single-file instruction skill |
| [`russell-it-documentation`](./skills/russell-it-documentation/) | Documents the things the stack builds — architecture docs, runbooks, data-flow descriptions, and handoff docs for the RussAI stack, n8n, and Copilot Studio. | Single-file instruction skill |
| [`russell-mcp-builder`](./skills/russell-mcp-builder/) | Stands up MCP servers that expose governed Russell systems to the RussAI agent stack. Because an MCP server is a production data path, it carries the full non-negotiables. | Single-file instruction skill |
| [`russell-skill-creator`](./skills/russell-skill-creator/) | The meta-skill that authors and packages every other skill in this repo. This package is itself an instance of its packaging step. | Single-file instruction skill |

## Output & Document Generation

Branded document and asset generation across Word, PowerPoint, Excel, PDF, print graphics, templates, and long-form co-authoring. All apply brand guidelines automatically.

| Skill | Summary | Maturity |
|---|---|---|
| [`russell-canvas-design`](./skills/russell-canvas-design/) | Designed visual assets — infographics, one-pagers, cover art, handouts — as print-ready PNG/PDF with pixel-level control. | Single-file instruction skill |
| [`russell-doc-coauthoring`](./skills/russell-doc-coauthoring/) | Multi-turn co-authoring of substantial documents through gather -> refine -> reader-test, especially for cross-office standardization. | Single-file instruction skill |
| [`russell-docx`](./skills/russell-docx/) | Branded Word generation — memos, proposals, bids, SOWs, agendas, SOPs — with JVR Blue headings, Aptos type, and logos applied automatically. | Single-file instruction skill |
| [`russell-pdf`](./skills/russell-pdf/) | PDF work in a construction context — extracting from estimates/policies/plans, filling forms, merging/splitting, OCR, and branded PDF output. | Single-file instruction skill |
| [`russell-pptx`](./skills/russell-pptx/) | Branded slide generation for training, tool talks, leadership reviews, and workshops. | Single-file instruction skill |
| [`russell-template-builder`](./skills/russell-template-builder/) | Turns a source document plus a short instruction into a reusable, branded, copy-and-paste template others can fill. | Single-file instruction skill |
| [`russell-xlsx`](./skills/russell-xlsx/) | Spreadsheet work for finance and operations — PSR/budget comparisons, AR aging, cash-flow, dashboards, trackers, and messy-data cleanup — under data governance. | Single-file instruction skill |

## Web & Immersive Frontend

The frontend stack — design direction, immersive static HTML, award-grade motion, interactive React artifacts, single-project HTML status pages, and Playwright testing.

| Skill | Summary | Maturity |
|---|---|---|
| [`minimal-immersive-html-builder`](./skills/minimal-immersive-html-builder/) | Turns notes and structured content into polished standalone immersive HTML — 3D card organization, scroll reveals, pointer tilt, editorial spacing — with accessibility and perfo... | Builder skill |
| [`relief-engine`](./skills/relief-engine/) | The high-end web engine: award-grade experiences via the RELIEF design stack — carved depth, compositor-native motion, one earned apex moment, and a machine-checked quality gate. | Builder skill |
| [`russell-frontend-design`](./skills/russell-frontend-design/) | Aesthetic direction for Russell web UI and internal tools — distinctive and intentional, but unmistakably Russell. | Single-file instruction skill |
| [`russell-project-status-html`](./skills/russell-project-status-html/) | Dalton's preferred single-project status format: a branded, immersive standalone HTML artifact instead of a Word doc, PDF, or slide. | Single-file instruction skill |
| [`russell-web-artifacts`](./skills/russell-web-artifacts/) | Complex, multi-component interactive React artifacts — dashboards, calculators, trackers, and tool front ends — beyond a single static page. | Single-file instruction skill |
| [`russell-webapp-testing`](./skills/russell-webapp-testing/) | Playwright testing for Russell web apps and internal tools before they reach staff — the proof step behind the validation and red-team gates. | Single-file instruction skill |

## AEC Field Operations

Construction-domain skills that turn field input (Plaud recordings, walkthroughs, specs, PSRs) into the standard Russell artifacts: dailies, punch lists, RFIs, submittals, risk registers, PSR narratives, and meeting recaps.

| Skill | Summary | Maturity |
|---|---|---|
| [`russell-aec-risk-register`](./skills/russell-aec-risk-register/) | Captures project risks into a scored, owner-assigned register for leadership and board-prep packages. | Single-file instruction skill |
| [`russell-daily-report`](./skills/russell-daily-report/) | Turns raw field input into the standard Russell daily construction report. | Single-file instruction skill |
| [`russell-meeting-recap`](./skills/russell-meeting-recap/) | Processes transcripts and jobsite recordings into the Russell recap format. | Single-file instruction skill |
| [`russell-psr-analyzer`](./skills/russell-psr-analyzer/) | The PX-prep workflow: compares PSR/budget snapshots to find movement, misses, and double-counting, and drafts the narrative. Governance-high because it touches financial figures. | Single-file instruction skill |
| [`russell-punch-list`](./skills/russell-punch-list/) | Organizes walkthrough and inspection input into tracked deficiency items. | Single-file instruction skill |
| [`russell-rfi-writer`](./skills/russell-rfi-writer/) | Drafts answerable RFIs from field conflicts and maintains the RFI log. | Single-file instruction skill |
| [`russell-submittal-manager`](./skills/russell-submittal-manager/) | Mines specifications for submittal requirements and tracks items through review cycles. | Single-file instruction skill |
