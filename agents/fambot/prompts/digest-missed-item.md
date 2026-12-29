# Digest Missed Item Report

[Fambot overview](../README.md) | [Prompts index](README.md)

> Original ready-to-copy text reply or question for Fambot. Parents can reply to the evening plan by text with questions; anything beyond documented behaviour is NOT VERIFIED, so judge the answer against the source email or calendar.

## Situation
Reporting a miss.

## Copy and send
```text
You missed [item] from [sender] on [date]. It required [action] by [deadline]. Please include items like this in future plans.
```

## Variables
| Placeholder | Meaning |
|---|---|
| `[item]` | Replace with your family's item |
| `[sender]` | Replace with your family's sender |
| `[date]` | Replace with your family's date |
| `[action]` | Replace with your family's action |
| `[deadline]` | Replace with your family's deadline |

## Why this wording
It asks for dated, child-specific items and the source behind them, which matches what Fambot documents: extraction from school email, key dates, tomorrow and week-ahead views, and schedule-change detection. It does not ask Fambot to send email, sign, pay, or edit the calendar without permission, because its documented posture is read-and-organise.

## Follow-up
Log whether the same kind of item is missed again.

## Do not
- Do not paste passwords, one-time codes, or full payment details into any chat.
- Do not treat a confident answer as proof for a high-stakes deadline; verify in the source message.
- Do not assume a feature exists because the prompt is phrased politely; unconfirmed capability stays NOT VERIFIED.

---
*Unofficial community reference for Fambot (beta), original writing under the repository MIT licence. Documented capabilities are vendor claims checked 2026-12-25; anything unconfirmed is marked NOT VERIFIED. Fambot states it does not send email or edit calendars without permission — the parent always sends, signs, pays, and confirms.*

## Copy-ready prompt

```text
Help me with digest missed item.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
