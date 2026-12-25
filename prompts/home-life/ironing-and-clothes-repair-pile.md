# Ironing and Clothes Repair Pile

**Category:** Home Life

## Purpose

Clear the mending pile with simple fixes first.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Sort this clothes repair pile [REPAIR_ITEMS] into quick fixes, sewing-machine jobs, tailor jobs, and retire-or-donate. For quick fixes give steps and supplies, estimate time per item, and suggest a weekly [SESSION_LENGTH] session that clears the pile in [WEEKS] weeks.

How to work:
1. Fit the plan to real time, budget, energy, and household constraints.
2. Give concrete steps, quantities, and timings, not general advice.
3. Flag safety issues and anything needing a qualified professional.

Output format:
A sorted repair plan with steps and session schedule.

Quality checks before you finish:
- The plan survives a tired, busy week, not only a motivated one.
- Costs and effort are estimated honestly.
- There is a simple way to tell whether it is working.

Constraints:
- Do not invent prices, product claims, or local rules; mark them to verify.
- Electrical, gas, structural, and pest or mould problems beyond surface level go to qualified professionals or the landlord.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[REPAIR_ITEMS]` | repair items, with exact names, dates, and numbers where relevant |
| `[SESSION_LENGTH]` | time available per session |
| `[WEEKS]` | weeks, with exact names, dates, and numbers where relevant |

## Expected output

A sorted repair plan with steps and session schedule.

## Tips and variants

- Add photos or measurements of the actual space; generic plans waste money.
- Variant: ask for the minimum viable version first, then the fuller version once the habit sticks.
