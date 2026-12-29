---
name: skill-creator
description: "Turn a repeated way of working into a reusable skill: capture the trigger, the steps, the limits, and a test that proves the skill actually helps."
license: MIT
---

# Skill Creator

Original wording of a well-known method; no third-party text copied.

## When to use
- The same instructions are being re-explained to agents or people for the third time.
- A workflow worked well once and should work the same way every time.
- Not for: one-off tasks, or freezing a process that is still changing weekly.

## Steps
1. **Name the trigger.** When should this skill fire, in words a router can match, and when must it not fire?
2. **Extract the real steps.** From an actual successful run, not an ideal: inputs, steps in order, outputs, and the checks between steps.
3. **Write the limits.** Failure modes, costs, what the skill does not do, and when to escalate to a human.
4. **Keep it original and licensed.** Your own wording; if adapted from a source, record source and licence, and respect both.
5. **Test it cold.** Give the skill to a fresh agent or person on a real task; where they stumble is where the skill is unclear. Revise once from that evidence.

## Output
Skill file: name, trigger description, steps, outputs, limits, licence/source note, and cold-test result with the revision it caused.

## Limits
- A skill nobody triggers is documentation; a skill that triggers wrongly is a hazard — test both directions.
- Skills rot as tools change; date them and re-test on a schedule.
