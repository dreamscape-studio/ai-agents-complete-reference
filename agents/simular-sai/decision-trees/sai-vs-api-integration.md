# Decision tree: Sai GUI or direct API?

[Simular Sai overview](../README.md) | [decision-trees index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Question
When a stable API exists, GUI operation may be the expensive path.

## Walk the tree
1. Stable public API covers the whole job -> integrate directly.
2. Job spans several apps/portals -> Sai.
3. No API or legacy desktop app -> Sai.
4. High-volume deterministic transactions -> API/RPA-style code.
5. Mixed -> API for data, Sai for the GUI remainder.

## Default when unsure
Choose the option that keeps a human approval before anything irreversible and keeps trust zones on separate machines: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. Revisit after one watched run with measured credits and a correct artifact; decisions made on vendor claims alone stay provisional.
