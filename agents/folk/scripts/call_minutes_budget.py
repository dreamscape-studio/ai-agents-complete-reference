#!/usr/bin/env python3
"""Track voice-call minutes against a monthly budget. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def remaining(used,budget):return max(0,budget-used)
def main():
    p=argparse.ArgumentParser(description='Call minutes budget');p.add_argument('--used',type=float,required=True);p.add_argument('--budget',type=float,required=True)
    a=p.parse_args();print('remaining',remaining(a.used,a.budget))
if __name__=='__main__':main()
