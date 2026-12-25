# API key hygiene checklist

[Simular Sai overview](../README.md) | [checklists index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Scope
Handle Sai API keys safely.

## Checklist
- [ ] Key created once and stored in secrets manager
- [ ] Never in prompts/Skills/repos
- [ ] Scoped per environment
- [ ] Rotation owner
- [ ] Usage monitored
- [ ] Machine choice is deliberate: its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work
- [ ] Approval boundary is written in the brief: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status
- [ ] Evidence rule is set: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing
- [ ] Credit budget for the run/routine is noted and will be compared with actual usage
- [ ] Pause/stop procedure is known before the run starts, not discovered during it

## Sign-off
Owner, date, machine, artifact link, defects found, brief/Skill edits made. A checklist without the artifact link is an opinion, not a record.
