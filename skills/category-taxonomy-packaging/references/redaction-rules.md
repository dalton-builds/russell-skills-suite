# Redaction Rules

Apply these rules before writing user-facing summaries, problem packages, or KB articles. Preserve troubleshooting meaning while removing sensitive values.

## Redact by default

Replace likely sensitive values with placeholders:

| Sensitive value | Placeholder |
| --- | --- |
| API keys, tokens, secrets, bearer tokens | `<REDACTED_SECRET>` |
| Passwords and passphrases | `<REDACTED_PASSWORD>` |
| Private keys and certificates | `<REDACTED_PRIVATE_KEY>` |
| Usernames, emails, personal names where not needed | `<REDACTED_USERNAME>` or `<REDACTED_EMAIL>` |
| Internal hostnames, private FQDNs, device names | `<REDACTED_HOSTNAME>` |
| Public IPs when not essential, all private IPs by default | `<REDACTED_IP>` |
| Ticket numbers, case numbers, asset tags | `<REDACTED_TICKET_ID>` or `<REDACTED_ASSET_ID>` |
| Account IDs, tenant IDs, subscription IDs | `<REDACTED_ACCOUNT_ID>` |
| File paths containing user home folders | `<REDACTED_PATH>` |

## Keep when useful and safe

Keep generic technical terms, tool names, product names, error classes, and non-sensitive commands. For example, keep `PowerShell`, `Intune`, `Active Directory`, `pytest`, `ipconfig`, and `403 Forbidden`.

## Redaction pattern examples

Use these examples as a starting point; do not treat them as exhaustive:

- `Authorization: Bearer ...` -> `Authorization: Bearer <REDACTED_SECRET>`
- `password = "..."` -> `password = "<REDACTED_PASSWORD>"`
- `AKIA[0-9A-Z]{16}` -> `<REDACTED_SECRET>`
- `-----BEGIN PRIVATE KEY----- ...` -> `<REDACTED_PRIVATE_KEY>`
- `user@company.com` -> `<REDACTED_EMAIL>`
- `10.x.x.x`, `172.16-31.x.x`, `192.168.x.x` -> `<REDACTED_IP>` unless the subnet itself is the topic

## Meaning preservation

Bad redaction:

> The user changed `<REDACTED>` and then `<REDACTED>` worked.

Better redaction:

> The user reset the affected account password, then VPN authentication succeeded.

## Reporting

When redactions occur, produce or update `redaction-report.md` with:

- redaction ID
- artifact name
- source reference
- placeholder type used
- whether troubleshooting meaning was preserved
- any item requiring user review

Never include the raw sensitive value in the report.
