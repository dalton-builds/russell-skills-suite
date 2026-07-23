# Taxonomy Design Guide

Build a taxonomy that helps the user find, merge, and turn problems into KB articles.

## Hybrid taxonomy model

Use fixed top-level dimensions plus emergent evidence-based subcategories.

### Fixed dimensions

1. Domain
   - cybersecurity, networking, endpoint support, cloud, programming, documentation, career, process, research
2. Platform or system
   - Windows, Linux, Azure, Microsoft 365, Active Directory, Intune, VMware, Cisco, Python, PowerShell
3. Intent type
   - troubleshooting, how-to, architecture/design, explanation, implementation, migration, audit, incident analysis, documentation, automation
4. Problem class
   - access/authentication, configuration, permissions, connectivity, performance, error handling, deployment, compatibility, data parsing, policy, workflow confusion
5. Resolution state
   - resolved, partially resolved, unresolved, informational, deprecated, superseded
6. Knowledge product type
   - KB article, runbook, checklist, command reference, decision record, troubleshooting tree, FAQ
7. Relationship type
   - duplicate, continuation, prerequisite, follow-up, same root cause, same project, contradiction, broader/narrower variant

## Taxonomy path format

Use four to six levels. Keep paths specific enough to group related issues without hiding meaningful differences.

Recommended format:

```text
Domain > Platform/System > Intent Type > Problem Class > Specific Issue
```

Example:

```text
Networking > VPN > Troubleshooting > Authentication > Password change breaks VPN login
```

## User category mapping

When the user supplies a category such as "PowerShell and Windows admin issues":

1. Preserve the exact phrase in the category definition.
2. Map it onto fixed dimensions:
   - Domain: endpoint support or programming
   - Platform/system: Windows, PowerShell
   - Intent type: troubleshooting, how-to, implementation
3. Use source evidence to discover subcategories.
4. Record ambiguous boundary decisions in the taxonomy notes.

## Emergent subcategory rules

Create an emergent subcategory when:

- at least two problem packages share the same specific issue type,
- the subcategory improves KB navigation,
- or one high-value problem deserves a named leaf node.

Do not create one-off taxonomy branches for every wording variation.

## Taxonomy quality checks

- Every problem package has exactly one primary taxonomy path.
- A problem may have secondary tags, but the primary path controls article placement.
- Unresolved and contradictory cases remain visible.
- The taxonomy supports the user's category, not a generic global ontology.
