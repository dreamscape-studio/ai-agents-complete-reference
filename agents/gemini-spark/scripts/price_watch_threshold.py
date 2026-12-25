#!/usr/bin/env python3
"""Say whether a seen price is at or under a watch threshold. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Price watch threshold check');p.add_argument('seen',type=float);p.add_argument('threshold',type=float);a=p.parse_args()
 print('ALERT' if a.seen<=a.threshold else 'WAIT',a.seen,'vs',a.threshold)
if __name__=='__main__': main()
