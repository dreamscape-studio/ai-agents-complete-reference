#!/usr/bin/env python3
"""Flag a proposed action text that sends/invites/spends without approval wording. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,sys
RISKY=("send","invite","order","book","pay","delete","rsvp")
def main():
    p=argparse.ArgumentParser(description="Warn if stdin action text is risky and lacks an approval phrase.")
    p.parse_args(); text=sys.stdin.read().lower()
    risky=[k for k in RISKY if k in text]
    approved=any(k in text for k in ("approve","show me","before sending","confirm first"))
    print(f"risky={risky} approval_gate={'present' if approved else 'MISSING'}")
    return 0 if approved or not risky else 1
if __name__=="__main__": raise SystemExit(main())
