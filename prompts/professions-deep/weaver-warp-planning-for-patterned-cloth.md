# Weaver Warp Planning For Patterned Cloth

**Category:** Professions Deep

## Purpose

Plan warp length, sett, and colour order before dressing the loom.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Plan a warp for cloth [CLOTH_PURPOSE] on loom [LOOM_TYPE] with yarn [YARN_DETAILS]. Calculate ends, warp length with loom waste and shrinkage, colour order, and threading checks.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A warp plan with calculations shown.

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
| `[CLOTH_PURPOSE]` | cloth purpose, with exact names, dates, and numbers where relevant |
| `[LOOM_TYPE]` | loom type, with exact names, dates, and numbers where relevant |
| `[YARN_DETAILS]` | yarn details, with exact names, dates, and numbers where relevant |

## Expected output

A warp plan with calculations shown.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
