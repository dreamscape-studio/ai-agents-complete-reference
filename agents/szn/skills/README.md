# szn — skills library

[szn overview](../README.md)

Procedures for evaluating and safely operating szn as a messaging-first representative.

> Grounding: szn is documented as an early-preview / invitation-gated, messaging-first assistant (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25; treat every unconfirmed capability below as conditional on it being available in your account.

## Index (80 items)

- [Check invite eligibility before planning around szn](invite-eligibility-check/SKILL.md) — Decide whether early-preview access is real for you before redesigning routines around it
- [Handle an access code without leaking it](access-code-handling/SKILL.md) — Use an invitation/access code once, privately, with a record of where it came from
- [Set up the first szn thread safely](first-thread-setup/SKILL.md) — Establish identity, scope and approval rules in the opening exchange
- [Disclose szn identity to recipients](identity-disclosure-to-recipients/SKILL.md) — Make sure people and businesses know a representative is contacting them
- [Map per-channel consent controls](per-channel-consent-mapping/SKILL.md) — Turn documented per-channel consent for email, calls and texts into an explicit personal policy
- [Brief an outbound business call](outbound-call-briefing/SKILL.md) — Delegate a phone call with a script boundary and an evidence requirement
- [Brief an outbound email](outbound-email-briefing/SKILL.md) — Have szn email from its own address without creating commitments you did not approve
- [Brief an outbound text](outbound-text-briefing/SKILL.md) — Use texting for short coordination without spamming recipients
- [Respect STOP and opt-outs immediately](stop-opt-out-respect/SKILL.md) — Treat any opt-out as a hard stop across the task, not a negotiation
- [Delegate scheduling without double-booking](scheduling-delegation/SKILL.md) — Hand over appointment-finding while keeping final confirmation with you
- [Review calendar conflicts szn flags](calendar-conflict-review/SKILL.md) — Use szn to surface clashes while you decide the trade-off
- [Coordinate a group plan by text](group-plan-coordination/SKILL.md) — Let szn poll a group and converge on a plan without social damage
- [Brief trip planning from one thread](trip-planning-brief/SKILL.md) — Get comparable trip options before any booking step
- [Run a booking approval gate](booking-approval-gate/SKILL.md) — Ensure no reservation is confirmed without your explicit yes
- [Run a purchase approval gate](purchase-approval-gate/SKILL.md) — Separate comparing options from spending money
- [Demand price-comparison evidence](price-comparison-evidence/SKILL.md) — Make web comparison auditable instead of a confident summary
- [Design a monitoring watch](monitoring-watch-design/SKILL.md) — Ask szn to watch for change without noisy no-news messages
- [Set a follow-up cadence](follow-up-cadence/SKILL.md) — Chase replies politely with a finite number of attempts
- [Delegate by voice note carefully](voice-note-delegation/SKILL.md) — Use voice input without losing precision on names, numbers and dates
- [Send photos to szn without leaking context](photo-input-hygiene/SKILL.md) — Share an image for a task while controlling metadata and background detail
- [Forward email for triage safely](forwarded-email-triage/SKILL.md) — Use forwarded email as input without forwarding your whole inbox
- [Scope a Google account connection](google-account-scoping/SKILL.md) — Connect Google access within granted permissions, narrowly and reversibly
- [Apply least privilege to every connection](least-privilege-connection/SKILL.md) — Connect one account at a time, least sensitive first
- [Manage retention and deletion](retention-and-deletion/SKILL.md) — Act on the documented rule that task history is retained until deletion
- [Review call recordings and transcripts](call-recording-review/SKILL.md) — Check what szn actually said on your behalf
- [Verify a transcript before acting on it](transcript-verification/SKILL.md) — Treat transcripts as claims to check, not ground truth
- [Check confirmation evidence independently](confirmation-evidence-check/SKILL.md) — Prove a booking or purchase exists outside szn's summary
- [Design a spending ceiling for preview use](spending-ceiling-design/SKILL.md) — Cap total exposure while pricing is unpublished
- [Budget when pricing is NOT VERIFIED](unknown-pricing-budgeting/SKILL.md) — Plan adoption without assuming free means free forever
- [Verify country eligibility](country-eligibility-verification/SKILL.md) — Avoid building on a service that may not serve your country
- [Assess iMessage platform risk](imessage-platform-risk-assessment/SKILL.md) — Price in the risk that the primary surface depends on a platform with no public agent API
- [Plan a fallback channel](fallback-channel-planning/SKILL.md) — Know how you act when the thread, app or service is unavailable
- [Set quiet hours and contact windows](quiet-hours-rules/SKILL.md) — Stop an always-on representative from messaging at the wrong time
- [Design escalation rules](escalation-rule-design/SKILL.md) — Tell szn exactly when to stop and ask instead of improvising
- [Defend against third-party instructions](prompt-injection-defense/SKILL.md) — Keep email, webpages and messages szn reads from becoming orders
- [Check recipient consent before outreach](recipient-consent-check/SKILL.md) — Confirm the person or business may appropriately be contacted
- [Call businesses at sane hours](business-hours-calling/SKILL.md) — Schedule outbound calls when a human can actually help
- [Clarify every timezone](timezone-clarification/SKILL.md) — Prevent the classic agent error of a correct time in the wrong zone
- [Repair an ambiguous instruction](ambiguous-instruction-repair/SKILL.md) — Fix a vague request before szn acts on the wrong reading
- [Audit remembered preferences](memory-preference-audit/SKILL.md) — Keep what szn remembers about you accurate and minimal
- [Run an export drill](task-history-export-drill/SKILL.md) — Learn what you can take with you before you depend on the service
- [Rehearse account deletion](account-deletion-drill/SKILL.md) — Understand the exit before deepening access
- [Respond to an agent incident](incident-response/SKILL.md) — Stop harm first, then diagnose
- [Revoke Google access cleanly](revoking-google-access/SKILL.md) — Remove a connection and prove it is gone
- [Run a weekly accountability review](weekly-accountability-review/SKILL.md) — Spend ten minutes a week keeping a representative honest
- [Run a monthly value review](monthly-value-review/SKILL.md) — Decide keep, downgrade or leave on evidence
- [Track preview changes yourself](preview-change-tracking/SKILL.md) — Detect silent changes when no changelog or status page was found
- [Verify a marketing claim](claim-verification/SKILL.md) — Test claims such as a dedicated model per customer before repeating them
- [Triangulate szn sources](source-triangulation/SKILL.md) — Separate official, secondary and rumour when documentation is sparse
- [Design a low-stakes pilot](low-stakes-pilot-design/SKILL.md) — Earn trust with tasks whose failure costs almost nothing
- [Climb a graduated trust ladder](graduated-trust-ladder/SKILL.md) — Widen authority in named steps, each earned
- [Set representative tone](representative-tone-setting/SKILL.md) — Make szn sound like a competent representative, not a caricature of you
- [Minimise sensitive data in the thread](sensitive-data-minimisation/SKILL.md) — Share the least data that lets the task succeed
- [Keep secrets out of the thread](secrets-never-in-thread/SKILL.md) — Never put passwords, codes or full card numbers in chat
- [Design unambiguous approval messages](approval-message-design/SKILL.md) — Make yes mean one named action at one named price
- [Set refusal and stop conditions](refusal-and-stop-conditions/SKILL.md) — Decide in advance what szn must refuse or stop on
- [Prevent duplicate tasks](duplicate-task-prevention/SKILL.md) — Avoid double calls, double bookings and double sends
- [Design deadlines and reminders](deadline-and-reminder-design/SKILL.md) — Make time-bound delegation report before it is too late
- [Prepare vendor questions](vendor-question-preparation/SKILL.md) — Ask the maker the questions documentation does not answer
- [Stay exit-ready](exit-and-shutdown-readiness/SKILL.md) — Be able to leave or survive a shutdown in an afternoon

## Expansion additions (20 new, 80 total)

- [Negotiate appointment windows without overcommitting](negotiating-appointment-windows/SKILL.md) — A business offers times that clash with your real availability
- [Compare cancellation terms before booking](comparing-cancellation-terms/SKILL.md) — Two similar options differ mainly in cancellation pain
- [Verify a business identity before szn calls](verifying-business-identity/SKILL.md) — Scam and lookalike businesses harvest details from callers
- [Handle voicemail outcomes from szn calls](handling-voicemail-outcomes/SKILL.md) — A call ends in voicemail and the task stalls
- [Manage callback numbers across szn tasks](managing-callback-numbers/SKILL.md) — Businesses must call back a number that reaches a decision-maker
- [Split multi-recipient tasks into safe parts](splitting-multi-recipient-tasks/SKILL.md) — One ask touches several recipients with different consent
- [Set task expiry so stale delegation dies](setting-task-expiry/SKILL.md) — An old instruction executes after circumstances changed
- [Read quote fine print through szn](reading-quote-fine-print/SKILL.md) — Exclusions hide in quote footnotes and call summaries
- [Confirm venue accessibility before booking](confirming-venue-accessibility/SKILL.md) — A guest's access needs decide whether a venue works
- [Coordinate interpreter needs for appointments](coordinating-interpreter-needs/SKILL.md) — An appointment needs language support booked in advance
- [Manage waitlists without missing the offer](managing-waitlists-szn/SKILL.md) — A waitlist offer expires in hours and arrives by phone or text
- [Handle partial refunds and credits through szn](handling-partial-refunds/SKILL.md) — A business offers part-refund or credit instead of full refund
- [Escalate to human support at the maker](escalating-to-human-support/SKILL.md) — Szn behaviour is wrong and the thread cannot fix it
- [Document verbal agreements made by szn](documenting-verbal-agreements/SKILL.md) — A phone promise is worthless without a record
- [Rotate contact channels when one fails](rotating-contact-channels/SKILL.md) — Email is ignored, calls are refused, or texts are blocked
- [Pause all delegation for holidays or illness](pausing-all-delegation/SKILL.md) — You cannot approve anything for a week and tasks must wait
- [Onboard a household member to shared szn use](onboarding-household-member/SKILL.md) — Two people delegating through one representative needs rules
- [Review how szn name is used with recipients](reviewing-representative-name-use/SKILL.md) — Recipients should recognise the representative consistently
- [Set per-task data expiry for sensitive tasks](per-task-data-expiry/SKILL.md) — A sensitive task's details should not live forever
- [Audit monitoring noise and retune watches](auditing-monitoring-noise/SKILL.md) — Alerts outnumber actions and attention is draining
