# Decision tree: Skill or longer brief?

[Simular Sai overview](../README.md) | [decision-trees index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Question
Decide what belongs in a reusable Skill.

## Walk the tree
1. Rule applies across many tasks -> Skill.
2. One task's sources/destination -> brief.
3. Correction made twice -> Skill edit.
4. Team must share the method -> Skill.
5. Secret or credential -> neither, use secrets manager and approval-gated sign-in.

## Default when unsure
Choose the option that keeps a human approval before anything irreversible and keeps trust zones on separate machines: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. Revisit after one watched run with measured credits and a correct artifact; decisions made on vendor claims alone stay provisional.
