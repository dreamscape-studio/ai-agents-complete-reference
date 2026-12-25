#!/usr/bin/env python3
"""Turn memory topics into an audit checklist. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def audit(topics):return [f'[ ] Review memory: {t} (correct / erase / keep)' for t in topics]
def main():
    p=argparse.ArgumentParser(description='Memory audit list');p.add_argument('topics',nargs='+')
    a=p.parse_args();print('\n'.join(audit(a.topics)))
if __name__=='__main__':main()
