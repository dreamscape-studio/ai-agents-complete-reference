#!/usr/bin/env python3
# Channel fallback planner - Plan primary and fallback channels for reaching Instinct.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
CHANNELS = ["text", "phone", "signal", "telegram", "rcs", "ios-app", "android-app", "web", "whatsapp"]
def main():
    p = argparse.ArgumentParser(description="Plan primary and fallback Instinct channels before you depend on them.")
    p.add_argument("--primary", choices=CHANNELS, required=True, help="Main channel for delegation")
    p.add_argument("--fallback", choices=CHANNELS, required=True, help="Tested alternative channel")
    a = p.parse_args()
    if a.primary == a.fallback:
        print("Primary and fallback must differ.", file=sys.stderr); return 2
    print(f"Primary: {a.primary}. Fallback: {a.fallback}.")
    print("1. Send a harmless test task on the fallback this week.")
    print("2. Keep approvals and confirmation records on one findable channel.")
    print("3. Restate constraints when switching; context carry-over is documented but verify it.")
    if "whatsapp" in (a.primary, a.fallback):
        print("Warning: WhatsApp availability became geographically restricted in December 2026;")
        print("the exact current country list is NOT VERIFIED here. Check official sources.")
    print("4. For time-critical errands, keep a do-it-yourself route via the provider.")
    return 0
if __name__ == "__main__": sys.exit(main())
