# Bundle: automation governance

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## What this bundle is for

Trigger design, silence rules, shadow mode and unused-output kill reviews. A bundle exists because these pieces fail
separately: a strong brief without review discipline wastes credits politely,
and strong review without a credit ceiling arrives after the money is spent.
Used together they produce automations that stay useful.

## Components

- [Skill: automation-scheduling-design](../../skills/automation-scheduling-design/SKILL.md)
- [Skill: email-trigger-design](../../skills/email-trigger-design/SKILL.md)
- [Skill: workflow-automation-audit](../../skills/workflow-automation-audit/SKILL.md)
- [Prompt: automation-silence-rule](../../prompts/automation-silence-rule.md)
- [Prompt: automation-audit-list](../../prompts/automation-audit-list.md)
- [Script: automation_audit.py](../../scripts/automation_audit.py)

## Running order

1. Start with the first skill to frame scope, ceiling and checkpoints.
2. Send the prompt, adapted with your figures and exclusions.
3. Use the script(s) to measure - estimate before, audit after.
4. Close with the review check below and log credits against the artefact.

## Check

Every automation has an owner and kill switch.

## Related

- [Manus overview](../../README.md)
- [All bundles](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
