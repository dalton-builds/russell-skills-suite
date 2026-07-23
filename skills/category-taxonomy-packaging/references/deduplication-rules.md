# Deduplication Rules

Deduplicate problems carefully. A wrong merge damages the KB more than a cautious duplicate.

## Merge when evidence supports all of these

- Same core problem statement.
- Same or compatible environment.
- Same root cause or same final solution.
- No meaningful contradiction in symptoms, constraints, or outcome.
- Source evidence supports the relationship.

## Do not merge when

- The chats share a platform but have different symptoms.
- One item is a concept explanation and the other is a troubleshooting case.
- One problem is resolved and the other has a conflicting unresolved outcome.
- The root cause is different.
- The solution is different enough to require a separate article.
- Evidence is weak or only keyword-based.

## Split when

- A single chat contains separate questions or separate failures.
- The user changes topics mid-chat.
- The solution for one issue does not apply to the other.
- One issue is prerequisite context and another is the actual incident.

## Relationship labels after dedupe review

- `duplicate`: merge into canonical package.
- `variant`: keep separate but cross-link.
- `same_root_cause`: keep separate unless article merging is clearly useful.
- `follow_up`: keep separate if the follow-up solves a different question.
- `contradiction`: keep separate and flag for review.

## Deduplication report

For each decision include:

- canonical problem ID,
- merged or compared problem IDs,
- decision: merge, keep separate, split, needs review,
- evidence summary,
- confidence,
- notes for KB synthesis.
