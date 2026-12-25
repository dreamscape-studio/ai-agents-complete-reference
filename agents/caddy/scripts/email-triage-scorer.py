#!/usr/bin/env python3
"""Score email subjects for reply/read/ignore buckets by keyword rules. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
REPLY=("invoice","deadline","appointment","lease","contract","urgent","approval")
IGNORE=("newsletter","sale","webinar","digest","unsubscribe")
def main():
    p=argparse.ArgumentParser(description="Bucket stdin email subjects into reply/read/ignore by keywords.")
    p.parse_args()
    for line in sys.stdin:
        s=line.strip(); low=s.lower()
        bucket="reply" if any(k in low for k in REPLY) else "ignore" if any(k in low for k in IGNORE) else "read"
        print(f"{bucket}\t{s}")
    return 0
if __name__=="__main__": raise SystemExit(main())
