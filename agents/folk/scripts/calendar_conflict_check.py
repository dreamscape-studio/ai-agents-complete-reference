#!/usr/bin/env python3
"""Check two events for overlap in minutes from midnight. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def overlap(a1,a2,b1,b2):return max(0,min(a2,b2)-max(a1,b1))
def main():
    p=argparse.ArgumentParser(description='Calendar conflict check');p.add_argument('times',nargs=4,type=int,help='start1 end1 start2 end2 minutes')
    a=p.parse_args();print('overlap minutes',overlap(*a.times))
if __name__=='__main__':main()
