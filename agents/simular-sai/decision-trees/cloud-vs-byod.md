# Decision tree: cloud computer or BYOD?

[Simular Sai overview](../README.md) | [decision-trees index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Question
Choose where Sai runs for a given workflow.

## Walk the tree
1. Needs Mac-only software or local files -> BYOD Mac.
2. Must run with laptop closed or overnight -> cloud.
3. Needs logged-in desktop app on your PC -> BYOD Windows.
4. Parallel batch -> cloud fleet within plan limit.
5. Sensitive personal sessions involved -> separate cloud machine with least-privilege accounts.

## Default when unsure
Choose the option that keeps a human approval before anything irreversible and keeps trust zones on separate machines: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. Revisit after one watched run with measured credits and a correct artifact; decisions made on vendor claims alone stay provisional.
