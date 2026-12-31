# 04 — Connectors

## What is a connector?
Where offered on your account, an official link between your agent and a service or account: email, calendar, cloud files, documents, stores, music, social networks, work tools. With a connector, the agent reads your real data and takes actions with your approval instead of guessing.

## Common types
- Communication: email, calendar, messages.
- Files and knowledge: cloud storage, documents, notes.
- Life: shopping and stores, travel, restaurants, music, health.
- Work: code repositories, project management, payments and online stores.
- Devices and smart home.

## Safe-use rules
1. Connect only what you actually need, and disconnect what you do not use.
2. Reading is not acting: sending, publishing, and paying need explicit approval each time, unless you grant a specific allowance.
3. Verify which account is connected before relying on its data, especially with multiple accounts.
4. Credentials live in the secure vault, not in chat or files.
5. Review each connector's permissions periodically.

## Custom connectors
If your service is not available, a connector can be built through its official API, with the key kept in the secure vault and the allowed operations documented. Starting template: [templates/connector-template.md](../templates/connector-template.md). Do not use unofficial interfaces that violate a service's terms, and never share your keys with anyone.

Guide checked 2026-12-31. Unofficial community reference: features, limits and availability vary by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page. This repository also covers 52 personal agents besides Muse — see [agents/](../agents/README.md) and the [choose-agent guides](../guides/choose-agent/README.md).
