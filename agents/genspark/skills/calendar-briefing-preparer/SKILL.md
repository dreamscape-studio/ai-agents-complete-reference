---
name: genspark-calendar-briefing-preparer
description: Prepare a calendar briefing with conflicts, travel time, and prep notes. Use with Genspark via Super Agent or the named Genspark tool.
---

# Calendar briefing preparer — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Prepare a calendar briefing with conflicts, travel time, and prep notes.

## Inputs

- calendar list
- day window

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give Super Agent or the named Genspark tool the inputs and the exact shape of the calendar briefing document, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A human confirms dates, time zones, and attendees before calendar invites or scheduled automations go live; long jobs can run up to 2 hours and continue after the tab closes.

## Evidence of completion

- The calendar briefing document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the calendar briefing document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final calendar briefing document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Automation trigger reliability and missed-run behaviour are NOT VERIFIED here; keep a manual fallback for dated work.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
