# Dairy Farmer Mastitis Prevention Routine Review

**Category:** Professions Deep

## Purpose

Review milking routine for mastitis prevention gaps.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review this routine [CURRENT_ROUTINE] for herd [HERD_DETAILS]. Check teat preparation, cluster attachment timing, liner condition, post-dip coverage, dry-cow records, and cell-count trends to request before advising changes.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A gap review with records to pull and trial changes.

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
| `[CURRENT_ROUTINE]` | current routine, with exact names, dates, and numbers where relevant |
| `[HERD_DETAILS]` | herd details, with exact names, dates, and numbers where relevant |

## Expected output

A gap review with records to pull and trial changes.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
