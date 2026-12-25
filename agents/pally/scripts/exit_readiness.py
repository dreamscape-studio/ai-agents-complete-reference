#!/usr/bin/env python3
"""Pally reference helper: Exit readiness from counts of connections, connections with revocation steps, and exported confirmations.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Exit readiness from counts of connections, connections with revocation steps, and exported confirmations.")
    p.add_argument('--connections',type=int,required=True);p.add_argument('--with-revocation',type=int,required=True);p.add_argument('--confirmations-exported',action='store_true')
    a = p.parse_args()
    pct=(a.with_revocation/a.connections*100) if a.connections else 100;print(f'revocation coverage={pct:.0f}% confirmations exported={a.confirmations_exported}')


if __name__ == "__main__":
    main()
