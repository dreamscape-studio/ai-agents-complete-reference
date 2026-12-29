---
name: checkout-flow-design
description: "Use when designing an e-commerce checkout that minimises abandonment and errors."
license: MIT
---

# Checkout Flow Design

## When to use

An online store needs cart-to-confirmation flow design.

## Inputs

- Products and delivery options
- Payment methods
- Account or guest checkout policy
- Taxes and shipping rules

## Steps

1. Show total cost including shipping as early as possible
2. Offer guest checkout unless accounts are essential
3. Keep steps to the minimum and show progress
4. Make address and payment errors recoverable without data loss
5. Design confirmation with order number and next steps

## Output

A checkout flow design with states and error handling.

## Quality checks

- Total price never surprises at the last step
- Back button never loses entered data
- Confirmation states what happens next

## Limits

- Payment handling must use compliant providers
- Never design card storage
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
