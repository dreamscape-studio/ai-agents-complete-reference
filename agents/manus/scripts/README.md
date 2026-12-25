# Manus scripts

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

20 safe, standard-library-only Python scripts supporting
Manus work: credit estimation and ledgers, brief building, source and citation
checks, connector and automation audits, and local link/title checks. None
uses the network; none writes files unless you redirect its output. Every
script runs with demo data when given no arguments and documents itself with
`--help`. Credit figures are user-calibrated estimates, never official prices.

- [Credit estimator](credit_estimator.py) - Estimate a task's credit range from user-supplied base rates. No official per-task price is assumed; rates are yours to calibrate from past runs. Run: `python3 credit_estimator.py --help`
- [Brief builder](brief_builder.py) - Build a long-run delegation brief in Markdown from command-line fields. Run: `python3 brief_builder.py --help`
- [Credit ledger](credit_ledger.py) - Summarise a CSV credit ledger by deliverable, including abandoned runs in unit cost. Run: `python3 credit_ledger.py --help`
- [Burn rate projector](burn_rate.py) - Project final credit spend from burn so far and warn against the ceiling. Run: `python3 burn_rate.py --help`
- [Research lane map](lane_map.py) - Print a Wide Research lane map table and flag duplicate lanes. Run: `python3 lane_map.py --help`
- [Source table checker](source_table_check.py) - Check a CSV source table for missing dates, links or verdicts. Run: `python3 source_table_check.py --help`
- [Citation sampler](citation_sample.py) - Draw a reproducible random sample of citations for manual verification. Run: `python3 citation_sample.py --help`
- [Numbers checker](numbers_check.py) - Recompute percentages and growth rates from stated bases. Run: `python3 numbers_check.py --help`
- [Acceptance record builder](acceptance_record.py) - Turn criteria into a pass/fail/not-run acceptance record. Run: `python3 acceptance_record.py --help`
- [Revision list builder](revision_list.py) - Format revision points as a numbered one-pass revision brief. Run: `python3 revision_list.py --help`
- [Connector register checker](connector_register_check.py) - Flag register entries missing revocation paths or stale reviews. Run: `python3 connector_register_check.py --help`
- [Automation auditor](automation_audit.py) - Judge automations by last useful output age from a CSV register. Run: `python3 automation_audit.py --help`
- [Permission map builder](permission_map.py) - Build a desktop permission map and detect read/write/exclude conflicts. Run: `python3 permission_map.py --help`
- [Parallel task board checker](task_board.py) - Detect output-file collisions across parallel Manus tasks. Run: `python3 task_board.py --help`
- [Deliverable spec builder](deliverable_spec.py) - Print a measurable deliverable specification. Run: `python3 deliverable_spec.py --help`
- [Checkpoint schedule builder](checkpoint_schedule.py) - Place approval gates before irreversible actions in a stage list. Run: `python3 checkpoint_schedule.py --help`
- [Redaction scanner](redaction_scan.py) - Count email-like and long-number patterns in text before it enters a cloud sandbox; matches are masked. Run: `python3 redaction_scan.py --help`
- [Local Markdown link checker](link_check_local.py) - Verify relative Markdown links inside a directory resolve to real files. No network use. Run: `python3 link_check_local.py --help`
- [Duplicate title finder](duplicate_titles.py) - Find duplicate Markdown H1 titles across a directory. Run: `python3 duplicate_titles.py --help`
- [Exit inventory builder](exit_inventory.py) - Print an exit-readiness inventory with outside-copy and revocation columns. Run: `python3 exit_inventory.py --help`

## Related

- [Manus overview](../README.md)
