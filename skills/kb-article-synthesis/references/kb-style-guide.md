# KB Style Guide

Write articles for practical reuse.

## Voice and format

- Use clear technical language.
- Prefer imperative steps for procedures.
- Keep paragraphs short.
- Use numbered lists for procedures.
- Use bullets for symptoms, applies-to lists, and notes.
- Avoid raw chat phrasing, conversational filler, and speculation.

## Accuracy language

Use source-aware wording:

- Confirmed: "The issue was resolved by..."
- Likely: "The source material suggests..."
- Unknown: "The source material does not identify the cause."
- Unresolved: "No confirmed resolution was present in the source material."

## Command and configuration handling

- Include exact commands only when source material supports them and they contain no secrets.
- Replace sensitive arguments with placeholders.
- Explain what the command does when helpful.
- Do not invent flags, paths, tenants, hostnames, or IDs.

## Redaction wording

Use placeholders consistently:

- `<REDACTED_SECRET>`
- `<REDACTED_HOSTNAME>`
- `<REDACTED_USERNAME>`
- `<REDACTED_EMAIL>`
- `<REDACTED_IP>`
- `<REDACTED_TICKET_ID>`

When a redaction affects reproduction, add a note:

> Replace `<REDACTED_HOSTNAME>` with the relevant internal hostname before running this check.

## Article title rules

Good titles:

- "Resolve VPN authentication failure after password change"
- "Fix PowerShell CSV import errors caused by delimiter mismatch"
- "Troubleshoot Intune app deployment detection rule failures"

Weak titles:

- "Help with issue"
- "Chat about VPN"
- "PowerShell stuff"

## Unresolved article handling

Unresolved articles are allowed, but they must be clearly labeled and moved to the open-items section in the compiled KB.
