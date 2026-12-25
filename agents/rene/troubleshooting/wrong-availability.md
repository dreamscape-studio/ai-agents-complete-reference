# Wrong Availability Answers

[Rene overview](../README.md) | [Troubleshooting](README.md)

Timezone, buffer, and stale-calendar causes and fixes.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## Symptoms

Timezone, buffer, and stale-calendar causes and fixes.

## Likely causes, in order

1. Standing rule missing, stale, or contradicted by a later message in the thread.
2. Scope or permission problem in the calendar connection or category.
3. Timezone, buffer, or tentative-item handling differing from your assumption.
4. Experimental feature behaviour; Rene's Terms describe the service as new/experimental.

## Fix sequence

1. Read availability with buffers applied, not raw gaps
2. Label every time with its timezone
3. Flag tentative and recurring items separately
4. Offer concrete slots rather than open-ended availability

## Prevent the repeat

Quoting free time that vanishes once travel and transition buffers are added. Record the changed rule and ask Rene to repeat it back.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
