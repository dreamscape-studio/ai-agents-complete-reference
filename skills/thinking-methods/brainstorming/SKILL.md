---
name: brainstorming
description: For any new feature or change, explore intent, generate real alternatives, and get an approved design before writing production code.
license: MIT
---

# Brainstorming — Design Before Building

Original wording of a well-known method; no third-party text copied.

## When to use
- New features, behavior changes, or anything where building the wrong thing is the main risk.
- When the first idea in the room is about to become the implementation by default.
- Not for: bug fixes with a known cause, or trivial mechanical edits.

## Steps
1. **Understand intent first.** What problem, for whom, and how success will be recognized. Ask until the why is solid.
2. **Generate at least three approaches.** Including the smallest possible version and, where honest, doing nothing.
3. **Compare on stated criteria.** Effort, risk, reversibility, fit with existing structure. Name each approach's worst weakness.
4. **Present the design in sections.** Behavior, data, interfaces, failure handling, testing — approval per section, not one giant reveal.
5. **Write it down, then build.** Approved design becomes the reference; deviations during building are recorded against it.

## Output
Approved design note: intent, alternatives compared, chosen approach with weaknesses named, sectioned design, open questions.

## Limits
- Design approval is not a contract against learning; new evidence during building reopens the design explicitly.
- Timebox exploration; a good design this week beats a perfect one next month.
