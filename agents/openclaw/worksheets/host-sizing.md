# Host sizing worksheet

[All OpenClaw worksheets](README.md) | [OpenClaw overview](../README.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Anything not confirmed from official/public sources is marked NOT VERIFIED.

## Purpose

Fit Gateway, browser and model into real hardware, for a self-hosted OpenClaw install.

## Fill in

- RAM: model weights + context cache + Gateway + browser + headroom: ____
- Disk: workspace + logs + two backup generations + model files: ____
- Power: always-on cost per month at your tariff: ____
- Network: wired or wireless, and what breaks if it drops: ____

## Worked example

Worked example: weights 8 GB, context 4 GB, Gateway and browser 4 GB, headroom 4 GB gives a 20 GB floor, so a 32 GB host is the honest choice.
