# Category Aggregation Rules

Use categories to help the user choose a deep-dive area. Categories should be useful, not overly granular.

## Category creation

Create a category when at least one of these is true:

- Multiple chats share a domain, platform, or workflow.
- A single high-value chat contains a substantial standalone topic.
- The user-defined project or folder strongly implies a category.
- The category would support a future KB section.

## Default category dimensions

Prefer categories that combine two or three of these dimensions:

- Domain: cybersecurity, networking, endpoint support, cloud, programming, documentation, career, process, research.
- Platform/system: Windows, Linux, Azure, Microsoft 365, Active Directory, Intune, VMware, Cisco, Python, PowerShell.
- Intent: troubleshooting, how-to, architecture/design, explanation, implementation, migration, audit, incident analysis, documentation, automation.
- Problem class: access/authentication, configuration, permissions, connectivity, performance, error handling, deployment, compatibility, data parsing, policy, workflow confusion.

## Avoid weak categories

Avoid categories that are too broad:

- Miscellaneous
- Questions
- Work stuff
- Notes

If a temporary holding category is unavoidable, name it `Needs Review` and explain why.

## Merging categories

Merge candidate categories when:

- they have nearly identical chat membership,
- the distinction would not matter to KB production,
- one is simply a synonym of another,
- or the user explicitly defines them as the same scope.

## Splitting categories

Split a category when:

- it contains unrelated platforms,
- it mixes learning chats with troubleshooting chats,
- it includes both personal process and technical incidents,
- or a single category would produce too many unrelated KB articles.

## Category map content

Each category should include:

- category ID
- category name
- definition
- inclusion rules
- exclusion rules
- chat IDs
- confidence
- related categories
- review notes
