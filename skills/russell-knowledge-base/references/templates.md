# Knowledge Base Templates

Per-type entry templates and formatting for the index and changelog. Read this when creating or updating
entries so the KB stays consistent. All entries are markdown files with mandatory YAML frontmatter.

## Type prefixes and numbering

| Type | Prefix | Folder |
|---|---|---|
| Decision record | `DEC-` | `decisions/` |
| Architecture | `ARC-` | `architecture/` |
| How-to / runbook | `HOW-` | `how-to/` |
| Reference fact | `REF-` | `reference/` |
| Open question | `OPN-` | `open-questions/` |

Numbers are zero-padded to three digits, assigned sequentially within a type (`DEC-001`, `DEC-002`).
Never reuse a number, even after superseding — the id is permanent.

---

## Decision record template (`decisions/DEC-xxx.md`)

```markdown
---
id: DEC-007
title: <short decision statement>
type: decision
status: active
source_conversations:
  - "<chat title> (<YYYY-MM-DD>)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
---

## Decision
<What was decided, in one or two sentences. [stated]>

## Context
<The situation that forced the choice. Why a decision was needed.>

## Alternatives considered
- **<option>** — <why rejected>
- **<option>** — <why rejected>

## Rationale
<Why this choice won. This is the load-bearing section.>

## Consequences
<What this enables or constrains downstream. Composability notes if relevant.>

## History
- <YYYY-MM-DD>: created from <source>.
```

---

## Architecture template (`architecture/ARC-xxx.md`)

```markdown
---
id: ARC-003
title: <system or component name>
type: architecture
status: active
source_conversations:
  - "<chat title> (<YYYY-MM-DD>)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
---

## Overview
<What this system does and where it sits in the larger stack.>

## Components
| Component | Technology | Role |
|---|---|---|
| <name> | <tech> | <role> |

## Data flow
<How information moves through the system. Numbered steps or a described flow.>

## Key constraints / decisions
<Linked decision ids (DEC-xxx) and any hard constraints. [stated] vs [inferred] as needed.>

## Integration points
<How other systems plug in. Composability notes.>
```

---

## How-to / runbook template (`how-to/HOW-xxx.md`)

```markdown
---
id: HOW-005
title: <task this procedure accomplishes>
type: how-to
status: active
source_conversations:
  - "<chat title> (<YYYY-MM-DD>)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
---

## Purpose
<What this procedure does and when to run it.>

## Prerequisites
<Access, tools, or state required before starting.>

## Steps
1. <step>
2. <step>

## Verification
<How to confirm it worked.>

## Notes / gotchas
<Known failure modes and fixes, drawn only from real experience captured in chats.>
```

---

## Reference fact template (`reference/REF-xxx.md`)

```markdown
---
id: REF-011
title: <what this reference covers>
type: reference
status: active
source_conversations:
  - "<chat title> (<YYYY-MM-DD>)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
---

## Reference
<The stable facts: configs, IDs, file paths, specifications, indexes. Tables welcome.>

## Source of truth
<Where the authoritative version lives, if this is a mirror — e.g. an admin console, a repo path.>
```

---

## Open question template (`open-questions/OPN-xxx.md`)

```markdown
---
id: OPN-004
title: <the unresolved question>
type: open-question
status: active
source_conversations:
  - "<chat title> (<YYYY-MM-DD>)"
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
supersedes: null
---

## Question
<What is unresolved, stated plainly.>

## Why it matters
<What's blocked or at risk until this is answered.>

## Current thinking
<Any partial progress. Clearly mark [inferred] vs [stated].>

## Resolution
<Filled in when answered: the decision, and a pointer to the DEC-xxx that captures it. Then set
status: resolved.>
```

---

## INDEX.md format

```markdown
# Knowledge Base Index

Structure: decisions (DEC), architecture (ARC), how-to (HOW), reference (REF), open-questions (OPN).
Every entry cites its source conversation. Superseded entries are kept for the audit trail.

## Decisions
| id | title | status | updated |
|---|---|---|---|
| DEC-001 | Copilot Studio as AskRuss platform | active | 2026-06-29 |
| DEC-002 | Binary confidence gate for AskIT | active | 2026-06-29 |

## Architecture
| id | title | status | updated |
|---|---|---|---|
| ARC-001 | AskRuss agent topology | active | 2026-06-29 |

## How-to
| id | title | status | updated |
|---|---|---|---|

## Reference
| id | title | status | updated |
|---|---|---|---|
| REF-001 | AskRuss 35-doc SharePoint index | active | 2026-06-29 |

## Open questions
| id | title | status | updated |
|---|---|---|---|
| OPN-001 | AskRuss leadership approval pathway | active | 2026-06-29 |
```

---

## CHANGELOG.md format

Append-only. Newest at the top.

```markdown
# Knowledge Base Changelog

## 2026-06-29
Source: "AI DevOps meeting prep" session
- Created DEC-001 (Copilot Studio as AskRuss platform)
- Created ARC-001 (AskRuss agent topology)
- Created OPN-001 (AskRuss leadership approval pathway)
- Updated INDEX.md, glossary.md (added: SPN, RAG, CDP)

## 2026-06-18
Source: "AskIT Agent" session
- Created DEC-002 (binary confidence gate for AskIT)
- Created REF-002 (Phase 1 KB article list)
```
