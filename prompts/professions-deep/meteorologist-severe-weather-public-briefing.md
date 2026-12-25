# Meteorologist Severe Weather Public Briefing

**Category:** Professions Deep

## Purpose

Explain severe weather risk to the public without hype or false precision.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a public briefing for [WEATHER_EVENT] affecting [REGION] covering timing windows, who is most exposed, likely impacts, uncertainty in plain language, and protective actions by audience.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A briefing with uncertainty stated and actions by audience.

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
| `[WEATHER_EVENT]` | weather event, with exact names, dates, and numbers where relevant |
| `[REGION]` | region, with exact names, dates, and numbers where relevant |

## Expected output

A briefing with uncertainty stated and actions by audience.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
