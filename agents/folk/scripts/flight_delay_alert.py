#!/usr/bin/env python3
"""Decide if a flight delay crosses an alert threshold. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def alert(delay,threshold):return delay>=threshold
def main():
    p=argparse.ArgumentParser(description='Flight delay alert');p.add_argument('--delay',type=int,required=True);p.add_argument('--threshold',type=int,default=30)
    a=p.parse_args();print('alert' if alert(a.delay,a.threshold) else 'silent')
if __name__=='__main__':main()
