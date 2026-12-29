---
name: lighting-schedule-automation
description: "Use when scheduling lights for comfort, security, and energy saving."
license: MIT
---

# Lighting Schedule Automation

## When to use

Lights are left on or homes look empty when away.

## Inputs

- Rooms and fixtures
- Occupancy patterns
- Sunrise and sunset needs
- Energy goals

## Steps

1. Schedule by occupancy and daylight, not fixed clock alone
2. Simulate presence with varied timing when away
3. Dim evening lights to support wind-down
4. Keep manual control at switches intuitive
5. Measure energy use before and after

## Output

Lighting schedules with presence simulation and energy check.

## Quality checks

- Away mode looks lived-in, not mechanical
- Switches still make sense
- Energy change measured

## Limits

- Outdoor lighting rules may apply in some areas
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
