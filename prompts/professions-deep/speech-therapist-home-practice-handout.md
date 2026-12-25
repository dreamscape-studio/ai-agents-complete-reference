# Speech Therapist Home Practice Handout

**Category:** Professions Deep

## Purpose

Turn therapy targets into short daily home practice.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a handout for client [CLIENT_PROFILE] working on [TARGET_SKILLS]. Give five-minute activities, exact prompts for family, what success looks like, and when to stop and report difficulty.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A handout with activities and success signs.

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
| `[CLIENT_PROFILE]` | client profile, with exact names, dates, and numbers where relevant |
| `[TARGET_SKILLS]` | target skills, with exact names, dates, and numbers where relevant |

## Expected output

A handout with activities and success signs.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
