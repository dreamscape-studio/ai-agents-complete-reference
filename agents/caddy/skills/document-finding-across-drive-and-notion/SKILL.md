---
name: caddy-document-finding-across-drive-and-notion
description: Document finding across Drive and Notion with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Document finding across Drive and Notion

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

You know a doc exists, not where is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have distinguishing detail, not just a keyword ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review the link plus the one line that matters.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against surfacing an outdated version as the current one. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to the link plus the one line that matters and confirm it matches the source material.

## Worked example

Concrete case: a folder missing two documents — a bank interest certificate and a childcare invoice — with a filing deadline of 31 March. The request that works here is one complete message, not a drip of corrections:

> "Task: Document finding across Drive and Notion. Details: Start in your private Caddy thread unless everyone affected is in the group. Have distinguishing detail, not; connect a tool only if the task truly needs its data. Concrete situation: a folder missing two documents — a bank interest certificate and a childcare invoice — with a filing deadline of 31 March. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: review the link plus the one line that matters. The finished artefact you should be holding is: You can point to the link plus the one line that matters and confirm it matches the source material. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — guard against surfacing an outdated version as the current one. Beta behaviour varies; verify the first few runs against the source.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A document is 'found' by keyword but is the wrong version, year or person, and the error surfaces at filing time.** Recovery: identify documents by distinguishing detail (date, amount, reference), and open the file before relying on it.
- **Amounts or dates are misread from a photo and entered into a sheet as fact.** Recovery: check amount, merchant and date against the image before approving the entry; mark unreadable fields instead of guessing.
- **The only copy of a critical document lives in a chat thread or one person's phone.** Recovery: file originals in a known location with a backup, and record locations where the household can find them.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: You can point to the link plus the one line that matters and confirm it matches the source material.
- [ ] Every constraint in the request (Start in your private Caddy thread unless everyone affected is in the group. Have distinguishing detail, not; connect a tool only if the task truly needs its data) is visibly respected in the result, not just acknowledged.
- [ ] The document opened is the right version, year and person.
- [ ] Extracted amounts and dates match the image or original exactly.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Identity documents, full account numbers and signed contracts are not sent through chat threads.
- Document locations are shared with household members who need them, not broadcast.
- Retention and deletion mechanics that are undocumented are NOT VERIFIED; keep your own copies of anything critical.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: files and document finding across connected tools such as Drive and Notion. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
