#!/usr/bin/env python3
"""Estimate monthly Fyxer credits from emails, recording hours, chat messages, and Flow runs.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--emails',type=int,default=0);parser.add_argument('--recording-hours',type=float,default=0);parser.add_argument('--chat',type=int,default=0);parser.add_argument('--flows',type=int,default=0)
    a = parser.parse_args()
    total=a.emails*0.2+a.recording_hours*60+a.chat*20+a.flows*5;print(f'estimated credits: {total:.0f}');print('allowances: Free 400, Pro 3000, Team 6000 per member (2026-12-25)')

if __name__ == "__main__":
    main()
