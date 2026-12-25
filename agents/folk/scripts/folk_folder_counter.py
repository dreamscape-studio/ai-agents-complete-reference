#!/usr/bin/env python3
"""Count files per category in a Folk reference folder. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,os,collections
def count(root):
    c=collections.Counter()
    for dp,_,fs in os.walk(root):
        for f in fs:c[os.path.relpath(dp,root).split(os.sep)[0]]+=1
    return dict(sorted(c.items()))
def main():
    p=argparse.ArgumentParser(description='Folk folder counter');p.add_argument('root')
    a=p.parse_args();print(count(a.root))
if __name__=='__main__':main()
