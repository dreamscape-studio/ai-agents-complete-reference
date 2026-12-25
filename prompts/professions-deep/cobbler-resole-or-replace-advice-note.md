# Cobbler Resole Or Replace Advice Note

**Category:** Professions Deep

## Purpose

Advise honestly whether shoes are worth resoling.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write advice for shoes described as [SHOE_CONDITION] with wear pattern [WEAR_PATTERN]. Cover welt and upper condition, cost ranges to verify locally, expected extra life, and care changes to slow repeat wear.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A repair-versus-replace note with lifespan estimate basis.

Quality checks before you finish:
- Every name, date, and number matches what was provided.
- Fact, judgement, and unknowns are clearly separated.
- The output is usable by the next person without extra explanation.

Constraints:
- Do not invent facts, results, qualifications, or regulations; flag gaps instead.
- Regulated advice (medical, legal, financial, safety) stays general until a qualified professional confirms it for the specific case.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[SHOE_CONDITION]` | shoe condition, with exact names, dates, and numbers where relevant |
| `[WEAR_PATTERN]` | wear pattern, with exact names, dates, and numbers where relevant |

## Expected output

A repair-versus-replace note with lifespan estimate basis.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
