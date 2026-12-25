#!/usr/bin/env python3
"""SMS segment counter: estimate SMS segments for a message. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="SMS segment counter: estimate SMS segments for a message")
    p.add_argument('--message',default='Remind me Thursday about the permission slip')
    args = p.parse_args()
    n=len(args.message); seg=1 if n<=160 else -(-n//153); print(f'chars={n} estimated_segments={seg}')

if __name__ == "__main__":
    main()
