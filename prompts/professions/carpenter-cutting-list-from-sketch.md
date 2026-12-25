# Carpenter Cutting List From a Sketch

**Category:** Professions

## Purpose

Turn dimensions into an accurate cutting list.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
From these dimensions [DIMENSIONS] for a [PROJECT] in [MATERIAL], produce a cutting list with part name, quantity, length, width, thickness, grain direction, and notes. Show your arithmetic, allow for [SAW_KERF] kerf, and flag any dimension that looks inconsistent.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A cutting list with quantities, grain notes, and checked arithmetic.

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
| `[DIMENSIONS]` | dimensions, with exact names, dates, and numbers where relevant |
| `[PROJECT]` | project, with exact names, dates, and numbers where relevant |
| `[MATERIAL]` | material, with exact names, dates, and numbers where relevant |
| `[SAW_KERF]` | saw kerf, with exact names, dates, and numbers where relevant |

## Expected output

A cutting list with quantities, grain notes, and checked arithmetic.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
