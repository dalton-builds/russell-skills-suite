# Personalization Policy

Use personalization only when it improves prompt discovery.

## Allowed

- Add up to two category or workflow shortcuts based on visible project context, Claude memory, or user profile.
- Use role/context as a light ranking boost when user intent is ambiguous.
- Match output style to known preferences.
- Label personalized options as “Suggested for you.”

## Not allowed

- Reveal memory details unless the user asks why.
- Infer sensitive attributes.
- Replace the standard category list.
- Replace the “Something else — I’ll type my use case” option.
- Override the user’s explicit request.
- Claim the static skill package has learned, updated, or changed its data.

## Ranking rule

Personalization may influence category display or tie-breaking, but search relevance must come first.
Recommended maximum personalization influence: 5% of ranking score.

## Fallback

If memory is unavailable, disabled, ambiguous, or irrelevant, use the default category picker only.
