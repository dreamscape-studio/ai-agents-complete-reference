#!/usr/bin/env python3
"""Plan study sprints with breaks. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def plan(sprints,minutes,break_m):return [(i+1,minutes,break_m) for i in range(sprints)]
def main():
    p=argparse.ArgumentParser(description='Study sprint plan');p.add_argument('--sprints',type=int,default=4);p.add_argument('--minutes',type=int,default=25);p.add_argument('--break-minutes',type=int,default=5)
    a=p.parse_args();print(plan(a.sprints,a.minutes,a.break_minutes));print('total',a.sprints*(a.minutes+a.break_minutes)-a.break_minutes)
if __name__=='__main__':main()
