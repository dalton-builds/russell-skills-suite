---
name: chat-context-mapping
description: Inventories exported chats, maps categories, relationships, purpose, direction, resolution state, and sensitive-data risk for chat-to-KB workflows.
---

# Chat Context Mapping

This skill organizes exported chat histories into a reliable inventory and category map for later taxonomy and KB work.

## Use when

Use this skill when the user asks to inventory, organize, classify, map, cluster, categorize, inspect, or understand exported chats, chat transcripts, Claude conversations, or project chat history.

## Inputs

Accept Markdown, plain text, JSON, JSONL, folder-per-chat exports, or combined export files. If the source location is unclear, ask for the chat export folder or uploaded files. If files are already present, proceed without asking.

## Workflow

1. Establish the workspace and source folder.
2. Normalize mixed chat exports when needed. Use `scripts/normalize_chat_exports.py` for deterministic conversion into per-chat Markdown files.
3. Create stable chat IDs using the rules in `references/id-conventions.md`.
4. Inspect each chat enough to capture context without over-reading:
   - purpose and summary
   - direction of the conversation
   - resolution state
   - project references
   - likely category candidates
   - related chats or continuations
   - whether multiple problems appear in one chat
   - sensitive-data risk
5. Apply `references/redaction-rules.md` before writing summaries, evidence snippets, or reports.
6. Build the inventory. Use `scripts/build_chat_inventory.py` when a heuristic first pass is useful, then improve the output with source-aware judgment.
7. Aggregate category candidates into category groups using `references/category-aggregation-rules.md`.
8. Map relationships using `references/relationship-mapping-guide.md`.
9. Write final artifacts using `references/output-templates.md`.
10. Validate the inventory with `scripts/validate_chat_inventory.py` and the checklist in `references/quality-gates.md`.

## Outputs

Produce these files unless the user requests a narrower output:

- `chat-inventory.json`
- `chat-inventory.md`
- `category-map.md`
- `relationship-map.md`
- `redaction-report.md` when redactions occur

## Classification labels

Use these direction labels: `exploratory`, `troubleshooting`, `implementation`, `planning`, `documentation`, `research`, `review`, `unknown`.

Use these resolution states: `resolved`, `partially_resolved`, `unresolved`, `informational`, `unknown`.

## Evidence policy

Use source references such as filenames, chat IDs, message indices, or line ranges. Paraphrase evidence instead of copying private chat text. Mark uncertainty clearly.

## Supporting files

- `references/context-assessment-schema.md`: fields and scoring guidance for each chat.
- `references/category-aggregation-rules.md`: how to group chats into categories.
- `references/relationship-mapping-guide.md`: relationship types and evidence rules.
- `references/output-templates.md`: Markdown output formats.
- `references/shared-schemas.md`: shared schemas used by all chat-to-KB skills.
- `references/id-conventions.md`: stable ID rules.
- `references/redaction-rules.md`: privacy and secret-handling rules.
- `references/quality-gates.md`: final validation checklist.
