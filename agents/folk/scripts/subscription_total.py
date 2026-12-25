#!/usr/bin/env python3
"""Total monthly subscription costs from name:amount pairs. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def total(pairs):return round(sum(float(x.split(':')[1]) for x in pairs),2)
def main():
    p=argparse.ArgumentParser(description='Subscription total');p.add_argument('items',nargs='+',help='name:amount')
    a=p.parse_args();print(total(a.items))
if __name__=='__main__':main()
