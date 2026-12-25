#!/usr/bin/env python3
"""Build a Sai task brief in Markdown from fields.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Build a Sai task brief in Markdown from fields.')
    p.add_argument('--outcome',required=True); p.add_argument('--machine',required=True); p.add_argument('--sources',required=True); p.add_argument('--destination',required=True); p.add_argument('--boundary',default='Draft only; stop before send/pay/delete/publish/sign-in')
    a = p.parse_args()
    print(f'# Sai task brief\n\nMachine: {a.machine}\nOutcome: {a.outcome}\nSources: {a.sources}\nDestination: {a.destination}\nApproval boundary: {a.boundary}\nIf blocked: queue exact blocker in Sai Needs You; do not guess.\nEvidence: artifact with source values/links and a change list.')

if __name__ == "__main__":
    main()
