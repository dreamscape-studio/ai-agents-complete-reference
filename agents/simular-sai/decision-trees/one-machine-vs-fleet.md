# Decision tree: one machine or a fleet?

[Simular Sai overview](../README.md) | [decision-trees index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Question
Split work across machines for isolation or parallelism.

## Walk the tree
1. Single trust zone and sequential work -> one machine.
2. Personal vs finance vs sales accounts -> separate machines.
3. Independent batch items with deadline pressure -> parallel fleet.
4. Plan simultaneous limit reached -> queue or upgrade.
5. Approval bottleneck -> fix approver capacity before adding machines.

## Default when unsure
Choose the option that keeps a human approval before anything irreversible and keeps trust zones on separate machines: anything that leaves the machine (message, payment, post, file share) is draft-only until approved in the app or by iMessage/SMS/Telegram. Revisit after one watched run with measured credits and a correct artifact; decisions made on vendor claims alone stay provisional.
