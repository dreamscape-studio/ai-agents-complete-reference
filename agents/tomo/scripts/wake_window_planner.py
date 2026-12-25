#!/usr/bin/env python3
"""Plan wake-window times across a week. Offline helper for Tomo users; no network, no credentials, stdlib only."""
import argparse, datetime

def compute(x):
    t,win,days=x.split(','); h,m=[int(v) for v in t.split(':')]; base=h*60+m; win=int(win)
    return '\n'.join(f'day {i+1}: {(base)//60:02d}:{base%60:02d}-{(base+win)//60:02d}:{(base+win)%60:02d}' for i in range(int(days)))

def main():
    parser=argparse.ArgumentParser(description="Plan wake-window times across a week. Input: wake time HH:MM, window minutes, days.")
    parser.add_argument("input", help="wake time HH:MM, window minutes, days")
    args=parser.parse_args()
    print(compute(args.input))

if __name__=="__main__":
    main()
