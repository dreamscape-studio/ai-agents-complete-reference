---
name: habit-tracking-automation
description: "Use when automating habit check-ins, streaks, and gentle nudges."
license: MIT
---

# Habit Tracking Automation

## When to use

New habits need tracking without manual spreadsheet work.

## Inputs

- Habits to track
- Check-in method
- Nudge timing
- Review cadence

## Steps

1. Limit active habits to a few at a time
2. Make check-in one tap or one reply
3. Schedule nudges at the moment of action, not randomly
4. Show streaks but forgive misses without resetting motivation
5. Review weekly and adjust habit size

## Output

Automated habit check-ins with weekly review.

## Quality checks

- Check-in takes seconds
- Nudges arrive at actionable moments
- Misses do not destroy the system

## Limits

- Tracking serves the habit
- Obsessing over streaks can backfire
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
