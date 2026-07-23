# Data Dictionary

## Core fields

- `prompt_id`: Stable ID generated during normalization.
- `status`: Active/retired/draft marker. V1 uses active.
- `version`: Prompt record schema version.
- `original_index`: Position in the source HTML DATA array.
- `title`: User-facing prompt title, copied from source `use_case`.
- `original_category`: Source category from HTML.
- `domain_category`: Business domain category. Tool-only prompts use `Tool-Specific Guidance`.
- `platform_category`: Target tool/platform category: Claude CoWork, Claude Chat, ChatGPT, or MS Copilot.
- `recommended_tools`: Compatible tools inferred from source category.
- `roles`: Source roles list.
- `difficulty`: Beginner, Intermediate, or Advanced.
- `time_saved`: Source estimated time saved.
- `what_youll_get`: Source value/output description.
- `prompt_text`: Exact source prompt text.
- `output_types`: Heuristic output artifact tags.
- `input_requirements`: Extracted bracketed inputs and common required context.
- `capabilities_required`: Inferred tool/file/web/access needs.
- `risk_flags`: Inferred review/sensitivity domains.
- `freshness_required`: True when the prompt likely depends on current facts.
- `professional_review_required`: True when output should be reviewed by a qualified human before use.
- `review_notes`: Plain-language warnings.
- `tags`: Retrieval and routing tags.
- `search_text`: Lowercased combined text for search.

## Normalization note

The source HTML used one `category` field for both business categories and tool-specific guidance. V1 splits that into `domain_category` and `platform_category`.
