# Playbook: Error Recovery (Doti)

[All Doti playbooks](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25.

## Purpose
When Doti does the wrong thing.

## Steps
1. Identify what executed at the destination, not from the report.
2. Stop retries until status is certain.
3. Reverse via provider where possible; message recipients yourself.
4. Correct memory and pending tasks that used the wrong fact.
5. Log the error and redesign the gate that allowed it.

## Rule
Errors are gate-design data, not just bad luck.
