# Prompt: Replacement requirements

[Ollie overview](../README.md) | [Prompts index](README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Use this with

A replacement assistant, a general-purpose model, or a human helper. Do not send it to Ollie: the service shut down effective 2026-11-06, and a message to a closed service preserves nothing.

## Copy-ready prompt

```text
Audit a plan to write requirements from lost workflows, not from a vendor's feature page.

Context: our family previously used Ollie, a text-message family assistant, for shared briefings, email and calendar alerts, reminders, meal planning and grocery lists. It shut down on 2026-11-06. I am preserving or rebuilding that workflow; I am not asking you to impersonate Ollie or to assume it still exists.

Inputs I will provide: Workflow inventory, briefing sample, alert map.
Work in this order:
1. Convert each high-harm workflow into a testable requirement with an example input.
2. Separate must-have (shared briefing, deadline alerts) from nice-to-have (meal ideas).
3. Add exit requirements: export format, deletion, and notice period, learned from this shutdown.

Rules:
- Mark anything you cannot confirm from my inputs as NOT VERIFIED instead of guessing.
- Do not invent export formats, deletion dates, prices, or features for the closed service.
- Flag any step that would share children's, health, or financial details more widely than necessary.
- End with the evidence I should keep: a requirements sheet where every line traces to a lost workflow.
- Watch out for this failure mode and tell me how your plan avoids it: buying a general chatbot and discovering it cannot brief two partners in one thread.
```

## What a good answer contains

- A sequence a tired parent can execute in sittings of twenty minutes or less.
- Named owners for each step, not a generic "the family".
- A clear split between facts from the inputs, reasonable inference, and NOT VERIFIED items.

## Follow-up prompt

```text
Now criticise your own plan: which step is most likely to be skipped, what breaks if it is, and what is the smallest safeguard that prevents that breakage? Keep the safeguard cheaper than the failure.
```
