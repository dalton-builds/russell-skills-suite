# Russell Prompt Library Claude Skill v1

This package contains a self-contained Claude Skill for finding, recommending, adapting, and safely using prompts from Russell's AI Prompt Library.

## What is included

- `SKILL.md` — Claude Skill instructions and workflow.
- `data/prompts.normalized.json` — normalized prompt database with 254 prompt records.
- `data/prompts.normalized.jsonl` — JSONL version for retrieval-friendly workflows.
- `data/prompt_manifest.json` — library counts, common categories, and launch metadata.
- `data/prompt_relationships.json` — heuristic related-prompt links for synthesis suggestions.
- `scripts/search_prompts.py` — deterministic prompt search/ranking tool.
- `scripts/suggest_synthesis.py` — secondary synthesis source recommender.
- `scripts/validate_prompt_data.py` — data validation check.
- `references/` — routing, synthesis, personalization, guardrail, and quality documents.
- `evals/` — starter retrieval, synthesis, and safety test cases.
- `source/AI_Prompt_Library.html` — original source HTML file.

## Installation

### Claude.ai custom skill

Upload the ZIP file as a custom skill where custom skills are enabled for your account or organization.

### Claude Code

Unzip this folder into either:

```text
.claude/skills/russell-prompt-library
```

or your user-level Claude skills directory, then invoke:

```text
/russell-prompt-library
```

## Basic usage

```text
/russell-prompt-library
```

or:

```text
Use the Russell Prompt Library skill to find a prompt for a weekly construction progress report.
```

## Test search script

From the skill root:

```bash
python scripts/search_prompts.py --query "weekly construction progress report" --category "AEC-Specific" --role "Project Mgr" --top-k 5
```

## Validate data

```bash
python scripts/validate_prompt_data.py
```

## Design notes

- Existing prompt recommendations come first.
- Synthesized prompts are secondary only and must cite source prompt IDs.
- The package is intentionally serverless for v1.
- Tool-specific assumptions are flagged because many prompts require connected apps, files, web research, or Microsoft 365 context.
- V2 can replace the local search script with MCP, a vector index, or an external prompt-recommendation API.

## Known normalization caveat

The original HTML stores tool-specific prompts in the same `category` field as business categories. V1 normalizes this into:

- `domain_category`
- `platform_category`
- `recommended_tools`

Non-tool categories are marked as `Claude CoWork` compatible because the source HTML inferred Claude CoWork by excluding `Claude Chat`, `ChatGPT`, and `MS Copilot` records.
