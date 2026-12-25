---
name: medical-supply-inventory-clinic
description: Manage clinic consumables inventory with par levels, expiry checks, and ordering.
license: MIT
---

# Medical Clinic Supply Inventory

Category: professions / medical-admin

## When to use
Clinical supplies run out or expire on shelves.

## Inputs
- Stock list
- usage rates
- supplier catalogues

## Steps
1. Set par levels from actual weekly usage per room, not guesswork
2. Rotate stock first-expiry-first-out and pull expired items into quarantine monthly
3. Count high-value and controlled items on the schedule policy requires, with two-person checks where mandated
4. Order against framework suppliers, checking pack sizes against storage space
5. Track backorders and approved substitutes, alerting clinicians before a substitute reaches a procedure room
6. Report waste from expiry quarterly to adjust par levels down where needed

## Outputs
Inventory counts, order list, expiry quarantine log, and waste report.

## Limits and pitfalls
Substitutes for clinical items need clinical approval. Controlled-drug storage and counts follow strict legal requirements.
