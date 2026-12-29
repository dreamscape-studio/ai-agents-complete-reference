# Automation recipes

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Automation recipes are small, named, repeatable workflows: a trigger, a few steps, a check, and a report. Naming and documenting them (inputs, outputs, failure behaviour) turns one-off cleverness into infrastructure you can trust and debug.

## What you can ask

- "Design a recipe: every Monday, summarise new files in this folder and message me the list."
- "Automate invoice reminders: 3 days before due, on due date, 7 days after, with templates."
- "Create a recipe that backs up these documents weekly and verifies checksums."
- "Watch this page for price changes and alert me only below my threshold."
- "Turn my weekly report process into a recipe with inputs, steps, and a final check."
- "List my automations and flag any that have not run or have failed recently."

## How it works

- Start manual, then automate the proven steps; keep a human check at money and sending steps.
- Every recipe needs failure behaviour: retry, alert, or stop safely.
- Log runs with timestamps so silent failures surface.

## Limits and approvals

- Automations with account access need least-privilege permissions.
- Rate limits and platform terms apply to automated actions.
- A wrong automation repeats its mistake at scale; test on small inputs first.

## Tips

- Name recipes by outcome, not by tool.
- Review automations quarterly; delete the obsolete.
- Keep one page documenting every active recipe.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
