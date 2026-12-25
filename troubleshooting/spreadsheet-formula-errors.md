# Spreadsheet Formulas Show Errors — Troubleshooting Guide

[← Troubleshooting index](README.md)


**Area:** Office technology

## Symptoms

- Cells show #VALUE, #DIV/0, #REF or #NAME.
- Totals disagree with manual sums.

Work through the checks in order: they run from the most common and cheapest causes to the least common. Change one thing at a time and retest, so you know what actually fixed it.

## Safety and scope

Only do checks and fixes within your competence, with power, water or fuel isolated where the steps require it. Stop and get qualified help the moment you meet damage, burning smells, leaks you cannot isolate, or anything the "When to call a specialist" section describes.

## Likely causes, ranked

| Rank | Cause | Typical clue |
|---:|---|---|
| 1 | Text stored where numbers belong | Imported figures left-aligned, errors after paste from another system |
| 2 | Division by zero or empty cells | #DIV/0 where a denominator is blank or zero |
| 3 | Broken references after editing | #REF appeared after deleting rows, columns or sheets |
| 4 | Function name, locale or separator mismatch | #NAME on one machine, or formulas pasted from another locale |

## Checks, in order

1. **Text stored where numbers belong:** Use the error-checking tool and inspect a failing cell's precedents.
2. **Division by zero or empty cells:** Trace precedents to find the empty input.
3. **Broken references after editing:** Use undo history or version history to find what changed.
4. **Function name, locale or separator mismatch:** Check function spelling and list separators for your locale.

## Fixes

1. **If it is text stored where numbers belong:** Convert text numbers to values with the application's tools and fix the import at source.
2. **If it is division by zero or empty cells:** Guard formulas with IF or IFERROR only where a blank is genuinely acceptable, and flag missing inputs visibly.
3. **If it is broken references after editing:** Restore the reference or rewrite the formula to the new location; avoid deleting referenced ranges.
4. **If it is function name, locale or separator mismatch:** Use the application's function insert tool and keep one locale standard across the team.

## Verify the fix

Repeat the exact conditions that produced the symptom: same room, load, settings, time of day or workload. A fix counts only when the symptom stays away through a full normal cycle of use, not just the first minute. If it returns, note which ranked cause you ruled out and move to the next one rather than repeating the same fix.

## When to call a specialist

A spreadsheet specialist or finance reviewer if the workbook drives payroll, pricing or statutory reporting. Error-hiding wrappers must never conceal genuinely missing data.

## Prevention

Protect formula cells, document inputs versus calculations, and keep a change log for shared workbooks.

## Record

| Date | Symptom seen | Check result | Action taken | Outcome |
|---|---|---|---|---|
|  |  |  |  |  |

Keeping this log turns a recurring fault into evidence a specialist can use, and stops you paying to rediscover the same cause.
