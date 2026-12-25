#!/usr/bin/env python3
"""Check whether a time falls inside Folk quiet hours. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def in_quiet(hour,start,end):
    return start<=hour or hour<end if start>end else start<=hour<end
def main():
    p=argparse.ArgumentParser(description='Check Folk quiet hours')
    p.add_argument('--hour',type=int,required=True);p.add_argument('--start',type=int,default=23);p.add_argument('--end',type=int,default=8)
    a=p.parse_args();print('quiet' if in_quiet(a.hour%24,a.start%24,a.end%24) else 'active')
if __name__=='__main__':main()
