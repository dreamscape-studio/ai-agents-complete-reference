# Bundle: desktop and browser boundaries

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## What this bundle is for

Studio permission maps, browser scope cards and handoff rules between sessions. A bundle exists because these pieces fail
separately: a strong brief without review discipline wastes credits politely,
and strong review without a credit ceiling arrives after the money is spent.
Used together they produce bounded local and web access.

## Components

- [Skill: desktop-studio-permissions](../../skills/desktop-studio-permissions/SKILL.md)
- [Skill: cloud-browser-task-scoping](../../skills/cloud-browser-task-scoping/SKILL.md)
- [Skill: browser-operator-handoff](../../skills/browser-operator-handoff/SKILL.md)
- [Prompt: desktop-folder-permissions](../../prompts/desktop-folder-permissions.md)
- [Prompt: browser-task-boundaries](../../prompts/browser-task-boundaries.md)
- [Script: permission_map.py](../../scripts/permission_map.py)

## Running order

1. Start with the first skill to frame scope, ceiling and checkpoints.
2. Send the prompt, adapted with your figures and exclusions.
3. Use the script(s) to measure - estimate before, audit after.
4. Close with the review check below and log credits against the artefact.

## Check

Credentials never enter agent context.

## Related

- [Manus overview](../../README.md)
- [All bundles](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
