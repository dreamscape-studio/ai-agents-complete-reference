#!/usr/bin/env python3
"""Summarize wins, misses, and next priority. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    w,m,n=(x.split(';')+['','',''])[:3]
    return f'Wins: {w.strip()}\nMisses: {m.strip()}\nNext priority: {n.strip()}'

def main():
    parser=argparse.ArgumentParser(description="Summarize wins, misses, and next priority. Input: wins;misses;next priority separated by semicolons.")
    parser.add_argument("input", help="wins;misses;next priority separated by semicolons")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
