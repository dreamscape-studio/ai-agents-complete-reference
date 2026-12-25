# The Software Team That Deleted Code

[← Case studies index](README.md)

> **Fictional educational case study.** The organisation, people, and figures in this study are invented for teaching purposes. Any resemblance to real organisations is coincidental; the decision patterns are the lesson.

## Context

PayBridge, a fictional payments firm, maintained 400,000 lines of code, much of it for discontinued products.

## Problem

Every change required regression testing across dead features, slowing delivery and frightening new engineers.

## Decision

A quarter-long deletion project removed a third of the codebase behind feature flags, with tests proving behaviour unchanged.

## Result

Build times halved, onboarding shortened, and defect rates fell despite fewer total tests.

## Lessons

- Deletion is a feature with compounding returns
- Dead code taxes every future change
- Prove safety with tests, then delete boldly

## Discussion questions

1. What evidence would you have gathered before deciding?
2. What could have made this decision fail in a different setting?
3. Which lesson transfers to your own work, and how would you test it cheaply?
