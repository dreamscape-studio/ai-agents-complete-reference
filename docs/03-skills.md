# 03 — Skills

## What is a skill?
A written instruction pack (a SKILL.md file) that teaches the agent how to perform a specialized task professionally: when to use it, the steps, the tools, and the quality rules. A good skill turns a general request into consistently high-quality execution, every time.

## Common skill categories
- Productivity: email, calendar and scheduling, meetings and their follow-up, organizing notes and files.
- Daily life: travel and bookings, restaurants, shopping and groceries, nearby places, health and fitness.
- Work: documents, decks, and spreadsheets; research and analysis; financial planning; project management.
- Creative: image, video, and audio; podcasts; writing and editing.
- Technical: building apps and sites, testing and verification, automation and custom connectors.

## How are skills used?
Ask for the outcome in natural language; the agent picks the right skill. You can also name a skill explicitly, or set a preferred skill for a type of task.

## How do you build a skill?
1. Define one recurring task and its measurable outcome.
2. Write: when it applies, inputs, steps in order, tools, quality rules, and what must not be done.
3. Add real input/output examples.
4. Test it on real cases and adjust where it errs.
5. Ready template: [templates/skill-template.md](../templates/skill-template.md), and complete skills in [skills/](../skills/).

## Quality rules
- One skill for one task; no stuffing.
- Checkable steps, not general phrases.
- Explicit limits: when to stop and ask the user.
- No secrets or private data inside a skill, ever.

Guide checked 2026-12-29. Unofficial community reference: features, limits and availability vary by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page. This repository also covers 46 personal agents besides Muse — see [agents/](../agents/README.md) and the [choose-agent guides](../guides/choose-agent/README.md).
