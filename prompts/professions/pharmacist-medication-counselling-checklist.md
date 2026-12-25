# Pharmacist Medication Counselling Checklist

**Category:** Professions

## Purpose

Prepare counselling points for a new medicine.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Build a counselling checklist for [MEDICINE] prescribed for [PURPOSE] for a person described as [PERSON_CONTEXT]. Cover how and when to take it, common effects to expect, interactions to ask about, storage, missed-dose questions for the pharmacist, and red flags needing urgent advice.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A counselling checklist with questions to ask, key points to say, and red-flag signposting.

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
| `[MEDICINE]` | medicine, with exact names, dates, and numbers where relevant |
| `[PURPOSE]` | purpose, with exact names, dates, and numbers where relevant |
| `[PERSON_CONTEXT]` | person context, with exact names, dates, and numbers where relevant |

## Expected output

A counselling checklist with questions to ask, key points to say, and red-flag signposting.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
