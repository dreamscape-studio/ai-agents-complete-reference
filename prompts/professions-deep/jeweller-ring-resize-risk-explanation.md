# Jeweller Ring Resize Risk Explanation

**Category:** Professions Deep

## Purpose

Explain resizing risks for stone-set rings before work starts.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a customer explanation for resizing ring [RING_DESCRIPTION] by [SIZE_CHANGE]. Cover stone security, shank thickness, pattern distortion, hallmark position, alternatives such as sizing beads, and consent points.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A plain-language risk and consent note.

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
| `[RING_DESCRIPTION]` | ring description, with exact names, dates, and numbers where relevant |
| `[SIZE_CHANGE]` | size change, with exact names, dates, and numbers where relevant |

## Expected output

A plain-language risk and consent note.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
