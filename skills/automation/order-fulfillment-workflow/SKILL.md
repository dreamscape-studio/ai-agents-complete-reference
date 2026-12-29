---
name: order-fulfillment-workflow
description: "Use when automating order steps from payment to shipping notification."
license: MIT
---

# Order Fulfillment Workflow

## When to use

Orders need consistent picking, packing, and updates.

## Inputs

- Sales channels
- Inventory system
- Shipping carriers
- Notification templates

## Steps

1. Confirm payment before releasing orders to picking
2. Generate pick lists grouped by location
3. Print labels and update tracking automatically
4. Notify customers at shipped and delivered milestones
5. Flag exceptions: stock-outs, address issues, delays

## Output

Fulfillment flow with exception flags and customer updates.

## Quality checks

- No order ships unpaid
- Tracking reaches customers automatically
- Exceptions flagged same day

## Limits

- Customer addresses are personal data
- Restrict access
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
