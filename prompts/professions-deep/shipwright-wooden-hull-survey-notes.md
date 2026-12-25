# Shipwright Wooden Hull Survey Notes

**Category:** Professions Deep

## Purpose

Record wooden hull condition for repair estimating.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Structure survey notes for vessel [VESSEL_DESCRIPTION] hauled out at [YARD]. Cover planking, frames, fastenings, keel and rudder, moisture readings, and repair options from localised to reframing.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
Hull notes with repair option scopes.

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
| `[VESSEL_DESCRIPTION]` | vessel description, with exact names, dates, and numbers where relevant |
| `[YARD]` | yard, with exact names, dates, and numbers where relevant |

## Expected output

Hull notes with repair option scopes.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
