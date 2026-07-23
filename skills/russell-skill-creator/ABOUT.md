# russell-skill-creator

`russell-skill-creator` · **Engineering & Meta-Tooling** cluster · scope: user · snapshot 2026-07-23

## Context

The meta-skill that authors and packages every other skill in this repo. This package is itself an instance of its packaging step.

## Purpose

Create, improve, and package custom Claude skills for Russell Construction following Dalton's established build discipline. Use this skill whenever a new Russell skill is being designed, an existing SKILL.md is being expanded or optimized, or a finished skill needs packaging for the Skills UI. Triggers on "build a skill", "create a skill for", "improve this skill", "optimize the description", or "package this for upload". Enforces the approval checkpoint before building, the six-cluster taxonomy, non-duplication against the existing stack, brand/governance layering, and ZIP-for-Skills-UI packaging. Do NOT use for running an existing skill — only for authoring and maintaining them.

## When it fires

Trigger cues: `build a skill`, `create a skill for`, `improve this skill`, `optimize the description`, `package this for upload`

## Objectives

- Author, improve, and package Russell skills with a consistent discipline.
- Enforce the approval checkpoint, six-cluster taxonomy, and non-duplication.
- Layer brand/governance and package one-skill-per-folder for the Skills UI.

## Development cycle

**Maturity:** Single-file instruction skill

Adapted for Russell from Anthropic's skill-creator (Apache 2.0). Encodes the taxonomy, build discipline, and ZIP-for-Skills-UI packaging used throughout this suite.

## Outcomes & objectives met

Defines the conventions this entire repository was assembled under.

## Dependencies & relationships

- **Pairs with:** `prompt-settings-advisor`, `russell-russai-sop-preflight`
- **Governance:** approval checkpoint, non-duplication

## Supporting files

- _None — this is a single-file skill (SKILL.md only)._

## Metadata

Machine-readable metadata for this skill is in [`metadata.yaml`](./metadata.yaml). The skill
instructions themselves are in [`SKILL.md`](./SKILL.md) and are the authoritative record.
