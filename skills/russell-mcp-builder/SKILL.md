---
name: russell-mcp-builder
description: >-
  Design and build high-quality MCP (Model Context Protocol) servers that connect Russell
  Construction's systems and data to Claude — e.g. exposing governed warehouse domains, Procore,
  SharePoint, or internal APIs to the RussAI agent stack. Use this skill when the user wants to
  "build an MCP server", "connect [system] to Claude via MCP", "expose our data as MCP tools", or
  design the tool surface an LLM uses to reach a Russell system. Follows the four-phase MCP build
  workflow and carries the full RussAI five-non-negotiables, because an MCP server is a
  production data path. Do NOT use for consuming existing MCP connectors in a chat.
---

# Russell MCP Builder

Build MCP servers that let Claude reach Russell systems safely. Use the base MCP-builder mechanics
(Python FastMCP or the TypeScript MCP SDK; the four-phase workflow: research & plan → implement →
review & test → iterate). Apply Russell governance throughout — an MCP server is not a demo, it is
a doorway into Russell data.

## Design principles

- Design tools around how an LLM accomplishes a real Russell task, not 1:1 API mirroring. Name
  tools for discoverability, manage context, and return actionable error messages.
- Expose only governed, validated data domains. An MCP tool that returns unvalidated data is a
  non-negotiable violation, not a convenience.

## Governance — the five non-negotiables (mandatory)

An MCP server sits directly on a production data path, so all five hold with no exceptions:

1. **Only Nate migrates changes into the production system.** Build and test; do not deploy to the
   live stack.
2. **No unvalidated data reaches production** — the server must not surface a domain that hasn't
   passed the validation gate. Enforce it, don't trust it.
3. **Every build is checked against a frozen "gospel" baseline.** Prove the server's outputs tie
   out to known-good data; never assume the tool "looks right."
4. **Independent red-team review** clears the server before it goes live if it touches money-grain,
   safety, or broadly consumed data. The reviewer gets the design doc and the build only.
5. **Prefer structured, prepared data.** Expose structured domains; do not let the LLM synthesize a
   data model against a raw source.

## Workflow within RussAI

Follow the SOP build gates: confirm the validated domain (A1) and dependencies, complete the
design doc (A2), establish the baseline (A3), build the smallest viable tool surface (A4),
validate and user-test, red-team (A6), and hand to Nate for promotion (A7). If the target source
is not the warehouse and cannot be structured, STOP — non-warehouse standards are TBD; coordinate
with Nate. Run `russell-russai-sop-preflight` before the server is considered done.

## Secrets

Never embed credentials, tokens, or connection strings in the server code or the SKILL file. Use
environment/config injection.

---
*Adapted for Russell Construction from Anthropic's `mcp-builder` skill (Apache 2.0). Governance
sourced from the Russ AI Agent Stack Build & Implementation SOP v0.7.*
