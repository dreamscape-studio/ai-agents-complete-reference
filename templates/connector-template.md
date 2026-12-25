# Connector: <service name>

## Purpose
What this connector lets the agent do, in one paragraph.

## Official API
- Base URL / documentation link (official only):
- Auth method: (key/OAuth — stored in the secure vault, never in files or chat)
- Rate limits and terms constraints:

## Operations
| Operation | Read/Write | Needs approval | Notes |
|---|---|---|---|
| list_items | read | no | |
| create_item | write | yes | show exact payload before sending |

## Safety rules
- Writes, sends, publishes, and payments require explicit user approval.
- Never log or print credentials.
- Respect the service's terms; no unofficial endpoints.

## Test log
| Date | Operation | Result | Evidence |
|---|---|---|---|
