# Fyxer — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Fyxer or Fyxer AI Limited. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording, MIT licence; product names belong to their owners.


## The human send gate
Fyxer's pricing FAQ and security page state it drafts replies and meeting follow-ups but never sends email on your behalf. Keep it that way in your own process: no auto-forward rules, no sending drafts unread, and extra care where a draft touches money, deadlines, legal positions, or health data.

## Meeting consent
Official pages say participants are notified before the notetaker joins, it will not join if they decline, the host can admit/remove it, and recordings/transcripts/summaries are private by default to the calendar-event owner unless shared. Recording-consent law varies by place and sector; your obligation is not discharged by the tool's notice. Agree wording with clients and honour removal requests immediately.

## Certifications and controls (vendor-stated)
Fyxer states SOC 2 Type II and ISO/IEC 27001 certification and GDPR compliance, with HIPAA available under a signed BAA for Enterprise. Pricing table: SSO, SCIM, audit logs, retention rules, regional storage (EU/UK/US), and private cloud are Enterprise features; admin control of shared-content viewing starts at Team. Encryption in transit and at rest is stated; AES-256 is named on the information page. Verify current certificates in the Trust Center (trust.fyxer.ai) during procurement; certificate scope/dates are NOT VERIFIED here.

## Training and data use — read carefully
Consistent official statements: data is never sold, and third-party AI providers cannot use your data to train their models. Fyxer's own model training is opt-out: the pricing FAQ says you can opt out of Fyxer's own model training at any time. The help-centre security article says Fyxer trains its own private models to improve drafting, sorting, and transcription, keeps its own copies of emails for 12 months then deletes them, and allows tightly controlled staff access in limited cases (faults, security incidents, suspected misuse, your requests).
Some marketing/industry pages say email content is not stored after draft generation. That sits uneasily beside the help centre's 12-month copies statement. Treat the help centre/terms as authoritative, ask Fyxer to reconcile the wording in writing for regulated work, and mark the marketing claim NOT VERIFIED. Exact retention for recordings, transcripts, chat, and Spaces, deletion timelines after account closure, and sub-processor list are NOT VERIFIED from pages fetched for this check.

## Team privacy boundary
Per help-centre articles, teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited; there is no shared inbox view. The risk surface is therefore what you share: Spaces, shared follow-ups, Slack/Teams answers, and Viewer invitations. Review membership weekly and revoke promptly.

## Practical rules
- Connect the least sensitive inbox first; expand after a security review.
- Opt out of own-model training if your client contracts require it, and record the setting.
- Never put secrets, passwords, or payment details in chat prompts or Flow instructions.
- Treat chat answers as retrieval, not truth: open the source thread before acting.
- On exit, delete the account per help-centre guidance and confirm labels/folders revert as the FAQ describes; verify in your mailbox rather than assuming.
