#!/usr/bin/env python3
"""Build an exact approval request message. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def build(action,detail,cost):return f'Ready to {action}: {detail} Cost/recipient/time: {cost}. Reply YES to proceed, EDIT to change, NO to drop.'
def main():
    p=argparse.ArgumentParser(description='Approval request builder');p.add_argument('--action',required=True);p.add_argument('--detail',required=True);p.add_argument('--cost',default='none')
    a=p.parse_args();print(build(a.action,a.detail,a.cost))
if __name__=='__main__':main()
