# Systematic Search Strategy

**Category:** Research

## Purpose

Search a literature base reproducibly and completely.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Design a systematic search strategy for [QUESTION]. Provide databases or sources to search, exact search strings with synonyms and Boolean logic for each, inclusion and exclusion criteria, screening steps, and how to record decisions so another researcher could reproduce the search. Note language and date limits and their bias risk. Databases and sources I can access: [DATABASES_AVAILABLE].

How to work:
1. Separate verified facts, estimates, and opinions, and label each.
2. Name sources with dates, and flag anything you cannot verify instead of guessing.
3. State what evidence would change the conclusion.

Output format:
A reproducible search protocol with strings, criteria, and logging steps.

Quality checks before you finish:
- Claims are proportional to the strength of the evidence behind them.
- Contrary evidence and missing perspectives are included, not hidden.
- Numbers carry their source, date, and population.

Constraints:
- Do not fabricate citations, quotations, or statistics; mark unverifiable items clearly.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[QUESTION]` | the review question |
| `[DATABASES_AVAILABLE]` | library and database access you have |

## Expected output

A reproducible search protocol with strings, criteria, and logging steps.

## Tips and variants

- Pilot the string on papers you already know must be included.
- Variant: narrow the scope (one region, one period, one population) when answers come back too broad to use.
