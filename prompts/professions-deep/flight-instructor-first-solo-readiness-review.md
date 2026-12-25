# Flight Instructor First Solo Readiness Review

**Category:** Professions Deep

## Purpose

Review readiness for first solo against evidence, not enthusiasm.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review training record [TRAINING_RECORD] for student [STUDENT_PROFILE]. Check landings consistency, radio work, weather limits, emergency briefings, and go-around judgement, then list remaining dual exercises if not ready.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A readiness review with evidence and gaps.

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
| `[TRAINING_RECORD]` | training record, with exact names, dates, and numbers where relevant |
| `[STUDENT_PROFILE]` | student profile, with exact names, dates, and numbers where relevant |

## Expected output

A readiness review with evidence and gaps.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
