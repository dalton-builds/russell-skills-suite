# russell-mcp-builder

`russell-mcp-builder` · **Engineering & Meta-Tooling** cluster · scope: user · snapshot 2026-07-23

## Context

Stands up MCP servers that expose governed Russell systems to the RussAI agent stack. Because an MCP server is a production data path, it carries the full non-negotiables.

## Purpose

Design and build high-quality MCP (Model Context Protocol) servers that connect Russell Construction's systems and data to Claude — e.g. exposing governed warehouse domains, Procore, SharePoint, or internal APIs to the RussAI agent stack. Use this skill when the user wants to "build an MCP server", "connect [system] to Claude via MCP", "expose our data as MCP tools", or design the tool surface an LLM uses to reach a Russell system. Follows the four-phase MCP build workflow and carries the full RussAI five-non-negotiables, because an MCP server is a production data path. Do NOT use for consuming existing MCP connectors in a chat.

## When it fires

Trigger cues: `build an MCP server`, `connect [system] to Claude via MCP`, `expose our data as MCP tools`

## Objectives

- Design and build MCP servers connecting Russell systems and data to Claude.
- Define the tool surface an LLM uses to reach a system (Procore, SharePoint, APIs).
- Follow the four-phase MCP build workflow with the five non-negotiables applied.

## Development cycle

**Maturity:** Single-file instruction skill

_Development history for this skill has not been captured in the packaging source. Maintainer to fill in: origin/date, notable revisions, and what gap it was built to close._

## Outcomes & objectives met

**Intended outcome:** Design and build high-quality MCP (Model Context Protocol) servers that connect Russell Construction's systems and data to Claude — e.

_Measured outcomes / usage metrics to be logged by maintainer as the skill is used._

## Dependencies & relationships

- **Pairs with:** `russell-it-documentation`, `russell-russai-sop-preflight`, `russell-red-team-reviewer`
- **Governance:** five RussAI non-negotiables, production data path

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
