#!/usr/bin/env python3
"""Pally reference helper: Score an approval request: pass flags for total, terms, direct comparison and fee answer.

Original, MIT-licensed, standard library only. It reads only the
arguments or CSV file you pass it and makes no network calls.
"""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Score an approval request: pass flags for total, terms, direct comparison and fee answer.")
    p.add_argument('--total',action='store_true');p.add_argument('--terms',action='store_true');p.add_argument('--direct-compared',action='store_true');p.add_argument('--fee-answered',action='store_true')
    a = p.parse_args()
    s=sum([a.total,a.terms,a.direct_compared,a.fee_answered]);print(f'score={s}/4 verdict={"approve-ready" if s==4 else "ask for the missing pieces"}')


if __name__ == "__main__":
    main()
