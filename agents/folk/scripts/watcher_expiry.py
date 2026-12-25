#!/usr/bin/env python3
"""Compute watcher expiry date from start plus days. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,datetime
def expiry(start,days):return start+datetime.timedelta(days=days)
def main():
    p=argparse.ArgumentParser(description='Watcher expiry');p.add_argument('--start',required=True,help='YYYY-MM-DD');p.add_argument('--days',type=int,default=14)
    a=p.parse_args();print(expiry(datetime.date.fromisoformat(a.start),a.days).isoformat())
if __name__=='__main__':main()
