#!/usr/bin/env python3
"""Score email urgency from simple signals. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse
def score(urgent_sender,deadline,question):return urgent_sender*3+deadline*2+question
def main():
    p=argparse.ArgumentParser(description='Email triage score');p.add_argument('--urgent-sender',type=int,default=0);p.add_argument('--deadline',type=int,default=0);p.add_argument('--question',type=int,default=0)
    a=p.parse_args();s=score(a.urgent_sender,a.deadline,a.question);print(s,'urgent' if s>=5 else 'normal')
if __name__=='__main__':main()
