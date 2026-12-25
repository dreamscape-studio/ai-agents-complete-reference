# Translator Localisation Notes

**Category:** Professions

## Purpose

Flag what must change, not just translate, for a new market.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Review this text [SOURCE_TEXT] for localisation into [TARGET_MARKET_AND_LANGUAGE]. Flag idioms, humour, dates, units, currency, names, legal or cultural sensitivities, and layout expansion risks, suggesting an approach for each rather than a literal translation.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
Localisation notes grouped by language, format, and cultural risk.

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
| `[SOURCE_TEXT]` | source text, with exact names, dates, and numbers where relevant |
| `[TARGET_MARKET_AND_LANGUAGE]` | target market and language, with exact names, dates, and numbers where relevant |

## Expected output

Localisation notes grouped by language, format, and cultural risk.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
