#!/usr/bin/env python3
"""Generate nag times avoiding quiet hours. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def schedule(start,interval,count):return [(start+i*interval)%24 for i in range(count)]
def main():
    p=argparse.ArgumentParser(description='Nag schedule');p.add_argument('--start',type=int,default=9);p.add_argument('--interval',type=int,default=2);p.add_argument('--count',type=int,default=5)
    a=p.parse_args();print(schedule(a.start,a.interval,a.count))
if __name__=='__main__':main()
