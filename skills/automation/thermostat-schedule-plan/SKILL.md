---
name: thermostat-schedule-plan
description: "Use when planning heating and cooling schedules for comfort and efficiency."
license: MIT
---

# Thermostat Schedule Plan

## When to use

Energy bills rise while comfort stays uneven.

## Inputs

- Home insulation and system type
- Occupancy schedule
- Comfort preferences
- Utility pricing periods

## Steps

1. Set temperatures by occupancy: home, away, sleep
2. Use setback degrees the system can recover from efficiently
3. Align pre-heating or cooling with wake and return times
4. Monitor comfort complaints and adjust gradually
5. Compare energy use across similar weather periods

## Output

A thermostat schedule with comfort and energy review.

## Quality checks

- Comfort maintained at lower energy use
- Recovery times realistic
- Adjustments are gradual and logged

## Limits

- Health needs override energy saving for vulnerable occupants
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
