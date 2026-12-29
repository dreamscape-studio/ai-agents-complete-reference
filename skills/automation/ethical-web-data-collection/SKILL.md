---
name: ethical-web-data-collection
description: "Use when collecting public web data within site terms, robots rules, and rate limits."
license: MIT
---

# Ethical Web Data Collection

## When to use

Research or monitoring needs structured public data.

## Inputs

- Target sites and data needed
- Site terms and robots.txt
- Official APIs available
- Collection frequency

## Steps

1. Check for an official API or data export first
2. Read terms and robots rules and obey them
3. Rate-limit requests and identify your agent honestly
4. Collect only fields the project needs
5. Store source URLs and collection dates with the data

## Output

A compliant collection plan with rate limits and provenance.

## Quality checks

- API used where available
- Terms and robots obeyed
- Provenance stored with data

## Limits

- Personal data collection triggers privacy law
- Avoid it unless lawful and necessary
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
