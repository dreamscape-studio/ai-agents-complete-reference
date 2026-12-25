#!/usr/bin/env python3
"""Weekly review summarizer: summarize a local text log of nudges acted on. Original MIT-licensed helper for the Ask Proxy reference.
Safe: standard library only, no network, no credentials, no destructive actions.
Checked 2026-12-25. Pricing figures are dated snapshots; work pricing is reported, not an official quote.
"""
import argparse, datetime

def main():
    p = argparse.ArgumentParser(description="Weekly review summarizer: summarize a local text log of nudges acted on")
    p.add_argument('--file',default=''); p.add_argument('--text',default='gift nudge done\npacking list done\ncamp idea pending')
    args = p.parse_args()
    text=open(args.file,encoding='utf-8').read() if args.file else args.text; lines=[l for l in text.splitlines() if l.strip()]; done=sum(1 for l in lines if 'done' in l.lower()); print(f'entries={len(lines)} marked_done={done}')

if __name__ == "__main__":
    main()
