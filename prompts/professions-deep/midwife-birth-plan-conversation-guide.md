# Midwife Birth Plan Conversation Guide

**Category:** Professions Deep

## Purpose

Help an expectant parent record preferences while keeping safety options open.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a conversation guide for discussing a birth plan with [PARENT_SITUATION] planning birth at [BIRTH_SETTING]. Cover pain relief options in general terms, monitoring, who is present, feeding intentions, and how preferences change if transfer or intervention is advised.

How to work:
1. Restate the professional task, the person it serves, and what must not be assumed.
2. Work only from the facts provided, separating fact, judgement, and unknowns.
3. End with next actions, owners where relevant, and anything needing a qualified professional.

Output format:
A preference record with if-then branches and questions to confirm.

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
| `[PARENT_SITUATION]` | parent situation, with exact names, dates, and numbers where relevant |
| `[BIRTH_SETTING]` | birth setting, with exact names, dates, and numbers where relevant |

## Expected output

A preference record with if-then branches and questions to confirm.

## Tips and variants

- Paste the real notes or documents; the prompt works far better on specifics than summaries.
- Variant: ask for a one-page version for the client and a detailed version for the file.
