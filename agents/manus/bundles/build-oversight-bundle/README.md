# Bundle: build oversight

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## What this bundle is for

Web app briefing, Figma deviation review, acceptance tests and deployment gates. A bundle exists because these pieces fail
separately: a strong brief without review discipline wastes credits politely,
and strong review without a credit ceiling arrives after the money is spent.
Used together they produce prototype oversight.

## Components

- [Skill: web-app-briefing](../../skills/web-app-briefing/SKILL.md)
- [Skill: figma-to-code-review](../../skills/figma-to-code-review/SKILL.md)
- [Skill: deliverable-acceptance-testing](../../skills/deliverable-acceptance-testing/SKILL.md)
- [Prompt: web-app-mvp-brief](../../prompts/web-app-mvp-brief.md)
- [Prompt: figma-deviation-check](../../prompts/figma-deviation-check.md)
- [Script: deliverable_spec.py](../../scripts/deliverable_spec.py)
- [Script: checkpoint_schedule.py](../../scripts/checkpoint_schedule.py)

## Running order

1. Start with the first skill to frame scope, ceiling and checkpoints.
2. Send the prompt, adapted with your figures and exclusions.
3. Use the script(s) to measure - estimate before, audit after.
4. Close with the review check below and log credits against the artefact.

## Check

Deployment waits for human approval.

## Related

- [Manus overview](../../README.md)
- [All bundles](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
