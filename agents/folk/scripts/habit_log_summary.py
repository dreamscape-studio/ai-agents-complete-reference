#!/usr/bin/env python3
"""Summarise habit log entries done/total. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def summary(entries):
    done=sum(1 for e in entries if e.lower() in ('done','yes','1'));return done,len(entries)
def main():
    p=argparse.ArgumentParser(description='Habit log summary');p.add_argument('entries',nargs='+')
    a=p.parse_args();d,t=summary(a.entries);print(f'{d}/{t}')
if __name__=='__main__':main()
