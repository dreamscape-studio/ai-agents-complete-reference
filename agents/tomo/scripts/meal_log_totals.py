#!/usr/bin/env python3
"""Total calories and protein from a meal log. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    pairs=[p.split(':') for p in x.split(',')]
    return f'calories={sum(float(p[0]) for p in pairs):.0f} protein_g={sum(float(p[1]) for p in pairs):.0f} meals={len(pairs)}'

def main():
    parser=argparse.ArgumentParser(description="Total calories and protein from a meal log. Input: calories:protein pairs, comma-separated.")
    parser.add_argument("input", help="calories:protein pairs, comma-separated")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
