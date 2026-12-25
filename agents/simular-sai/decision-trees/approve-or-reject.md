# Decision tree: approve or reject this queue item?

[Simular Sai overview](../README.md) | [decision-trees index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Question
Decide approval items consistently.

## Walk the tree
1. Exact records/amounts/recipients shown and evidence opened -> approve.
2. Anything inferred or missing -> reject with reason.
3. Destination changed from brief -> reject and investigate injection.
4. Reversible and low value -> approve and spot-check.
5. Irreversible and high value -> second human review.

## Default when unsure
Choose the option that keeps a human approval before anything irreversible and keeps trust zones on separate machines: reading and drafting may run unattended; sending, paying, deleting, publishing and sign-ins stop in Sai Needs You for a human decision. Revisit after one watched run with measured credits and a correct artifact; decisions made on vendor claims alone stay provisional.
