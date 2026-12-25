# Bundle: safe connections

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## What this bundle is for

Least-privilege scopes, connector register, MCP evaluation and revocation practice. A bundle exists because these pieces fail
separately: a strong brief without review discipline wastes credits politely,
and strong review without a credit ceiling arrives after the money is spent.
Used together they produce bounded account access.

## Components

- [Skill: connector-least-privilege](../../skills/connector-least-privilege/SKILL.md)
- [Skill: mcp-connector-evaluation](../../skills/mcp-connector-evaluation/SKILL.md)
- [Skill: account-connection-register](../../skills/account-connection-register/SKILL.md)
- [Prompt: connector-scope-justification](../../prompts/connector-scope-justification.md)
- [Script: connector_register_check.py](../../scripts/connector_register_check.py)

## Running order

1. Start with the first skill to frame scope, ceiling and checkpoints.
2. Send the prompt, adapted with your figures and exclusions.
3. Use the script(s) to measure - estimate before, audit after.
4. Close with the review check below and log credits against the artefact.

## Check

Read-only first, register always.

## Related

- [Manus overview](../../README.md)
- [All bundles](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
