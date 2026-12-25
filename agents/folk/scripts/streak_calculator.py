#!/usr/bin/env python3
"""Calculate current and longest habit streak from done/miss days. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def streaks(days):
    cur=best=run=0
    for d in days:
        run=run+1 if d else 0;best=max(best,run)
    cur=run;return cur,best
def main():
    p=argparse.ArgumentParser(description='Habit streak calculator');p.add_argument('days',help='comma list of 1/0')
    a=p.parse_args();d=[x.strip()=='1' for x in a.days.split(',') if x.strip()];print(streaks(d))
if __name__=='__main__':main()
