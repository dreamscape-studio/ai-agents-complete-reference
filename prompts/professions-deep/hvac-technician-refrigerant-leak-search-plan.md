# HVAC Technician Refrigerant Leak Search Plan

**Category:** Professions Deep

## Purpose

Plan a systematic leak search instead of repeated top-ups.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a search plan for system [SYSTEM_DESCRIPTION] losing charge over [TIMESCALE]. Cover isolation sections, detector and bubble test order, joint and coil inspection, repair and evacuation records, and legal handling requirements to verify.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A section-by-section search plan with records.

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
| `[SYSTEM_DESCRIPTION]` | system description, with exact names, dates, and numbers where relevant |
| `[TIMESCALE]` | timescale, with exact names, dates, and numbers where relevant |

## Expected output

A section-by-section search plan with records.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
