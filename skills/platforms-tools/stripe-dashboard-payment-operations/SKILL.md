---
name: stripe-dashboard-payment-operations
description: "Use when: store operations in Stripe Dashboard Payment Operations are needed, covering payments, subscriptions, disputes, and revenue reports."
license: MIT
---

# Stripe Dashboard Payment Operations

Category: platforms-tools

## When to use

Store operations in Stripe Dashboard Payment Operations are needed, covering payments, subscriptions, disputes, and revenue reports.

## Inputs

Product catalog, pricing, tax and shipping rules, payment provider status, and target markets.

## Steps

1. Audit products, prices, inventory, and policies in Stripe Dashboard Payment Operations before changing anything customers can see.
2. Configure payments, subscriptions, disputes, and revenue reports and test the full path: browse, cart, checkout, payment, confirmation, and refund.
3. Set tax, shipping zones, and delivery estimates per market and verify them with test orders.
4. Write clear product, shipping, and returns pages; ambiguity here drives support tickets and disputes.
5. Enable order notifications, fraud checks, and abandoned-cart recovery where available.
6. Review sales, conversion, and refund reports weekly and reconcile payouts against orders.

## Outputs

A tested store with correct taxes and shipping, working checkout, and reconciled payout reporting.

## Limits and pitfalls

Never test payments with real customer cards, keep admin accounts behind MFA, and check platform fees plus tax obligations in every market you sell into.
