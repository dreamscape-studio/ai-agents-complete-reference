---
name: price-monitoring-alerts
description: "Use when tracking product prices and alerting on drops or stock returns."
license: MIT
---

# Price Monitoring Alerts

## When to use

Purchases wait for a better price or availability.

## Inputs

- Products and retailers
- Target prices
- Check frequency
- Alert channel

## Steps

1. Record current prices and target thresholds
2. Use official alerts or APIs where retailers offer them
3. Check at reasonable intervals respecting site terms
4. Alert with price, retailer, and link in one message
5. Expire alerts after purchase or a set date

## Output

Price alerts with thresholds and expiry.

## Quality checks

- Alerts include price and direct link
- Check frequency respects site terms
- Alerts stop after purchase

## Limits

- Scraping may breach site terms
- Prefer official price alerts
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
