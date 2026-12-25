# Mechanical Engineer Failure Mode Review

**Category:** Professions

## Purpose

Review how a component could fail before it does.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review failure modes for [COMPONENT] in [OPERATING_CONTEXT]. For each plausible mode give cause, effect, how it would be detected, current controls I list here [CONTROLS], and a suggested test or inspection. Rank by severity and likelihood with reasons, not scores alone.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A failure-mode table with detection, controls, tests, and ranking reasons.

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
| `[COMPONENT]` | component, with exact names, dates, and numbers where relevant |
| `[OPERATING_CONTEXT]` | operating context, with exact names, dates, and numbers where relevant |
| `[CONTROLS]` | controls, with exact names, dates, and numbers where relevant |

## Expected output

A failure-mode table with detection, controls, tests, and ranking reasons.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
