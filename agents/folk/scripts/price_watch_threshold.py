#!/usr/bin/env python3
"""Decide if a price alert should fire. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def should_alert(price,threshold,was_below=False):return price<=threshold and not was_below
def main():
    p=argparse.ArgumentParser(description='Price watch threshold');p.add_argument('--price',type=float,required=True);p.add_argument('--threshold',type=float,required=True);p.add_argument('--was-below',action='store_true')
    a=p.parse_args();print('alert' if should_alert(a.price,a.threshold,a.was_below) else 'silent')
if __name__=='__main__':main()
