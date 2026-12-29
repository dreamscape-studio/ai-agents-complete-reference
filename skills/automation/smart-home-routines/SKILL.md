---
name: smart-home-routines
description: "Use when designing home automation routines for morning, away, and night modes."
license: MIT
---

# Smart Home Routines

## When to use

Smart devices act independently instead of as a home.

## Inputs

- Devices and hub platform
- Household schedules
- Security needs
- Manual override preferences

## Steps

1. Define modes: home, away, night, vacation
2. Assign device actions per mode with delays where needed
3. Keep physical switches working for guests and failures
4. Test routines with the whole household present
5. Review logs monthly for misfires

## Output

Mode-based routines tested with the household.

## Quality checks

- Manual override always works
- Guests can operate basics
- Misfires reviewed monthly

## Limits

- Automated locks and alarms need professional-grade reliability thinking
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
