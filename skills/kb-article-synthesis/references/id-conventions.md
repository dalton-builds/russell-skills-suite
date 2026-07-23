# ID Conventions

Use stable, human-readable IDs so artifacts can be compared across runs.

## Prefixes

- Chats: `CHAT-000001`
- Categories: `CAT-000001`
- Problems: `PROB-000001`
- KB articles: `KB-000001`
- Taxonomy nodes: `TAX-000001`
- Redaction findings: `RED-000001`

## Generation rules

1. Sort source paths lexicographically before assigning sequential chat IDs.
2. For combined export files, preserve the order of conversations within the file after sorting the parent source path.
3. Keep existing IDs from prior artifacts when rerunning, unless the user requests a fresh run.
4. Never reuse an ID for a different source item.
5. When a new item is inserted between old items, append the next available ID rather than renumbering old records.
6. When merging duplicate problems, keep the lowest existing `problem_id` as canonical and list merged IDs in the deduplication report.
7. When splitting a chat into multiple problems, preserve the chat ID and assign separate problem IDs.

## Slugs and anchors

For Markdown anchors:

- Lowercase text.
- Replace spaces with hyphens.
- Remove punctuation except hyphens.
- Prefix KB article anchors with the article ID when possible, for example `kb-000013-vpn-fails-after-password-change`.

## File naming

Preferred generated artifact names:

- `chat-inventory.json`
- `chat-inventory.md`
- `category-map.md`
- `relationship-map.md`
- `taxonomy.md`
- `problem-packages.json`
- `problem-packages.md`
- `deduplication-report.md`
- `unresolved-items.md`
- `knowledge-base.md`
- `kb-review-report.md`
- `redaction-report.md`
