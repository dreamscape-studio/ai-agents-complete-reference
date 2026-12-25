# Sheep Shearer Shed Workflow And Wool Classing

**Category:** Professions Deep

## Purpose

Run a shearing shed that protects sheep, shearers, and wool value.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan shed workflow for flock [FLOCK_SIZE_AND_BREED] with team [TEAM]. Cover penning, shearing order, second cuts avoidance, skirting and classing lines, bale labelling, and injury response for sheep and people.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A shed plan with classing lines and bale records.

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
| `[FLOCK_SIZE_AND_BREED]` | flock size and breed, with exact names, dates, and numbers where relevant |
| `[TEAM]` | team, with exact names, dates, and numbers where relevant |

## Expected output

A shed plan with classing lines and bale records.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
